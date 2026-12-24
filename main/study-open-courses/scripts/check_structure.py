"""Check the four-step lesson structure and its source references."""

import base64
from collections import Counter
from pathlib import Path
import re
import unicodedata
from urllib.parse import unquote
from xml.etree import ElementTree

if __package__:
    from .soc_common import CommandParser, day_sections, lesson_steps, lesson_units, parse_html, parse_time
    from .soc_common import lesson_unit_text, read_transcript, unit_sources
else:
    from soc_common import CommandParser, day_sections, lesson_steps, lesson_units, parse_html, parse_time
    from soc_common import lesson_unit_text, read_transcript, unit_sources

STEP_NAMES = ("热身", "今天学", "马上试", "用到你身上")
MIN_CHARS = 1200
MAX_CHARS = 2500
HAN_NAMES = ("CJK UNIFIED IDEOGRAPH-", "CJK COMPATIBILITY IDEOGRAPH-")
FIGURE_TAGS = ("img", "svg", "picture", "object", "canvas")
MIN_FIG_FONT = 16      # 按 600 宽画布折算的最小字号；375px 手机上约 9px
MAX_KEY_POINTS = 3
MAX_MARKS_PER_DAY = 8
FIGURE_REF = re.compile(r"(?<![试意地企构拼])图(?:里|中)|[这那][幅张]图|[上下左右]图|[如见]图")


def _visible_text(node) -> str:
    if node.tag in ("script", "style"):
        return ""
    return "".join(child if isinstance(child, str) else _visible_text(child) for child in node.children)


def _svg_root(text: str):
    try:
        return ElementTree.fromstring(text)
    except ElementTree.ParseError:
        return None


def _svg_from_src(src: str):
    metadata, separator, payload = src.partition(",")
    if not separator or metadata.split(";", 1)[0].strip().lower() != "data:image/svg+xml":
        return None
    try:
        raw = base64.b64decode(payload).decode("utf-8") if ";base64" in metadata.lower() else unquote(payload)
    except (ValueError, UnicodeDecodeError):
        return None
    return _svg_root(raw)


def _number(value: str | None) -> float | None:
    match = re.fullmatch(r"\s*([0-9]*\.?[0-9]+)\s*(px)?\s*", value or "")
    return float(match[1]) if match else None


def svg_min_font(root) -> float | None:
    """Smallest font size in the SVG, scaled to a 600-unit-wide canvas."""
    view_box = (root.get("viewBox") or "").replace(",", " ").split()
    width = float(view_box[2]) if len(view_box) == 4 else _number(root.get("width"))
    if not width:
        return None
    sizes = []
    for element in root.iter():
        sizes.append(_number(element.get("font-size")))
        style = re.search(r"font-size\s*:\s*([^;]+)", element.get("style") or "")
        sizes.append(_number(style[1]) if style else None)
    sizes = [size for size in sizes if size]
    return min(sizes) * 600 / width if sizes else None


def _step_name(header) -> str:
    return re.sub(r"^\s*[1-4]\s*", "", header.text("t")).strip()


def check(page_html: str, transcripts_dir: str | Path | None = None,
          min_min: int = 18, max_min: int = 20,
          min_chars: int = MIN_CHARS, max_chars: int = MAX_CHARS) -> list[tuple[str, str, str]]:
    issues, _ = _inspect(page_html, transcripts_dir, min_min, max_min, min_chars, max_chars)
    return issues


