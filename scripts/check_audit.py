"""Validate audit coverage, verdicts, subtitle quotations and timestamps."""

from bisect import bisect_right
from collections import Counter
from pathlib import Path
import re

if __package__:
    from .audit_report import Row, VERDICTS, parse_report
    from .soc_common import CommandParser, lesson_units, norm_text, parse_html, parse_time, read_transcript
else:
    from audit_report import Row, VERDICTS, parse_report
    from soc_common import CommandParser, lesson_units, norm_text, parse_html, parse_time, read_transcript


class SubtitleSearch:
    def __init__(self, path: Path):
        pieces = []
        self.offsets = []
        self.times = []
        offset = 0
        for time, line in read_transcript(path).lines:
            normalized = norm_text(line)
            if normalized:
                self.offsets.append(offset)
                self.times.append(time)
                pieces.append(normalized)
                offset += len(normalized)
        self.text = "".join(pieces)

    def match_times(self, quote: str):
        offset = self.text.find(quote)
        while offset != -1:
            yield self.times[bisect_right(self.offsets, offset) - 1]
            offset = self.text.find(quote, offset + 1)


def _has_other_findings(report: str) -> bool:
    visible = re.sub(r"<!--.*?-->", "", report, flags=re.DOTALL)
    heading = re.search(r"(?m)^ {0,3}##[ \t]+其他发现(?:[ \t]+#+)?[ \t]*$", visible)
    if heading is None:
        return False
    remainder = visible[heading.end():]
    section = re.split(r"(?m)^ {0,3}#{1,2}(?:[ \t]+|$)", remainder, maxsplit=1)[0]
    return bool(section.strip())


def check_audit(rows: list[Row], page_html: str, transcripts_dir: str | Path,
                tolerance: int = 15) -> list[tuple[str, str]]:
    issues = []
    covered = Counter((row.day, row.start) for row in rows)
    for unit in lesson_units(parse_html(page_html)):
        key = (unit.day, unit.start)
        if covered[key]:
            covered[key] -= 1
        else:
            issues.append(("A1", f"第 {unit.day} 天「{unit.start}」：核对报告缺少此段"))
    videos = {}
    for row in rows:
        location = f"第 {row.no} 行「{row.start}」"
        if row.verdict not in VERDICTS:
            issues.append(("A2", f"{location}：判定为空或无效"))

        quote = norm_text(row.quote)
        if not quote:
            if row.verdict != "讲稿里没有":
                issues.append(("A3", f"{location}：缺少可核对的讲稿原文"))
            continue

        video = row.video
        if not video or "/" in video or "\\" in video or video in {".", ".."}:
            issues.append(("A4", f"{location}：字幕文件名缺失或无效"))
            continue
        if video not in videos:
            path = Path(transcripts_dir) / f"{video}.txt"
            try:
                videos[video] = SubtitleSearch(path)
            except FileNotFoundError:
                videos[video] = None
        search = videos[video]
        if search is None:
            issues.append(("A4", f"{location}：找不到 {video}.txt"))
            continue
        times = list(search.match_times(quote))
        if not times:
            issues.append(("A4", f"{location}：讲稿原文未在 {video} 中找到"))
            continue
        try:
            reported = parse_time(row.time)
        except ValueError:
            issues.append(("A5", f"{location}：引用时间为空或无效"))
            continue
        difference = min(abs(time - reported) for time in times)
        if difference > tolerance:
            issues.append(("A5", f"{location}：引用时间与最近匹配相差 {difference} 秒"))
    return issues


def main() -> None:
    parser = CommandParser(description="检查核对报告的覆盖率、引文及时间")
    parser.add_argument("report", type=Path)
    parser.add_argument("--page", required=True, type=Path)
    parser.add_argument("--transcripts", required=True, type=Path)
    parser.add_argument("--tolerance", type=int, default=15)
    args = parser.parse_args()
    if args.tolerance < 0:
        parser.error("时间容差不能为负数")
    if not args.transcripts.is_dir():
        parser.error("字幕目录不存在")
    try:
        report = args.report.read_text(encoding="utf-8-sig")
        _, rows = parse_report(report)
        issues = check_audit(rows, args.page.read_text(encoding="utf-8"),
                             args.transcripts, args.tolerance)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for code, message in issues:
        print(f"错误 [{code}] {message}")
    missing_findings = not _has_other_findings(report)
    if missing_findings:
        print("警告 [A6] 其他发现缺失或为空，请补上发现或说明已核对的范围")
    if issues:
        raise SystemExit(1)
    print(f"通过：0 错误，{int(missing_findings)} 警告")


if __name__ == "__main__":
    main()
