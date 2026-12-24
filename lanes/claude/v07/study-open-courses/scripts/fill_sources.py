"""Fill HTML source links from inline markers or a legacy prefix map."""

from html import escape
import json
import os
from pathlib import Path
import re
import stat
from tempfile import NamedTemporaryFile
from urllib.parse import parse_qsl, urlencode, urlsplit

if __package__:
    from .soc_common import (
        CommandParser, Node, excluded_lesson_block, fmt_time, lesson_descendants, lesson_units,
        parse_html, parse_time, read_transcript, unit_sources,
    )
else:
    from soc_common import (
        CommandParser, Node, excluded_lesson_block, fmt_time, lesson_descendants, lesson_units,
        parse_html, parse_time, read_transcript, unit_sources,
    )

ATTR = re.compile(
    r"""(?P<name>[^\s=/>]+)(?:\s*=\s*(?P<value>"[^"]*"|'[^']*'|[^\s>]+))?"""
)
ELEMENTS = {"p", "li"}
MARKER = re.compile(r"\[\[([^\[\]\r\n]*)(\]\])?")


def _updates(data):
    if not isinstance(data, dict) or not isinstance(data.get("videos"), dict) or not isinstance(data.get("map"), list):
        raise ValueError("出处映射须包含 videos 对象和 map 数组")
    for row in data["map"]:
        if not isinstance(row, list) or len(row) != 3 or not all(isinstance(value, str) for value in row):
            raise ValueError("map 每项须为 [段落开头, 视频, 时间]")
        start, key, timestamp = row
        start = " ".join(start.split())
        if not start or not key.strip() or "/" in key or "\\" in key or key in {".", ".."}:
            raise ValueError("段落开头或字幕文件名无效")
        video = data["videos"].get(key)
        if not isinstance(video, dict) or not all(isinstance(video.get(k), str) and video[k].strip()
                                                  for k in ("url", "label")):
            raise ValueError(f"视频 {key!r} 缺少 url 或 label")
        yield start, {"href": video["url"], "data-label": video["label"],
                      "data-t": fmt_time(parse_time(timestamp)), "data-v": key}


def _owned_sources(node: Node):
    for child in node.children:
        if not isinstance(child, Node) or child.tag in ELEMENTS:
            continue
        if child.tag == "a" and child.has_class("src"):
            yield child
        else:
            yield from _owned_sources(child)


def _update_open_tag(raw: str, source: Node, attrs: dict[str, str]) -> str:
    missing = dict(attrs)
    replacements = []
    for match in ATTR.finditer(raw, 2):
        name = match["name"].lower()
        if name not in missing:
            continue
        value = missing.pop(name)
        if source.attrs[name] == value:
            continue
        encoded = escape(value, quote=True)
        old = match["value"]
        if old is None:
            offset = match.end()
            replacements.append((offset, offset, f'="{encoded}"'))
        else:
            quote = "'" if old.startswith("'") else '"'
            replacements.append((*match.span("value"), f"{quote}{encoded}{quote}"))
    closing = len(raw) - (2 if raw.endswith("/>") else 1)
    if missing:
        additions = "".join(f' {name}="{escape(value, quote=True)}"' for name, value in missing.items())
        replacements.append((closing, closing, additions))
    for start, end, value in reversed(replacements):
        raw = raw[:start] + value + raw[end:]
    return raw


def _source_link(attrs: dict[str, str]) -> str:
    attributes = " ".join(f'{name}="{escape(value, quote=True)}"' for name, value in attrs.items())
    return f'<a class="src" target="_blank" rel="noopener" {attributes}>出处</a>'


def _apply_patches(body: str, patches, problems: list[str]) -> tuple[str, list[str], list[str], int]:
    if problems:
        return body, problems, [], 0
    for (start, end), replacement in sorted(patches.items(), reverse=True):
        body = body[:start] + replacement + body[end:]
    units = lesson_units(parse_html(body))
    missing = [f"第 {unit.day} 天「{' '.join(unit.node.text('src').split())}」：缺少出处"
               for index, unit in enumerate(units) if not unit_sources(units, index)]
    return body, [], missing, len(patches)


def fill_sources(body: str, data) -> tuple[str, list[str], list[str], int]:
    updates = list(_updates(data))
    page = parse_html(body)
    candidates = [(node, " ".join(node.text("src").split()))
                  for node in page.find_all() if node.tag in ELEMENTS]
    patches = {}
    problems = []
    for prefix, attrs in updates:
        matches = [(node, text) for node, text in candidates if text.startswith(prefix)]
        if len(matches) != 1:
            details = "；".join(f"「{text}」" for _, text in matches)
            message = f"「{prefix}」：匹配到 {len(matches)} 处，须匹配唯一一处"
            problems.append(f"{message}。候选：{details}" if details else message)
            continue
        node, _ = matches[0]
        sources = list(_owned_sources(node))
        if len(sources) > 1:
            problems.append(f"「{prefix}」：已有多个直属出处")
            continue
        if sources:
            source = sources[0]
            bounds = (source.start_offset, source.open_end)
            replacement = _update_open_tag(body[slice(*bounds)], source, attrs)
        else:
            bounds = (node.end_offset, node.end_offset)
            replacement = _source_link(attrs)
        if bounds in patches:
            problems.append(f"「{prefix}」：与另一条映射指向同一处")
        patches[bounds] = replacement

    return _apply_patches(body, patches, problems)