def _inspect(page_html: str, transcripts_dir: str | Path | None,
             min_min: int, max_min: int, min_chars: int, max_chars: int
             ) -> tuple[list[tuple[str, str, str]], list[tuple[str, int, int]]]:
    page = parse_html(page_html)
    issues = []
    stats = []

    def report(code, location, message):
        issues.append(("警告" if code.startswith("W") else "错误",
                       code, f"{location}：{message}"))

    days = day_sections(page)
    units = lesson_units(page)
    chars_by_day = Counter()
    for unit in units:
        chars_by_day[unit.day] += sum(char == "〇" or unicodedata.name(char, "").startswith(HAN_NAMES)
                                      for char in lesson_unit_text(unit.node))
    if not days:
        report("S1", "页面", "缺少每日面板")
    for day, section in days:
        location = f"第 {day} 天"
        steps = section.find_all("div", "step")
        headers = [next(iter(step.find_all("div", "step-h")), None) for step in steps]
        names = [_step_name(header) if header else "" for header in headers]
        if (len(steps) != len(STEP_NAMES)
                or any(not name.startswith(expected) for name, expected in zip(names, STEP_NAMES))
                or lesson_steps(section) != steps[1:2]):
            report("S1", location, "步骤须依次为热身、今天学、马上试、用到你身上")

        minutes = []
        for header in headers:
            durations = header.find_all("span", "t") if header else []
            match = re.fullmatch(r"([0-9]+)\s*分钟", durations[0].text().strip()) if len(durations) == 1 else None
            if match:
                minutes.append(int(match[1]))
        total_minutes = sum(minutes)
        if len(minutes) != len(steps):
            report("S2", location, "每个步骤须有一条分钟标注")
        elif not min_min <= total_minutes <= max_min:
            report("S2", location, f"用时合计 {total_minutes} 分钟，须为 {min_min}–{max_min} 分钟")
        lessons = lesson_steps(section)
        if not any(not recap.has_class("key-points")
                   for lesson in lessons for recap in lesson.find_all("div", "recap")):
            report("W1", location, "今天学缺少一句话回顾")
        for box in (box for lesson in lessons for box in lesson.find_all("div", "key-points")):
            items = len(box.find_all("li"))
            if items > MAX_KEY_POINTS:
                report("W7", location, f"要点框有 {items} 条，最多 {MAX_KEY_POINTS} 条")
        marks = [mark for lesson in lessons for mark in lesson.find_all("mark")]
        if len(marks) > MAX_MARKS_PER_DAY:
            report("W6", location, f"今天学有 {len(marks)} 处高亮，最多 {MAX_MARKS_PER_DAY} 处")
        per_block = Counter()
        for mark in marks:
            snippet = f"高亮「{mark.text().strip()[:12]}」"
            node = mark.parent
            while node is not None and node.tag not in ("p", "li"):
                if node.tag == "div" and (node.has_class("extra") or node.has_class("recap")):
                    report("W6", location, f"{snippet}在补充框或要点框里：高亮只标正文里的课程结论")
                    break
                node = node.parent
            if node is not None and node.tag in ("p", "li"):
                per_block[id(node)] += 1
            if mark.find_all("a", "src"):
                report("W6", location, f"{snippet}包住了出处")
        if any(count > 1 for count in per_block.values()):
            report("W6", location, "有段落高亮了不止 1 处：每段最多 1 处")
        count = chars_by_day[day]
        stats.append((day, total_minutes, count))
        if not min_chars <= count <= max_chars:
            report("W4", location, f"今天学共 {count} 个汉字，参考范围为 {min_chars}–{max_chars} 字")

    seen = set()
    for index, unit in enumerate(units):
        location = f"第 {unit.day} 天「{unit.start}」"
        if not unit_sources(units, index):
            report("S3", location, "缺少出处")
        if unit.start in seen:
            report("W2", location, "段落开头与前文重复")
        seen.add(unit.start)

    durations_by_video = {}
    for source in page.find_all("a", "src"):
        name = source.attrs.get("data-label") or source.text().strip() or "出处"
        stamp = source.attrs.get("data-t", "")
        try:
            seconds = parse_time(stamp)
        except ValueError:
            seconds = None
            report("S4", name, "data-t 为空或格式无效")
        if transcripts_dir is None:
            continue

        video = source.attrs.get("data-v", "")
        if not video.strip() or "/" in video or "\\" in video or video in {".", ".."}:
            report("S6", name, "data-v 缺失或无效")
            continue
        if video not in durations_by_video:
            try:
                transcript = read_transcript(Path(transcripts_dir) / f"{video}.txt")
                durations_by_video[video] = parse_time(transcript.meta["duration"])
            except (OSError, ValueError, KeyError) as error:
                durations_by_video[video] = str(error)
        duration = durations_by_video[video]
        if isinstance(duration, str):
            report("S6", name, f"无法读取 {video} 的字幕时长（{duration}）")
        elif seconds is not None and seconds > duration:
            report("S6", name, f"出处时间 {stamp} 超过 {video} 的时长")

    for extra in page.find_all("div", "extra"):
        if not any("不是课程原话" in label.text() for label in extra.find_all("span", "lab")):
            report("S5", "补充理解", "缺少「不是课程原话」标签")
    for element in page.find_all():
        if "data-illustrative" in element.attrs and "示意数据" not in element.text():
            report("S7", element.tag, "已标记为示意数据，须注明「示意数据」")
    leftovers = sorted(set(re.findall(r"\[\[[0-9]{2,}@[^\[\]]*\]?\]?", _visible_text(page))))
    if leftovers:
        report("S8", "页面", f"残留未转换的出处标记 {'、'.join(leftovers)}：用 fill_sources.py --markers 生成正文后再组装")
    figures = [(node, _svg_from_src(node.attrs.get("src", ""))) for node in page.find_all("img")]
    for node in page.find_all("svg"):
        markup = page_html[node.start_offset:node.end_offset]
        if not markup.rstrip().endswith("</svg>"):
            markup += "</svg>"
        figures.append((node, _svg_root(markup)))
    for node, root in figures:
        size = svg_min_font(root) if root is not None else None
        if size is not None and size < MIN_FIG_FONT - 0.01:
            label = (node.attrs.get("alt") or "").strip()[:16] or "无 alt"
            report("W5", f"图「{label}」",
                   f"最小字号折算到 600 宽画布为 {size:.1f}（手机上约 {size * 340 / 600:.0f}px），"
                   f"须不小于 {MIN_FIG_FONT}")
    if not any(page.find_all(tag) for tag in FIGURE_TAGS):
        refs = sorted({match[0] for match in FIGURE_REF.finditer(_visible_text(page))})
        if refs:
            report("W3", "页面", f"正文提到「{'」「'.join(refs)}」，但页面没有图："
                   "补图，或改写成“视频画面里……”并给时间")
    return issues, stats


