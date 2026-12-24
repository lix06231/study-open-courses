"""Flag possible losses of qualification between lesson text and subtitles."""

import re
import sys
from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

if __package__:
    from .soc_common import (
        Node, Unit, day_sections, fmt_time, lesson_unit_text, lesson_units, paragraph_start,
        parse_html, parse_time, read_transcript, unit_sources,
    )
else:
    from soc_common import (
        Node, Unit, day_sections, fmt_time, lesson_unit_text, lesson_units, paragraph_start,
        parse_html, parse_time, read_transcript, unit_sources,
    )

# 只有强限定词参与标记：讲者明确在留余地。can、many、most、some、several、one of
# 多半表示能力或数量，几乎每段都有，第 5 轮试用时把 99 段里的 76 段都标了出来，所以不计入。
ENGLISH_HEDGES = (
    "may", "might", "could", "probably", "likely", "possibly", "perhaps", "maybe",
    "tend to", "tends to", "often", "usually", "generally", "sometimes", "seem", "seems",
    "it feels like", "kind of", "sort of", "a bit", "a little", "almost", "pretty much",
    "I think", "I believe", "not always", "not necessarily",
)
CHINESE_HEDGES = (
    "可能", "也许", "或许", "大概", "往往", "通常", "一般", "经常", "常常", "有时", "似乎",
    "好像", "看起来", "几乎", "差不多", "我觉得", "我认为", "讲者认为", "某种程度",
    "有点", "多半", "倾向", "大约", "大致", "稍微", "某种", "一些", "不一定", "未必", "不见得",
)
# 把话说重：正文用了这些词，字幕窗口里却没有对应的强说法，就标「可能加重」。
CHINESE_INTENSIFIERS = (
    "完全", "总是", "一定", "绝不", "绝对", "从不", "从来不", "永远", "必然", "根本",
    "肯定", "彻底", "毫无", "不可能", "无论如何",
)
ENGLISH_STRONG = (
    "always", "never", "completely", "totally", "entirely", "absolutely", "definitely",
    "certainly", "must", "impossible", "cannot", "can't", "fully", "at all", "no way",
    "guarantee", "guaranteed", "for sure", "of course", "whatsoever", "100%",
    "fundamentally", "absolute", "perfect", "perfectly", "exactly", "precisely", "every",
    "none", "nothing", "no one",
)
# “有时”被写成“经常”这类：字幕说 sometimes，正文没有“有时”，却用了更强的频率词。
SOMETIMES_EN = ("sometimes", "occasionally", "at times")
SOMETIMES_ZH = ("有时", "偶尔", "有些时候", "时而")
OFTEN_ZH = ("经常", "常常", "往往", "通常", "总是", "一般")
# “并不总是可行”被写成“并不可行”：字幕有 not always，正文却没有对应的说法。
NOT_ALWAYS_ZH = ("不一定", "未必", "不总", "并非总", "不见得", "并非都", "不都", "不是所有", "并非所有",
                 "不全", "并不全", "不完全", "不是每")
# kind of / sort of 前面是限定词（a、the、this、any……）时是“一种”，后面接 like 时是打比方，都不算留余地。
KIND_DETERMINERS = {
    "a", "an", "the", "this", "that", "these", "those", "what", "which", "any", "every",
    "each", "some", "one", "same", "different", "other", "another", "certain", "new", "right",
    "my", "your", "our", "their", "his", "her", "its",
}
LOOK_BACK = 10
LOOK_AHEAD = 60

_english_terms = [r"\s+".join(map(re.escape, term.split())) for term in ENGLISH_HEDGES]
ENGLISH_PATTERN = re.compile(r"\b(?:" + "|".join(_english_terms) + r")\b", re.IGNORECASE | re.ASCII)
CHINESE_PATTERN = re.compile("|".join(map(re.escape, sorted(CHINESE_HEDGES, key=len, reverse=True))))
_strong_terms = [r"\s+".join(map(re.escape, term.split())) for term in ENGLISH_STRONG]
STRONG_PATTERN = re.compile(r"(?<![\w'])(?:" + "|".join(_strong_terms) + r")(?![\w'])", re.IGNORECASE)
NOT_ALWAYS = re.compile(r"\bnot\s+(?:always|necessarily|completely|entirely|fully|all)\b", re.IGNORECASE)
# “不一定”“不完全”是在留余地，先去掉，免得里面的“一定”“完全”被当成加重。
NEGATED_PATTERN = re.compile(r"[不未没并]+(?:是)?(?:一定|完全|总是|绝对|肯定|必然|彻底)|说不定")
INTENSIFIER_PATTERN = re.compile("|".join(map(re.escape, sorted(CHINESE_INTENSIFIERS, key=len, reverse=True))))
SOMETIMES_PATTERN = re.compile(r"\b(?:" + "|".join(r"\s+".join(t.split()) for t in SOMETIMES_EN) + r")\b",
                               re.IGNORECASE)


