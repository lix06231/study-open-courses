"""Create one audit row for each course-content unit."""

from base64 import b64decode
from datetime import date
from pathlib import Path
from urllib.parse import unquote_to_bytes
from xml.etree import ElementTree

if __package__:
    from .audit_report import Row, write_report
    from .soc_common import (
        CommandParser, Node, Unit, day_sections, excluded_lesson_block, lesson_descendants,
        lesson_units, parse_html, unit_sources,
    )
else:
    from audit_report import Row, write_report
    from soc_common import (
        CommandParser, Node, Unit, day_sections, excluded_lesson_block, lesson_descendants,
        lesson_units, parse_html, unit_sources,
    )


def extract_claims(page_html: str) -> list[Row]:
    return _audit_rows(lesson_units(parse_html(page_html)))


def _audit_rows(units: list[Unit]) -> list[Row]:
    rows = []
    for index, unit in enumerate(units):
        sources = unit_sources(units, index)
        source = sources[0] if sources else {}
        video = source.get("data-v") or source.get("data-label", "")
        rows.append(Row(index + 1, unit.day, unit.start, "", video, source.get("data-t", ""), "", ""))
    return rows


def _text(node: Node, skip_lists: bool = False, lesson_only: bool = False) -> str:
    if node.has_class("src") or node.tag in {"script", "style"}:
        return ""
    if (skip_lists and node.tag in {"ul", "ol"}) or (lesson_only and excluded_lesson_block(node)):
        return ""
    text = "".join(child if isinstance(child, str) else _text(child, skip_lists, lesson_only)
                   for child in node.children)
    spaced = node.tag in {"br", "div", "li", "p"} or node.has_class("n") or node.has_class("t")
    return f" {text} " if spaced else text


def _compact(text: str) -> str:
    return " ".join(text.split())


def _svg_image_text(src: str) -> list[str]:
    metadata, separator, data = src.partition(",")
    if not separator or metadata.split(";", 1)[0].lower() != "data:image/svg+xml":
        return []
    try:
        raw = unquote_to_bytes(data)
        if metadata.lower().endswith(";base64"):
            raw = b64decode(b"".join(raw.split()), validate=True)
        svg = ElementTree.fromstring(raw)
    except (ValueError, LookupError, ElementTree.ParseError):
        return ["（无法读取 SVG 文字，请查看成品原图）"]
    return ["".join(node.itertext()) for node in svg.iter()
            if node.tag.rsplit("}", 1)[-1] == "text"]


def _figure_lines(page: Node) -> list[str]:
    day_by_section = {section: day for day, section in day_sections(page)}
    lines = []
    images = (node for node in page.find_all() if node.tag in {"img", "svg"})
    for number, image in enumerate(images, 1):
        captions = []
        day = ""
        parent = image.parent
        while parent is not None:
            if parent.tag == "figure" and not captions:
                captions = [node.text("src") for node in parent.find_all("figcaption")]
            if parent in day_by_section:
                day = day_by_section[parent]
                break
            parent = parent.parent
        if image.tag == "svg":
            texts = [node.text() for node in image.find_all("text")]
        else:
            texts = _svg_image_text(image.attrs.get("src", ""))
        location = f"第 {day} 天" if day else "其他面板"
        lines.extend([f"### 图 {number} · {location}", ""])
        details = [("alt", image.attrs.get("alt", "")),
                   *(("图注", caption) for caption in captions),
                   *(("SVG 文字", text) for text in texts)]
        lines.extend(f"    {label} · {_compact(value)}" for label, value in details if value.strip())
        if not any(value.strip() for _, value in details):
            lines.append("    无可提取文字，请查看成品原图。")
        lines.append("")
    return lines


def _source_line(source: dict[str, str], label: str = "出处") -> str:
    values = [source.get(key) or "—" for key in ("data-v", "data-label", "data-t", "href")]
    return f"    {label} · {' · '.join(values)}"


def _term_line(term: Node) -> str:
    return f"    术语 · {_compact(term.text())} · {_compact(term.attrs['data-def'])}"


CONTENT_BLOCKS = {
    "article", "aside", "blockquote", "br", "caption", "dd", "details", "div", "dt",
    "figcaption", "figure", "footer", "h1", "h2", "h3", "h4", "h5", "h6", "header",
    "li", "ol", "p", "pre", "section", "summary", "table", "td", "th", "tr", "ul",
}
PANEL_NAMES = {"home": "首页", "test": "章末小测", "mist": "错题本"}


def _asides(node: Node):
    for child in node.children:
        if isinstance(child, Node):
            if excluded_lesson_block(child):
                yield child
            else:
                yield from _asides(child)