def main() -> None:
    parser = CommandParser(description="检查每日学习版 HTML 结构")
    parser.add_argument("page", type=Path)
    parser.add_argument("--transcripts", type=Path)
    parser.add_argument("--min", type=int, default=18)
    parser.add_argument("--max", type=int, default=20)
    parser.add_argument("--min-chars", type=int, default=MIN_CHARS, help="今天学汉字数下限（默认 %(default)s）")
    parser.add_argument("--max-chars", type=int, default=MAX_CHARS, help="今天学汉字数上限（默认 %(default)s）")
    parser.add_argument("--stats", action="store_true", help="通过时输出每日用时和今天学汉字数")
    args = parser.parse_args()
    if args.min < 0 or args.max < args.min:
        parser.error("分钟范围无效")
    if args.min_chars < 0 or args.max_chars < args.min_chars:
        parser.error("字数范围无效")
    if args.transcripts is not None and not args.transcripts.is_dir():
        parser.error("字幕目录不存在")
    try:
        issues, stats = _inspect(args.page.read_text(encoding="utf-8"), args.transcripts,
                                 args.min, args.max, args.min_chars, args.max_chars)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for level, code, message in issues:
        print(f"{level} [{code}] {message}")
    if any(level == "错误" for level, _, _ in issues):
        raise SystemExit(1)
    if args.stats:
        for day, minutes, chars in stats:
            print(f"第 {day} 天：{minutes} 分钟，今天学 {chars} 个汉字")
    print(f"通过：0 错误，{len(issues)} 警告")


if __name__ == "__main__":
    main()
