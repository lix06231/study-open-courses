"""Shared subtitle and HTML parsing for the course authoring tools."""

from argparse import ArgumentParser
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re
import unicodedata

TIME_PATTERN = r"(?:[0-9]+:)?[0-9]+:[0-9]{2}(?:[.,][0-9]+)?"
META_KEYS = ("platform", "course", "video", "url", "duration", "language", "source", "fetched")
SUBTITLE_LINE = re.compile(rf"\[({TIME_PATTERN})\]\s+(.+)")


class CommandParser(ArgumentParser):
    def error(self, message: str) -> None:
        detail = " ".join(message.splitlines())
        self.exit(2, f"错误 [I1] {self.prog}：{detail}\n")


def parse_time(s: str) -> int:
    s = s.strip()
    if not re.fullmatch(TIME_PATTERN, s):
        raise ValueError(f"无效时间 {s!r}")
    parts = list(map(int, re.split(r"[.,]", s, maxsplit=1)[0].split(":")))
    if parts[-1] >= 60 or (len(parts) == 3 and parts[1] >= 60):
        raise ValueError(f"无效时间 {s!r}")
    return sum(value * 60**i for i, value in enumerate(reversed(parts)))


def fmt_time(sec: int) -> str:
    if sec < 0:
        raise ValueError("时间不能为负数")
    minutes, seconds = divmod(sec, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours}:{minutes:02d}:{seconds:02d}" if hours else f"{minutes}:{seconds:02d}"


@dataclass
class Transcript:
    meta: dict[str, str]
    lines: list[tuple[int, str]]


def read_transcript(path: str | Path) -> Transcript:
    rows = Path(path).read_text(encoding="utf-8-sig").splitlines()
    if not rows or rows[0] != "---" or "---" not in rows[1:]:
        raise ValueError(f"{path} 缺少统一字幕格式的头部")
    boundary = rows.index("---", 1)
    meta = {}
    for row in rows[1:boundary]:
        key, separator, value = row.partition(":")
        if not separator or not key.strip() or key.strip() in meta:
            raise ValueError(f"{path} 包含无效字幕字段 {row!r}")
        meta[key.strip()] = value.strip()
    lines = []
    for number, row in enumerate(rows[boundary + 1:], boundary + 2):
        if not row.strip():
            continue
        match = SUBTITLE_LINE.fullmatch(row)
        if not match or not match[2].strip():
            raise ValueError(f"{path} 第 {number} 行的字幕格式无效")
        lines.append((parse_time(match[1]), match[2]))
    return Transcript(meta, lines)


def write_transcript(t: Transcript, path: str | Path) -> None:
    keys = dict.fromkeys((*META_KEYS, *t.meta))
    rows = ["---", *(f"{key}: {t.meta[key]}" for key in keys if key in t.meta), "---"]
    rows.extend(f"[{fmt_time(seconds)}] {line}" for seconds, line in t.lines)
    Path(path).write_text("\n".join(rows) + "\n", encoding="utf-8")


def norm_text(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKC", s).lower()
                   if not c.isspace() and not unicodedata.category(c).startswith("P"))


VOID_TAGS = set("area base br col embed hr img input link meta param source track wbr".split())
P_END_TAGS = set(
    "address article aside blockquote details div dl fieldset figcaption figure footer form "
    "h1 h2 h3 h4 h5 h6 header hgroup hr li main menu nav ol p pre search section table ul".split()
)


@dataclass(eq=False)
class Node:
    tag: str
    attrs: dict[str, str] = field(default_factory=dict)
    children: list["Node | str"] = field(default_factory=list)
    parent: "Node | None" = field(default=None, repr=False)
    start_offset: int = 0
    open_end: int = 0
    end_offset: int = 0

    def text(self, exclude_class: str | None = None) -> str:
        if exclude_class and self.has_class(exclude_class):
            return ""
        return "".join(child if isinstance(child, str) else child.text(exclude_class)
                       for child in self.children)

    def find_all(self, tag: str | None = None, cls: str | None = None) -> list["Node"]:
        matches = []
        for child in self.children:
            if isinstance(child, Node):
                if (tag is None or child.tag == tag) and (cls is None or child.has_class(cls)):
                    matches.append(child)
                matches.extend(child.find_all(tag, cls))
        return matches

    def has_class(self, c: str) -> bool:
        return c in self.attrs.get("class", "").split()