def _content_lines(root: Node, course_nodes: set[Node]) -> list[str]:
    lines = []
    text = []
    annotations = []

    def flush():
        value = _compact("".join(text))
        if value:
            lines.append(f"    {value}")
        lines.extend(annotations)
        text.clear()
        annotations.clear()

    def visit(node):
        if isinstance(node, str):
            text.append(node)
            return
        if node.tag in {"script", "style", "svg", "template"}:
            return
        if node in course_nodes:
            flush()
            for aside in _asides(node):
                visit(aside)
            return
        if node.has_class("src"):
            annotations.append(_source_line(node.attrs))
            return

        step = node.tag == "div" and node.has_class("step")
        header = next(iter(node.find_all("div", "step-h")), None) if step else None
        option = node.has_class("opt")
        block = node.tag in CONTENT_BLOCKS or option or node.tag == "textarea"
        if block:
            flush()
        if header:
            lines.extend(["", f"#### {_compact(_text(header))}", ""])
        answer = ""
        explanation = None
        if node.has_class("quiz"):
            question_id = node.attrs.get("data-id")
            if question_id:
                lines.append(f"    小测 · {question_id}")
            answer = node.attrs.get("data-answer") or node.attrs.get("data-correct")
            explanation = next((child for child in node.children
                                if isinstance(child, Node) and child.has_class("explain")), None)
        if option:
            key = node.attrs.get("data-k") or node.attrs.get("value")
            text.append(f"选项 {key} · " if key else "选项 · ")

        # Separate the template's badges and recap heading from the surrounding text.
        badge = node.has_class("lab") or node.has_class("skip") or (
            node.tag == "b" and node.parent and node.parent.has_class("recap")
        )
        if badge:
            text.append(" ")
        for child in node.children:
            if child is not header and child is not explanation:
                visit(child)
        if badge:
            text.append(" ")
        if answer:
            flush()
            lines.append(f"    正确答案 · {answer}")
        if explanation is not None:
            visit(explanation)
        if node.has_class("term") and "data-def" in node.attrs:
            annotations.append(_term_line(node))
        if node.tag == "textarea" and node.attrs.get("placeholder"):
            annotations.append(f"    练习提示 · {_compact(node.attrs['placeholder'])}")
        if "data-prompt" in node.attrs:
            annotations.append(f"    复制提问 · {_compact(node.attrs['data-prompt'])}")
        if block:
            flush()

    visit(root)
    flush()
    return lines


def _other_content(page: Node, course_nodes: set[Node]) -> list[str]:
    lines = ["## 表外内容", ""]
    days = {section: day for day, section in day_sections(page)}
    for pane in page.find_all("section", "pane"):
        key = pane.attrs.get("data-pane", "")
        label = f"第 {days[pane]} 天" if pane in days else PANEL_NAMES.get(key, key or "其他面板")
        lines.extend([f"### {label}", "", *_content_lines(pane, course_nodes), ""])
    notes = [node for node in page.find_all() if node.has_class("top") or node.has_class("internal")]
    if notes:
        lines.extend(["### 页面其他说明", ""])
        for node in notes:
            lines.extend(_content_lines(node, course_nodes))
        lines.append("")
    return lines


def full_checklist(page: Node, units: list[Unit]) -> str:
    lines = ["# 核对全文清单", "", "编号对应核对报告的出处单位。", ""]
    for index, unit in enumerate(units):
        lines.extend([f"## #{index + 1} · 第 {unit.day} 天", ""])
        if unit.kind == "list":
            for item, node in enumerate((node for node in lesson_descendants(unit.node) if node.tag == "li"), 1):
                lines.append(f"    第 {item} 项 · {_compact(_text(node, skip_lists=True, lesson_only=True))}")
        else:
            lines.append(f"    {_compact(_text(unit.node, lesson_only=True))}")
        sources = unit_sources(units, index)
        label = "出处" if unit.srcs else "继承出处"
        lines.extend(_source_line(source, label) for source in sources)
        if not sources:
            lines.append("    出处 · 缺少出处")
        lines.extend(_term_line(term) for term in lesson_descendants(unit.node)
                     if term.has_class("term") and "data-def" in term.attrs)
        lines.append("")
    lines.extend(["## 图", "", *(_figure_lines(page) or ["无图。", ""])])
    lines.extend(_other_content(page, {unit.node for unit in units}))
    return "\n".join(lines)


def main() -> None:
    parser = CommandParser(description="提取今天学的段落并生成核对清单")
    parser.add_argument("page", type=Path)
    parser.add_argument("-o", required=True, type=Path)
    parser.add_argument("--auditor", default="")
    parser.add_argument("--full", action="store_true", help="另写一份 <报告文件名>-full.md 全文清单")
    args = parser.parse_args()
    header = {"成品": str(args.page), "核对者": args.auditor, "日期": date.today().isoformat()}
    try:
        page = parse_html(args.page.read_text(encoding="utf-8"))
        units = lesson_units(page)
        full_path = args.o.with_name(f"{args.o.stem}-full.md") if args.full else None
        outputs = [args.o, full_path] if full_path else [args.o]
        if any(path.resolve() == args.page.resolve() for path in outputs):
            raise ValueError("输出路径不能与成品相同")
        if full_path and full_path.resolve() == args.o.resolve():
            raise ValueError("报告和全文清单的输出路径不能相同")
        args.o.parent.mkdir(parents=True, exist_ok=True)
        write_report(args.o, header, _audit_rows(units))
        if full_path:
            full_path.write_text(full_checklist(page, units), encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
