from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.soc_common import (
    Transcript, fmt_time, lesson_units, norm_text, parse_html, parse_time,
    read_transcript, write_transcript,
)

FIXTURES = Path(__file__).parent / "fixtures"


class CommonTests(unittest.TestCase):
    def test_parse_time(self):
        for value, expected in (
            ("0:44", 44), ("1:02:03", 3723),
            ("00:00:03,500", 3), ("00:00:03.500", 3),
        ):
            self.assertEqual(parse_time(value), expected)
        for invalid in ("abc", "1:60", "1:60:00", "-1:02"):
            with self.assertRaises(ValueError):
                parse_time(invalid)

    def test_fmt_time(self):
        for seconds, expected in ((44, "0:44"), (725, "12:05"), (3723, "1:02:03")):
            self.assertEqual(fmt_time(seconds), expected)

    def test_transcript_roundtrip(self):
        transcript = Transcript({"video": "例：Intro", "url": "https://example.org"},
                                [(3, "文本"), (3723, "Next line")])
        with TemporaryDirectory() as directory:
            path = Path(directory) / "subtitle.txt"
            write_transcript(transcript, path)
            self.assertEqual(read_transcript(path), transcript)
            self.assertIn("[1:02:03] Next line", path.read_text(encoding="utf-8"))

    def test_norm_text(self):
        self.assertEqual(norm_text("“AI,” he said."), norm_text("ai he said"))
        self.assertEqual(norm_text("ＡＩ　学习"), "ai学习")

    def test_lesson_units_v05(self):
        page = parse_html((FIXTURES / "page_v05.html").read_text(encoding="utf-8"))
        units = lesson_units(page)
        self.assertEqual(Counter(unit.day for unit in units),
                         dict(zip("12345", (16, 11, 17, 11, 12))))
        first = units[0]
        self.assertEqual(first.kind, "p")
        self.assertTrue(first.start.startswith("吴恩达开课先摆出一组数字"))
        self.assertEqual(first.srcs[0]["data-t"], "0:44")

    def test_optional_tags_and_void_elements(self):
        page = parse_html('<p>A &amp; B<br><img src=x><p>C<ul><li>first<li>second</ul>')
        self.assertEqual([p.text() for p in page.find_all("p")], ["A & B", "C"])
        self.assertEqual([li.text() for li in page.find_all("li")], ["first", "second"])