@dataclass(frozen=True)
class Hit:
    seconds: int
    line: str
    words: tuple[str, ...]
    strong: tuple[str, ...] = ()


def _english_hedges(line: str) -> tuple[str, ...]:
    words = []
    for match in ENGLISH_PATTERN.finditer(line):
        word = match[0]
        if word.lower().split()[0] in {"kind", "sort"}:
            before = re.findall(r"[A-Za-z']+", line[:match.start()])
            after = re.match(r"\s*([A-Za-z']+)", line[match.end():])
            if (before and before[-1].lower() in KIND_DETERMINERS) or (after and after[1].lower() == "like"):
                continue
        words.append(word)
    return tuple(words)


class ChecklistParser(ArgumentParser):
    def error(self, message: str) -> None:
        self.exit(0, f"警告：{message}\n")


def _source_key(source: dict[str, str]) -> tuple[str, str]:
    return source.get("data-v", ""), source.get("data-t", "")


def _citation(video: str, stamp: str) -> tuple[str, int]:
    if not video.strip() or "/" in video or "\\" in video or video in {".", ".."}:
        raise ValueError("缺少有效的 data-v")
    return video, parse_time(stamp)


def _deep_units(page: Node) -> list[Unit]:
    days = {section: day for day, section in day_sections(page)}
    units = {}
    for link in page.find_all("a", "src"):
        block = None
        parent = link.parent
        while parent is not None:
            if block is None and parent.tag in {"p", "li"}:
                block = parent
            if parent.tag == "details" and parent.has_class("deep"):
                break
            parent = parent.parent
        if parent is None or block is None:
            continue
        if block not in units:
            while parent is not None and parent not in days:
                parent = parent.parent
            units[block] = Unit(days.get(parent, ""), block.tag, block, paragraph_start(block), [])
        units[block].srcs.append(link.attrs)
    return sorted(units.values(), key=lambda unit: unit.node.start_offset)


def _transcript_hits(path: Path) -> list[Hit]:
    hits = []
    for seconds, line in read_transcript(path).lines:
        words = _english_hedges(line)
        strong = tuple(STRONG_PATTERN.findall(NOT_ALWAYS.sub(" ", line)))
        hits.append(Hit(seconds, line, words, strong))
    return sorted(hits, key=lambda hit: hit.seconds)


def _find_hits(sources, times, hits_by_video) -> dict[tuple[str, int], Hit]:
    matches = {}
    for video, seconds in sources:
        anchors = times[video]
        next_index = bisect_right(anchors, seconds)
        end = seconds + LOOK_AHEAD
        if next_index < len(anchors):
            # The subtitle starting at the next citation belongs to that citation.
            end = min(end, anchors[next_index] - 1)
        start = seconds - LOOK_BACK
        previous = bisect_left(anchors, seconds) - 1
        if previous >= 0:
            # Subtitles up to the previous citation belong to that citation.
            start = max(start, anchors[previous] + 1)
        for index, hit in enumerate(hits_by_video[video]):
            if hit.seconds > end:
                break
            if hit.seconds >= start:
                matches[video, index] = hit
    return matches


def _status(unit: Unit, matches: dict[tuple[str, int], Hit]) -> tuple[str, tuple[str, ...]] | None:
    text = lesson_unit_text(unit.node)
    english = sum(len(hit.words) for hit in matches.values())
    chinese = len(CHINESE_PATTERN.findall(text))
    if english and not chinese:
        return "待查", ()
    # 列表每项各说一件事，限定词各管各的，差 1 个就标；段落差 2 个才标。
    if english - chinese >= (1 if unit.kind == "list" else 2):
        return "可能缺", ()
    if matches:
        lines = " ".join(hit.line for hit in matches.values())
        if NOT_ALWAYS.search(lines) and not any(word in text for word in NOT_ALWAYS_ZH):
            return "可能缺", ("（缺“不一定”一类说法）",)
        intensifiers = INTENSIFIER_PATTERN.findall(NEGATED_PATTERN.sub("", text))
        if intensifiers and not any(hit.strong for hit in matches.values()):
            return "可能加重", tuple(dict.fromkeys(intensifiers))
        if SOMETIMES_PATTERN.search(lines) and not any(word in text for word in SOMETIMES_ZH):
            stronger = tuple(word for word in OFTEN_ZH if word in text)
            if stronger:
                return "可能加重", stronger
    return None


