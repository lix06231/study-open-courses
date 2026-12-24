from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

from scripts.check_structure import check
from scripts.soc_common import Transcript, write_transcript

FIXTURE = Path(__file__).parent / "fixtures" / "page_v05.html"
PAGE = FIXTURE.read_text(encoding="utf-8")


class StructureTests(unittest.TestCase):
    def assert_rule(self, page, rule, directory=None):
        self.assertIn(rule, [code for _, code, _ in check(page, directory)])

    def test_v05_passes(self):
        self.assertEqual([item for item in check(PAGE) if item[0] == "错误"], [])

    def test_step_name(self):
        self.assert_rule(PAGE.replace("</span>马上试", "</span>练一练", 1), "S1")

    def test_empty_page(self):
        self.assert_rule("<main></main>", "S1")

    def test_minutes(self):
        self.assert_rule(PAGE.replace("9 分钟", "15 分钟", 1), "S2")
        self.assert_rule(PAGE.replace("9 分钟", "约一会儿", 1), "S2")

    def test_source_missing(self):
        self.assert_rule(re.sub(r'<a class="src"[^>]*>.*?</a>', "", PAGE, count=1), "S3")

    def test_source_time(self):
        self.assert_rule(PAGE.replace('data-t="0:44"', 'data-t=""', 1), "S4")

    def test_extra_label(self):
        self.assert_rule(PAGE.replace("不是课程原话", "理解"), "S5")

    def test_source_transcript(self):
        with TemporaryDirectory() as directory:
            write_transcript(Transcript({"duration": "1:00"}, [(0, "text")]),
                             Path(directory) / "01_intro.txt")
            for data in ('data-v="01_intro" data-t="2:00"', 'data-t="0:20"',
                         'data-v="../01_intro" data-t="0:20"'):
                self.assert_rule(f'<a class="src" {data}>出处</a>', "S6", directory)

    def test_illustrative_data(self):
        self.assert_rule('<table data-illustrative><tr><td>123</td></tr></table>', "S7")
        labeled = '<table data-illustrative><caption>示意数据</caption></table>'
        self.assertNotIn("S7", [code for _, code, _ in check(labeled)])

    def test_recap_warning(self):
        self.assert_rule(PAGE.replace('class="recap"', 'class="other"'), "W1")

    def test_duplicate_warning(self):
        match = re.search(r'<p>吴恩达开课先摆出一组数字.*?</p>', PAGE)
        self.assert_rule(PAGE[:match.end()] + match[0] + PAGE[match.end():], "W2")
