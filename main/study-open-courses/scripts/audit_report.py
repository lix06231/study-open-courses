"""Read and write the Markdown audit table."""

from dataclasses import astuple, dataclass
from pathlib import Path
import re

VERDICTS = ("对", "错", "讲稿里没有", "过度绝对", "例子错位", "数量或顺序错")
COLUMNS = ("#", "天", "段落开头", "判定", "视频", "时间", "讲稿原文", "建议")
HEADER_KEYS = ("成品", "核对者", "日期")


@dataclass
class Row:
    no: int
    day: str
    start: str
    verdict: str
    video: str
    time: str
    quote: str
    advice: str


def _split_table(row: str) -> list[str]:
    if not row.startswith("|") or not row.endswith("|"):
        raise ValueError("核对表行须以竖线开始和结束")
    cells = re.split(r"([\\][\\|]|\|)", row[1:-1])
    parts = [""]
    for part in cells:
        if part == "|":
            parts.append("")
        elif part in ("\\\\", "\\|"):
            parts[-1] += part[1]
        else:
            parts[-1] += part
    return [part.strip() for part in parts]


def read_report(path: str | Path) -> tuple[dict[str, str], list[Row]]:
    return parse_report(Path(path).read_text(encoding="utf-8-sig"))


def parse_report(report: str) -> tuple[dict[str, str], list[Row]]:
    lines = report.splitlines()
    if not lines or lines[0].strip() != "# 核对报告":
        raise ValueError("缺少「# 核对报告」标题")
    header = {}
    for index, line in enumerate(lines[1:], 1):
        if line.strip().startswith("|"):
            break
        match = re.fullmatch(r"-\s*(成品|核对者|日期)[:：]\s*(.*)", line.strip())
        if match:
            header[match[1]] = match[2]
    else:
        raise ValueError("缺少核对表")
    if tuple(_split_table(lines[index].strip())) != COLUMNS:
        raise ValueError("核对表列名无效")
    if index + 1 >= len(lines):
        raise ValueError("缺少核对表分隔行")
    divider = _split_table(lines[index + 1].strip())
    if len(divider) != len(COLUMNS) or not all(re.fullmatch(r":?---+:?", part) for part in divider):
        raise ValueError("核对表分隔行无效")
    rows = []
    for number, line in enumerate(lines[index + 2:], index + 3):
        line = line.strip()
        if not line:
            break
        parts = _split_table(line)
        if len(parts) != len(COLUMNS) or not re.fullmatch(r"[0-9]+", parts[0]):
            raise ValueError(f"核对表第 {number} 行的列数或序号无效")
        rows.append(Row(int(parts[0]), *parts[1:]))
    return header, rows


def _markdown_row(cells) -> str:
    escaped = [str(cell).replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ")
               for cell in cells]
    return "| " + " | ".join(escaped) + " |"


def write_report(path: str | Path, header: dict[str, str], rows: list[Row]) -> None:
    lines = ["# 核对报告", *(f"- {key}: {header.get(key, '')}" for key in HEADER_KEYS), "",
             _markdown_row(COLUMNS), _markdown_row(["---"] * len(COLUMNS))]
    lines.extend(_markdown_row(astuple(row)) for row in rows)
    lines.extend(["", "## 其他发现", "",
                   "<!-- 逐条记录位置和证据。查完没有发现时，写「未发现问题（已扫：……）」。 -->"])
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")
