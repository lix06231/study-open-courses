"""Score an audit report against a seeded-error answer key."""

from collections import defaultdict, deque
import json
from pathlib import Path

if __package__:
    from .audit_report import Row, VERDICTS, read_report
    from .soc_common import CommandParser, norm_text
else:
    from audit_report import Row, VERDICTS, read_report
    from soc_common import CommandParser, norm_text


def _key(start: str) -> str:
    return norm_text(start)[:12]


def score(rows: list[Row], answers: list[dict[str, str]]) -> dict:
    unmatched = defaultdict(deque)
    if not isinstance(answers, list):
        raise ValueError("答案表必须是 JSON 数组")
    for index, answer in enumerate(answers):
        if (not isinstance(answer, dict) or not isinstance(answer.get("start"), str)
                or not _key(answer["start"]) or answer.get("type") not in VERDICTS[1:]):
            raise ValueError(f"第 {index + 1} 条答案的段落开头或类型无效")
        unmatched[_key(answer["start"])].append(index)
    hits = []
    hit_indices = set()
    false_positives = []
    for row in rows:
        if row.verdict not in VERDICTS:
            raise ValueError(f"报告第 {row.no} 行含空白或无效判定")
        if row.verdict == "对":
            continue
        found = unmatched[_key(row.start)]
        if found:
            index = found.popleft()
            hit_indices.add(index)
            hits.append({"start": answers[index]["start"], "type": answers[index]["type"],
                         "verdict": row.verdict})
        else:
            false_positives.append({"start": row.start, "verdict": row.verdict})

    misses = [answer for index, answer in enumerate(answers) if index not in hit_indices]
    correctly_typed = sum(hit["type"] == hit["verdict"] for hit in hits)
    predicted = len(hits) + len(false_positives)
    return {"recall": len(hits) / len(answers) if answers else 0.0,
            "precision": len(hits) / predicted if predicted else 0.0,
            "type_accuracy": correctly_typed / len(hits) if hits else 0.0,
            "hits": hits, "misses": misses, "false_positives": false_positives}


def main() -> None:
    parser = CommandParser(description="按答案表计算埋错样章核对得分")
    parser.add_argument("report", type=Path)
    parser.add_argument("--answers", required=True, type=Path)
    args = parser.parse_args()
    try:
        _, rows = read_report(args.report)
        answers = json.loads(args.answers.read_text(encoding="utf-8-sig"))
        result = score(rows, answers)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
