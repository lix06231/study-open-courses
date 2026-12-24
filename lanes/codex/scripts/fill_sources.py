"""Fill HTML source links by paragraph or list-item prefix."""

from html import escape
import json
import os
from pathlib import Path
import re
import stat
from tempfile import NamedTemporaryFile

if __package__:
    from .soc_common import CommandParser, Node, fmt_time, lesson_units, parse_html, parse_time, unit_sources
else:
    from soc_common import CommandParser, Node, fmt_time, lesson_units, parse_html, parse_time, unit_sources

ATTR = re.compile(
    r"""(?P<name>[^\s=/>]+)(?:\s*=\s*(?P<value>"[^"]*"|'[^']*'|[^\s>]+))?"""
)
ELEMENTS = {"p", "li"}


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


def fill_sources(body: str, data) -> tuple[str, list[str], list[str]]:
    updates = list(_updates(data))
    page = parse_html(body)
    candidates = [(node, " ".join(node.text("src").split()))
                  for node in page.find_all() if node.tag in ELEMENTS]
    patches = {}
    problems = []
    for prefix, attrs in updates:
        matches = [node for node, text in candidates if text.startswith(prefix)]
        if len(matches) != 1:
            problems.append(f"「{prefix}」：匹配到 {len(matches)} 处，须匹配唯一一处")
            continue
        node = matches[0]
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
            attributes = " ".join(f'{name}="{escape(value, quote=True)}"' for name, value in attrs.items())
            replacement = f'<a class="src" target="_blank" rel="noopener" {attributes}>出处</a>'
        if bounds in patches:
            problems.append(f"「{prefix}」：与另一条映射指向同一处")
        patches[bounds] = replacement

    if problems:
        return body, problems, []
    for (start, end), replacement in sorted(patches.items(), reverse=True):
        body = body[:start] + replacement + body[end:]
    units = lesson_units(parse_html(body))
    missing = [f"第 {unit.day} 天「{unit.start}」：缺少出处"
               for index, unit in enumerate(units) if not unit_sources(units, index)]
    return body, [], missing


def _replace_file(path: Path, content: str):
    path = path.resolve(strict=True)
    mode = stat.S_IMODE(path.stat().st_mode)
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
    parser = CommandParser(description="按段落开头匹配并补齐出处")
    parser.add_argument("body", type=Path)
    parser.add_argument("--map", required=True, type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        body = args.body.read_bytes().decode("utf-8")
        data = json.loads(args.map.read_text(encoding="utf-8-sig"))
        result, problems, missing = fill_sources(body, data)
        if not args.dry_run and not problems and body != result:
            _replace_file(args.body, result)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for message in problems:
        print(f"错误 [F1] {message}")
    for message in missing:
        print(f"警告 [S3] {message}")
    if problems:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