def _marker_source(path: Path, meta: dict[str, str], timestamp: str) -> dict[str, str]:
    seconds = parse_time(timestamp)
    if seconds > parse_time(meta.get("duration", "")):
        raise ValueError(f"时间超出 {path.name} 的时长")
    url = meta.get("url", "")
    label = meta.get("video", "")
    parts = urlsplit(url)
    if parts.scheme not in {"http", "https"} or not parts.netloc or not label:
        raise ValueError(f"{path.name} 缺少有效的视频 URL 或标题")
    # 实测（2026-11-29）YouTube 的 &t=<秒> 和 B 站的 t=<秒> 都能从该时间起播。
    if meta.get("platform") in {"bilibili", "youtube"}:
        query = [(key, value) for key, value in parse_qsl(parts.query, keep_blank_values=True) if key != "t"]
        query.append(("t", str(seconds)))
        url = parts._replace(query=urlencode(query)).geturl()
    return {"href": url, "data-label": label, "data-t": fmt_time(seconds), "data-v": path.stem}


def fill_markers(body: str, transcripts_dir: Path) -> tuple[str, list[str], list[str], int]:
    found = []

    def collect(node: Node, offset: int, text: str):
        if node.tag not in {"script", "style"}:
            found.extend((node, offset, match) for match in MARKER.finditer(text))

    page = parse_html(body, on_text=collect)
    eligible = set()
    for unit in lesson_units(page):
        if unit.kind == "p":
            eligible.add(unit.node)
        else:
            eligible.update(node for node in lesson_descendants(unit.node) if node.tag in ELEMENTS)
    for deep in page.find_all("details", "deep"):
        eligible.update(node for node in lesson_descendants(deep) if node.tag in ELEMENTS)
    videos = {}
    patches = {}
    problems = []
    for node, offset, match in found:
        owner = node
        while owner is not None and owner.tag not in ELEMENTS and not excluded_lesson_block(owner):
            owner = owner.parent
        if owner not in eligible:
            text = " ".join((owner or node).text("src").split())
            problems.append(f"「{text}」中的 {match[0]}：出处标记只能写在「今天学」或「想深入」的段落或列表项里")
            continue
        marker, closing = match.groups()
        number, separator, timestamp = marker.partition("@")
        try:
            if not closing or not separator or not re.fullmatch(r"[0-9]{2,}", number):
                raise ValueError("标记须为 [[视频编号@时间]]，例如 [[03@1:24]]")
            if number not in videos:
                paths = sorted(transcripts_dir.glob(f"{number}_*.txt"))
                if len(paths) != 1:
                    raise ValueError(f"字幕编号 {number} 匹配到 {len(paths)} 个文件，须恰好一个")
                path = paths[0]
                videos[number] = path, read_transcript(path).meta
            path, meta = videos[number]
            attrs = _marker_source(path, meta, timestamp)
        except (OSError, ValueError) as error:
            opening = " ".join(node.text("src").split())
            problems.append(f"「{opening}」中的 {match[0]}：{error}")
            continue
        bounds = offset + match.start(), offset + match.end()
        patches[bounds] = _source_link(attrs)
    return _apply_patches(body, patches, problems)


def _replace_file(path: Path, content: str, mode_from: Path):
    path = path.resolve()
    mode = stat.S_IMODE((path if path.exists() else mode_from).stat().st_mode)
    pending = None
    try:
        with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            pending = Path(stream.name)
            stream.write(content.encode("utf-8"))
            os.fchmod(stream.fileno(), mode)
        pending.replace(path)
    finally:
        if pending is not None:
            pending.unlink(missing_ok=True)


def main() -> None:
    parser = CommandParser(description="将正文标记或前缀映射转成出处链接")
    parser.add_argument("body", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--map", type=Path)
    mode.add_argument("--markers", action="store_true")
    parser.add_argument("--transcripts", type=Path)
    parser.add_argument("-o", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        body = args.body.read_bytes().decode("utf-8")
        if args.markers:
            if args.transcripts is None or not args.transcripts.is_dir():
                raise ValueError("--markers 需要 --transcripts 指定字幕目录")
            if args.o is None and not args.dry_run:
                raise ValueError("--markers 需要 -o 指定生成的正文")
            if args.o is not None and args.o.resolve() == args.body.resolve():
                raise ValueError("生成的正文路径不能与标记原稿相同")
            result, problems, missing, count = fill_markers(body, args.transcripts)
            if not args.dry_run and not problems:
                _replace_file(args.o, result, args.body)
        else:
            if args.transcripts is not None or args.o is not None:
                raise ValueError("--transcripts 和 -o 用于 --markers 模式")
            data = json.loads(args.map.read_text(encoding="utf-8-sig"))
            result, problems, missing, count = fill_sources(body, data)
            if not args.dry_run and not problems and body != result:
                _replace_file(args.body, result, args.body)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for message in problems:
        print(f"错误 [F1] {message}")
    for message in missing:
        print(f"警告 [S3] {message}")
    if problems:
        raise SystemExit(1)
    print(f"将填 {count} 处" if args.dry_run else f"已填 {count} 处出处")


if __name__ == "__main__":
    main()