def checklist(page_html: str, transcripts_dir: Path) -> tuple[str, Counter, list[str], Counter]:
    page = parse_html(page_html)
    units = lesson_units(page)
    deep_units = _deep_units(page)
    times = defaultdict(set)
    warnings = {}
    citations = {}
    for source in page.find_all("a", "src"):
        try:
            key = _source_key(source.attrs)
            video, seconds = _citation(*key)
        except ValueError as error:
            label = source.attrs.get("data-v") or source.attrs.get("data-label") or source.text()
            warnings[f"出处「{label}」：{error}"] = None
            continue
        times[video].add(seconds)
        citations[key] = video, seconds

    anchors_by_video = {video: sorted(seconds) for video, seconds in times.items()}
    hits_by_video = {}
    for video in anchors_by_video:
        try:
            hits_by_video[video] = _transcript_hits(transcripts_dir / f"{video}.txt")
        except (OSError, ValueError) as error:
            warnings[f"无法读取 {video} 的字幕：{error}"] = None
            hits_by_video[video] = []

    lines = ["# 分寸词核对清单", "",
             "按出处附近的字幕筛查，请读上下文判断。窗口只到出处后 60 秒；"
             "表外内容（题解、术语、图）不在清单里。", ""]
    counts = Counter()
    by_section = Counter()
    for label, group in (("今天学", units), ("想深入", deep_units)):
        lines.extend([f"## {label}", ""])
        found = False
        for index, unit in enumerate(group):
            sources = unit_sources(units, index) if group is units else unit.srcs
            keys = dict.fromkeys(_source_key(source) for source in sources)
            refs = (citations[key] for key in keys if key in citations)
            matches = _find_hits(refs, anchors_by_video, hits_by_video)
            result = _status(unit, matches)
            if result is None:
                continue
            status, stronger = result
            found = True
            counts[status] += 1
            by_section[label, status] += 1
            number = f"#{index + 1}" if group is units else f"深读 #{index + 1}"
            day = f"第 {unit.day} 天" if unit.day else "其他面板"
            lines.extend([f"### {number} · {day} · {status} · {unit.start}", ""])
            if stronger:
                lines.extend([f"正文用词：{'、'.join(stronger)}", ""])
            for (video, _), hit in matches.items():
                for word in hit.words:
                    lines.append(f"    {video} [{fmt_time(hit.seconds)}] · {word} · {hit.line}")
            if stronger and not any(hit.words for hit in matches.values()):
                for (video, _), hit in list(matches.items())[:4]:
                    lines.append(f"    {video} [{fmt_time(hit.seconds)}] · {hit.line}")
            lines.append("")
        if not found:
            lines.extend(["无标记。", ""])
    if warnings:
        lines.extend(["## 读取提示", "", *(f"- {warning}" for warning in warnings), ""])
    return "\n".join(lines), counts, list(warnings), by_section


def main() -> None:
    parser = ChecklistParser(description="筛查课程字幕和中文正文的分寸词")
    parser.add_argument("page", type=Path)
    parser.add_argument("--transcripts", required=True, type=Path)
    parser.add_argument("-o", type=Path, help="将 Markdown 清单写入文件，省略则打印到终端")
    args = parser.parse_args()
    try:
        if not args.transcripts.is_dir():
            raise ValueError("字幕目录不存在")
        if args.o:
            output = args.o.resolve()
            if output == args.page.resolve() or output in {
                path.resolve() for path in args.transcripts.glob("*.txt")
            }:
                raise ValueError("输出路径不能覆盖成品或字幕")
        report, _, warnings, by_section = checklist(args.page.read_text(encoding="utf-8"), args.transcripts)
        if args.o:
            args.o.parent.mkdir(parents=True, exist_ok=True)
            args.o.write_text(report, encoding="utf-8")
        else:
            print(report, end="")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for warning in warnings:
        print(f"警告：{warning}", file=sys.stderr)
    print("；".join(f"{label}：待查 {by_section[label, '待查']} 处，可能缺 {by_section[label, '可能缺']} 处，"
                   f"可能加重 {by_section[label, '可能加重']} 处" for label in ("今天学", "想深入")))


if __name__ == "__main__":
    main()
