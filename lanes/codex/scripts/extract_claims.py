"""Create one audit row for each course-content unit."""

from datetime import date
from pathlib import Path

if __package__:
    from .audit_report import Row, write_report
    from .soc_common import CommandParser, lesson_units, parse_html, unit_sources
else:
    from audit_report import Row, write_report
    from soc_common import CommandParser, lesson_units, parse_html, unit_sources


def extract_claims(page_html: str) -> list[Row]:
    units = lesson_units(parse_html(page_html))
    rows = []
    for index, unit in enumerate(units):
        sources = unit_sources(units, index)
        source = sources[0] if sources else {}
        video = source.get("data-v") or source.get("data-label", "")
        rows.append(Row(index + 1, unit.day, unit.start, "", video, source.get("data-t", ""), "", ""))
    return rows


def main() -> None:
    parser = CommandParser(description="提取今天学的段落并生成核对清单")
    parser.add_argument("page", type=Path)
    parser.add_argument("-o", required=True, type=Path)
    parser.add_argument("--auditor", default="")
    args = parser.parse_args()
    header = {"成品": str(args.page), "核对者": args.auditor, "日期": date.today().isoformat()}
    try:
        write_report(args.o, header, extract_claims(args.page.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
