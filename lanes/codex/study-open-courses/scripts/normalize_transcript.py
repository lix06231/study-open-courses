"""Convert platform subtitles into the shared timestamped text format."""

from datetime import date
from decimal import Decimal
from html import unescape
import json
from pathlib import Path
import re

if __package__:
    from .soc_common import CommandParser, TIME_PATTERN, Transcript, fmt_time, parse_time, write_transcript
else:
    from soc_common import CommandParser, TIME_PATTERN, Transcript, fmt_time, parse_time, write_transcript

PLATFORMS = ("deeplearning-ai", "coursera", "youtube", "bilibili")
TIMING = re.compile(rf"\s*({TIME_PATTERN})\s+-->\s+({TIME_PATTERN})(?:\s+.*)?")
PLAIN_TIME = re.compile(rf"(?:\[({TIME_PATTERN})\]|({TIME_PATTERN}))(?:\s+(.*))?")
CUE_TAG = re.compile(r"<[^>]+>")
AUDIO_MARKERS = re.compile(
    r"(?:\[(?:BLANK_AUDIO|MUSIC|APPLAUSE|LAUGHTER|SILENCE|INAUDIBLE)\]\s*)+",
    re.IGNORECASE,
)


def _cue_blocks(raw: str, *, vtt: bool, skip_audio_markers: bool = False):
    duration = 0
    lines = []
    previous = []
    for block in re.split(r"\n[ \t]*\n", raw):
        rows = block.strip().splitlines()
        if not rows or (vtt and re.match(r"^(?:WEBVTT|NOTE|STYLE|REGION)(?:[ \t]|$)", rows[0])):
            continue
        timing_index = 0 if "-->" in rows[0] else 1
        if timing_index >= len(rows) or not (match := TIMING.fullmatch(rows[timing_index])):
            raise ValueError(f"无效字幕段 {rows[0]!r}")
        start, end = (parse_time(value) for value in match.groups())
        duration = end
        current = [unescape(CUE_TAG.sub("", row)).strip() for row in rows[timing_index + 1:]]
        current = [row for row in current if row]
        if skip_audio_markers and current and all(AUDIO_MARKERS.fullmatch(row) for row in current):
            continue
        overlap = 0
        if vtt and len(current) > 1:
            for count in range(min(len(previous), len(current)), 0, -1):
                if previous[-count:] == current[:count]:
                    overlap = count
                    break
        fresh = current[overlap:]
        if vtt:
            for row in fresh:
                if not lines or row != lines[-1][1] or len(current) == 1:
                    lines.append((start, row))
        elif fresh:
            lines.append((start, " ".join(fresh)))
        previous = current
    return lines, duration


def _numeric_seconds(value, divisor=1):
    if type(value) not in (int, Decimal) or not Decimal(value).is_finite() or value < 0:
        raise ValueError(f"无效字幕数字时间 {value!r}")
    return int(Decimal(value) / divisor)


def _json_cues(raw: str):
    data = json.loads(raw, parse_float=Decimal)
    if not isinstance(data, dict):
        raise ValueError("字幕 JSON 必须是对象")
    lines = []
    duration = 0
    if isinstance(data.get("body"), list):
        for cue in data["body"]:
            start = _numeric_seconds(cue["from"])
            duration = _numeric_seconds(cue.get("to", cue["from"]))
            content = " ".join(cue["content"].split())
            if content:
                lines.append((start, content))
    elif isinstance(data.get("events"), list):
        for event in data["events"]:
            content = "".join(seg.get("utf8", "") for seg in event.get("segs", []))
            content = " ".join(content.split())
            if not content:
                continue
            milliseconds = event["tStartMs"]
            start = _numeric_seconds(milliseconds, 1000)
            length = event.get("dDurationMs", 0)
            _numeric_seconds(length)
            duration = _numeric_seconds(milliseconds + length, 1000)
            lines.append((start, content))
    else:
        raise ValueError("字幕 JSON 缺少 body 或 events")
    return lines, duration


def _plain_cues(raw: str):
    lines = []
    pending = None
    for row in raw.splitlines():
        row = row.strip()
        if not row or row.startswith("#"):
            continue
        match = PLAIN_TIME.fullmatch(row)
        if match:
            if pending is not None:
                raise ValueError("独立时间行后缺少字幕文字")
            start = parse_time(match[1] or match[2])
            content = match[3]
            if content:
                lines.append((start, content))
            else:
                pending = start
        elif pending is not None:
            lines.append((pending, row))
            pending = None
        else:
            raise ValueError(f"字幕行缺少时间 {row!r}")
    if pending is not None:
        raise ValueError("独立时间行后缺少字幕文字")
    return lines, lines[-1][0] if lines else 0


def normalize(path: str | Path, meta: dict[str, str]) -> Transcript:
    raw = Path(path).read_text(encoding="utf-8-sig").strip()
    try:
        if re.match(r"^WEBVTT(?:\s|$)", raw):
            lines, duration = _cue_blocks(
                raw, vtt=True, skip_audio_markers=meta.get("platform") == "coursera"
            )
        elif raw.startswith(("{", "[")) and not PLAIN_TIME.fullmatch(raw.splitlines()[0].strip()):
            lines, duration = _json_cues(raw)
        elif any(TIMING.fullmatch(row) for row in raw.splitlines()):
            lines, duration = _cue_blocks(raw, vtt=False)
        else:
            lines, duration = _plain_cues(raw)
        if not lines:
            raise ValueError("没有字幕文字")
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        raise ValueError(f"无法识别的字幕格式。{error}") from error
    return Transcript({**meta, "duration": fmt_time(duration), "fetched": date.today().isoformat()},
                      lines)


def main() -> None:
    parser = CommandParser(description="将原始字幕转为统一格式")
    parser.add_argument("input", type=Path)
    parser.add_argument("-o", required=True, type=Path)
    parser.add_argument("--platform", required=True, choices=PLATFORMS)
    for key in ("course", "video", "url"):
        parser.add_argument(f"--{key}", required=True)
    parser.add_argument("--source", choices=("manual", "auto"), default="manual")
    parser.add_argument("--language", default="en")
    args = parser.parse_args()
    meta = {key: getattr(args, key)
            for key in ("platform", "course", "video", "url", "source", "language")}
    try:
        write_transcript(normalize(args.input, meta), args.o)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
