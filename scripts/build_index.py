"""Build an outline for a transcript time index."""

from pathlib import Path
import re

if __package__:
    from .soc_common import CommandParser, fmt_time, parse_time, read_transcript
else:
    from soc_common import CommandParser, fmt_time, parse_time, read_transcript

ENGLISH_WORD = re.compile(r"[A-Za-z]+(?:['’-][A-Za-z]+)*")


def build_index(directory: Path) -> str:
    files = sorted(directory.glob("*.txt"))
    if not files:
        raise ValueError(f"{directory} 没有统一格式字幕")
    blocks = ["# 字幕时间索引"]
    for number, path in enumerate(files, 1):
        transcript = read_transcript(path)
        meta = transcript.meta
        duration = fmt_time(parse_time(meta["duration"]))
        word_count = sum(len(ENGLISH_WORD.findall(line)) for _, line in transcript.lines)
        block = [f"## {number:02d} {meta['video']}（{meta['duration']}）",
                 f"时长 {duration}，英文约 {word_count} 词", "", meta["url"], ""]
        next_sample = 0
        for seconds, line in transcript.lines:
            if seconds >= next_sample:
                block.append(f"- {fmt_time(seconds)} {line[:60]}")
                next_sample = seconds + 30
        blocks.append("\n".join(block))
    return "\n\n".join(blocks) + "\n"


def main() -> None:
    parser = CommandParser(description="按约 30 秒间隔生成字幕时间索引骨架")
    parser.add_argument("directory", type=Path)
    parser.add_argument("-o", required=True, type=Path)
    args = parser.parse_args()
    try:
        args.o.write_text(build_index(args.directory), encoding="utf-8")
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
