from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.check_hedges import checklist
from scripts.extract_claims import extract_claims
from scripts.soc_common import Transcript, fmt_time, write_transcript
from scripts.tests.test_normalize import run_script


def source(video, time, label="出处"):
    return f'<a class="src" data-v="{video}" data-t="{fmt_time(time)}">{label}</a>'


def lesson(contents, day=2):
    return (f'<section class="pane day" data-pane="{day}"><div class="step lesson">'
            f'{contents}</div></section>')


class HedgesTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.transcripts = self.root / "transcripts"
        self.transcripts.mkdir()
        self.page = self.root / "page.html"

    def video(self, name, *lines):
        write_transcript(Transcript({"duration": "5:00"}, list(lines)),
                         self.transcripts / f"{name}.txt")

    def test_windows_use_all_sources_and_next_time_in_same_video(self):
        self.video("01_main", (29, "may before"), (30, "TENDS TO work"),
                   (35, "Canopy and mayonnaise"), (49, "probably works"),
                   (50, "perhaps next citation"))
        self.video("02_other", (10, "I think it works"), (70, "often many"),
                   (71, "maybe after limit"))
        page = lesson(f'<p>后段{source("01_main", 50)}</p>'
                      f'<p>当前段{source("01_main", 40, "可能出处")}{source("02_other", 10)}</p>')
        report, counts, warnings, _ = checklist(page, self.transcripts)
        self.assertEqual(counts, {"待查": 2})
        self.assertEqual(warnings, [])
        row = extract_claims(page)[1]
        self.assertIn(f"### #{row.no} · 第 {row.day} 天 · 待查 · {row.start}", report)
        current = report.split("### #2", 1)[1]
        for evidence in ("01_main [0:30] · TENDS TO · TENDS TO work",
                         "01_main [0:49] · probably · probably works",
                         "02_other [0:10] · I think · I think it works",
                         "02_other [1:10] · often · often many"):
            self.assertIn(evidence, current)
        for excluded in ("may before", "Canopy", "next citation", "after limit"):
            self.assertNotIn(excluded, current)

    def test_overlapping_sources_and_repeated_cues(self):
        self.video("01_main", (39, "Can it? It may."), (80, "might work"),
                   (80, "might work another way"), (81, "seems likely"))
        page = lesson(f'<p>也许会发生{source("01_main", 40)}{source("01_main", 45)}</p>'
                      f'<p>往往发生{source("01_main", 80)}</p>')
        report, counts, _, _ = checklist(page, self.transcripts)
        self.assertEqual(counts, {"可能缺": 1})
        self.assertNotIn("### #1", report)
        self.assertIn("### #2 · 第 2 天 · 可能缺", report)
        self.assertIn("01_main [1:20] · might · might work another way", report)

    def test_inherited_list_and_separate_deep_paragraphs(self):
        self.video("01_main", (12, "maybe yes"), (30, "It feels like paper"),
                   (44, "sometimes entries"))
        page = lesson(f'<p>可能有变化{source("01_main", 12)}</p><ol><li>再做一步</li></ol>'
                      '<details class="deep"><summary>往往写在标题里</summary>'
                      f'<p>深读正文{source("01_main", 30)}</p><p>无出处的深读</p>'
                      f'<ul><li>深读列表{source("01_main", 44)}</li></ul></details>')
        report, counts, _, _ = checklist(page, self.transcripts)
        self.assertEqual([row.start for row in extract_claims(page)], ["可能有变化", "再做一步"])
        self.assertIn("### #2 · 第 2 天 · 待查 · 再做一步", report)
        deep = report.split("## 想深入", 1)[1]
        self.assertIn("### 深读 #1 · 第 2 天 · 待查 · 深读正文", deep)
        self.assertIn("### 深读 #2 · 第 2 天 · 待查 · 深读列表", deep)
        self.assertEqual(counts, {"待查": 3})
        self.assertNotIn("无出处的深读", report)

    def test_weak_words_do_not_flag(self):
        self.video("01_main", (10, "you can collect many samples and some of them"),
                   (14, "one of the most common tools"), (40, "it might work"))
        report, counts, _, _ = checklist(lesson(f'<p>甲{source("01_main", 10)}</p>'
                                             f'<p>乙{source("01_main", 40)}</p>'), self.transcripts)
        self.assertEqual(counts["待查"], 1)
        self.assertNotIn("#1 ", report)
        self.assertIn("#2 ", report)
        report, counts, _, _ = checklist(lesson(f'<p>乙可能{source("01_main", 40)}</p>'), self.transcripts)
        self.assertEqual(sum(counts.values()), 0)

    def test_lists_flag_on_single_missing_hedge(self):
        self.video("01_main", (10, "it may help and it tends to work"))
        para = lesson(f'<p>可能有用{source("01_main", 10)}</p>')
        items = lesson(f'<ul><li>可能有用{source("01_main", 10)}</li></ul>')
        self.assertEqual(sum(checklist(para, self.transcripts)[1].values()), 0)
        self.assertEqual(checklist(items, self.transcripts)[1], {"可能缺": 1})
        self.assertEqual(sum(checklist(lesson(f'<p>这一点是对的{source("01_main", 10)}</p>'),
                                       self.transcripts)[1].values()), 1)

    def test_window_stops_at_previous_citation(self):
        self.video("01_main", (35, "it might rain"), (38, "the sun came out"), (41, "wind blew"))
        page = lesson(f'<p>可能下雨{source("01_main", 35)}</p><p>出了太阳{source("01_main", 40)}</p>')
        report, counts, _, _ = checklist(page, self.transcripts)
        self.assertEqual(sum(counts.values()), 0)
        page = lesson(f'<p>出了太阳{source("01_main", 40)}</p>')
        self.assertEqual(checklist(page, self.transcripts)[1], {"待查": 1})

    def test_kind_of_after_determiner_or_before_like_is_not_a_hedge(self):
        self.video("01_main", (10, "this kind of model is kind of like a map"),
                   (40, "any kind of tool works"), (70, "it is kind of slow"))
        page = lesson(f'<p>甲{source("01_main", 10)}</p><p>乙{source("01_main", 40)}</p>'
                      f'<p>丙{source("01_main", 70)}</p>')
        report, counts, _, _ = checklist(page, self.transcripts)
        self.assertEqual(counts, {"待查": 1})
        self.assertIn("### #3 ", report)

    def test_flags_intensified_wording(self):
        self.video("01_main", (10, "the two are very different"), (40, "it always fails"),
                   (70, "traders sometimes look elsewhere"), (100, "it's not always feasible"))
        page = lesson(f'<p>两者完全不同{source("01_main", 10)}</p><p>它总是失败{source("01_main", 40)}</p>'
                      f'<p>交易员经常另找输入{source("01_main", 70)}</p>'
                      f'<p>直接求解并不可行{source("01_main", 100)}</p>')
        report, counts, _, by_section = checklist(page, self.transcripts)
        self.assertEqual(counts, {"可能加重": 2, "待查": 1})
        self.assertEqual(by_section["今天学", "可能加重"], 2)
        self.assertIn("### #1 · 第 2 天 · 可能加重", report)
        self.assertIn("正文用词：完全", report)
        self.assertNotIn("### #2 ", report)
        self.assertIn("### #3 · 第 2 天 · 可能加重", report)
        self.assertIn("### #4 · 第 2 天 · 待查", report)
        page = lesson(f'<p>交易员有时另找输入{source("01_main", 70)}</p>'
                      f'<p>直接求解不一定可行{source("01_main", 100)}</p>')
        self.assertEqual(sum(checklist(page, self.transcripts)[1].values()), 0)

    def test_new_chinese_hedges_count(self):
        self.video("01_main", (10, "it costs about a bit more, maybe"))
        page = lesson(f'<p>大约贵一些{source("01_main", 10)}</p>')
        self.assertEqual(sum(checklist(page, self.transcripts)[1].values()), 0)

    def test_cli_writes_report_and_warns_without_failing(self):
        self.video("01_main", (0, "might work"))
        self.page.write_text(lesson(f'<p>全部适用{source("01_main", 0)}{source("02_missing", 1)}</p>'),
                             encoding="utf-8")
        out = self.root / "audit" / "hedges.md"
        result = run_script("check_hedges.py", self.page, "--transcripts", self.transcripts, "-o", out)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "今天学：待查 1 处，可能缺 0 处，可能加重 0 处；"
                         "想深入：待查 0 处，可能缺 0 处，可能加重 0 处")
        self.assertIn("无法读取 02_missing 的字幕", result.stderr)
        report = out.read_text(encoding="utf-8")
        self.assertIn("01_main [0:00] · might · might work", report)
        self.assertIn("## 读取提示", report)
        result = run_script("check_hedges.py", self.page, "--transcripts", self.transcripts)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stdout.startswith(report))
        result = run_script("check_hedges.py", self.page)
        self.assertEqual(result.returncode, 0)
        self.assertIn("警告", result.stderr)