class _TreeParser(HTMLParser):
    def __init__(self, text: str, on_text: Callable[[Node, int, str], None] | None):
        super().__init__(convert_charrefs=on_text is None)
        self.on_text = on_text
        self.root = Node("#document")
        self.stack = [self.root]
        self.line_offsets = [0, *(match.end() for match in re.finditer("\n", text))]

    def _source_offset(self) -> int:
        line, column = self.getpos()
        return self.line_offsets[line - 1] + column

    def _close_elements(self, tags: set[str], barriers: set[str] = frozenset()) -> None:
        for index in range(len(self.stack) - 1, 0, -1):
            tag = self.stack[index].tag
            if tag in tags:
                for node in self.stack[index:]:
                    node.end_offset = self._source_offset()
                del self.stack[index:]
                return
            if tag in barriers:
                return

    def _start(self, tag, attrs, self_closing):
        if tag in P_END_TAGS:
            self._close_elements({"p"}, {"table", "td", "th", "button"})
        if tag == "li":
            self._close_elements({"li"}, {"ul", "ol", "menu"})
        if tag in {"dt", "dd"}:
            self._close_elements({"dt", "dd"}, {"dl"})
        start = self._source_offset()
        end = start + len(self.get_starttag_text())
        parent = self.stack[-1]
        node = Node(tag, {key: value or "" for key, value in attrs}, parent=parent,
                    start_offset=start, open_end=end, end_offset=end)
        parent.children.append(node)
        if not self_closing and tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_starttag(self, tag, attrs):
        self._start(tag, attrs, False)

    def handle_startendtag(self, tag, attrs):
        self._start(tag, attrs, True)

    def handle_endtag(self, tag):
        self._close_elements({tag})

    def handle_data(self, data):
        if self.on_text is not None:
            self.on_text(self.stack[-1], self._source_offset(), data)
        self.stack[-1].children.append(data)

    def handle_entityref(self, name):
        self.stack[-1].children.append(unescape(f"&{name};"))

    def handle_charref(self, name):
        self.stack[-1].children.append(unescape(f"&#{name};"))


def parse_html(text: str, on_text: Callable[[Node, int, str], None] | None = None) -> Node:
    """Parse HTML, optionally reporting raw text spans with offsets into the input."""
    parser = _TreeParser(text, on_text)
    parser.feed(text)
    parser.close()
    for node in parser.stack:
        node.end_offset = len(text)
    return parser.root


def day_sections(page: Node) -> list[tuple[str, Node]]:
    return [(section.attrs["data-pane"], section)
            for section in page.find_all("section", "pane") if section.has_class("day")
            and re.fullmatch(r"[0-9]+", section.attrs.get("data-pane", ""))]


def lesson_steps(day: Node) -> list[Node]:
    return [step for step in day.find_all("div", "step") if step.has_class("lesson")]


def paragraph_start(node: Node) -> str:
    return " ".join(node.text("src").split())[:20].rstrip()


@dataclass
class Unit:
    day: str
    kind: str
    node: Node
    start: str
    srcs: list[dict[str, str]]


def excluded_lesson_block(node: Node) -> bool:
    return (node.tag in {"figure", "table"} or
            (node.tag == "div" and (node.has_class("extra") or node.has_class("recap"))) or
            (node.tag == "details" and node.has_class("deep")))


def _unit_nodes(root: Node):
    for child in root.children:
        if not isinstance(child, Node) or excluded_lesson_block(child):
            continue
        if child.tag in {"p", "ul", "ol"}:
            yield child
        else:
            yield from _unit_nodes(child)


def lesson_descendants(root: Node) -> Iterator[Node]:
    for child in root.children:
        if isinstance(child, Node) and not excluded_lesson_block(child):
            yield child
            yield from lesson_descendants(child)


def lesson_units(page: Node) -> list[Unit]:
    return [
        Unit(day, "p" if node.tag == "p" else "list", node, paragraph_start(node),
             [child.attrs for child in lesson_descendants(node) if child.tag == "a" and child.has_class("src")])
        for day, section in day_sections(page)
        for lesson in lesson_steps(section)
        for node in _unit_nodes(lesson)
    ]


def lesson_unit_text(node: Node) -> str:
    """Return the course text, excluding source labels and embedded asides."""
    if node.tag in {"script", "style"} or node.has_class("src") or excluded_lesson_block(node):
        return ""
    return "".join(child if isinstance(child, str) else lesson_unit_text(child)
                   for child in node.children)


def unit_sources(units: list[Unit], index: int) -> list[dict[str, str]]:
    unit = units[index]
    if not unit.srcs and unit.kind == "list" and index:
        previous = units[index - 1]
        if (previous.day == unit.day and previous.kind == "p"
                and previous.node.parent is unit.node.parent):
            siblings = unit.node.parent.children
            gap = siblings[siblings.index(previous.node) + 1:siblings.index(unit.node)]
            if all(isinstance(child, str) and not child.strip() for child in gap):
                return previous.srcs
    return unit.srcs
