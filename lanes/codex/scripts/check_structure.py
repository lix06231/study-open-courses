"""Check the four-step lesson structure and its source references."""

from pathlib import Path
import re

if __package__:
    from .soc_common import CommandParser, day_sections, lesson_steps, lesson_units, parse_html, parse_time
    from .soc_common import read_transcript, unit_sources
else:
    from soc_common import CommandParser, day_sections, lesson_steps, lesson_units, parse_html, parse_time
    from soc_common import read_transcript, unit_sources

STEP_NAMES = ("热身", "今天学", "马上试", "用到你身上")


def _step_name(header) -> str:
    return re.sub(r"^\s*[1-4]\s*", "", header.text("t")).strip()


def check(page_html: str, transcripts_dir: str | Path | None = None,
          min_min: int = 18, max_min: int = 20) -> list[tuple[str, str, str]]:
    page = parse_html(page_html)
    issues = []

    def report(code, location, message):
        issues.append(("警告" if code.startswith("W") else "错误",
                       code, f"{location}：{message}"))

    days = day_sections(page)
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
        if len(minutes) != len(steps):
            report("S2", location, "每个步骤须有一条分钟标注")
        elif not min_min <= sum(minutes) <= max_min:
            report("S2", location, f"用时合计 {sum(minutes)} 分钟，须为 {min_min}–{max_min} 分钟")
        if not any(lesson.find_all("div", "recap") for lesson in lesson_steps(section)):
            report("W1", location, "今天学缺少一句话回顾")

    units = lesson_units(page)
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
    return issues


def main() -> None:
    parser = CommandParser(description="检查每日学习版 HTML 结构")
    parser.add_argument("page", type=Path)
    parser.add_argument("--transcripts", type=Path)
    parser.add_argument("--min", type=int, default=18)
    parser.add_argument("--max", type=int, default=20)
    args = parser.parse_args()
    if args.min < 0 or args.max < args.min:
        parser.error("分钟范围无效")
    if args.transcripts is not None and not args.transcripts.is_dir():
        parser.error("字幕目录不存在")
    try:
        issues = check(args.page.read_text(encoding="utf-8"), args.transcripts, args.min, args.max)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for level, code, message in issues:
        print(f"{level} [{code}] {message}")
    if any(level == "错误" for level, _, _ in issues):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
