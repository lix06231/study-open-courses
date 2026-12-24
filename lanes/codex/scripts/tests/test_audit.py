from dataclasses import replace
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.audit_report import Row, read_report, write_report
from scripts.check_audit import check_audit
from scripts.extract_claims import extract_claims
from scripts.normalize_transcript import normalize
from scripts.soc_common import write_transcript
from scripts.tests.test_normalize import run_script

FIXTURES = Path(__file__).parent / "fixtures"
VIDEO = "01_week-1-introduction"
SOURCE = '<a class="src" data-v="01_week-1-introduction" data-t="0:03">视频</a>'
PAGE = (f'<section class="pane day" data-pane="1"><div class="step lesson">'
        f"<p>甲{SOURCE}</p><p>乙{SOURCE}</p><p>丙{SOURCE}</p></div></section>")
HEADER = {"成品": "page.html", "核对者": "tester", "日期": "2026-11-25"}


class AuditTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        write_transcript(normalize(FIXTURES / f"{VIDEO}.txt", {}), self.root / f"{VIDEO}.txt")
        self.rows = [
            Row(1, "1", "甲", "对", VIDEO, "0:03", "Welcome to AI for everyone.", ""),
            Row(2, "1", "乙", "错", VIDEO, "0:10", "AI is changing the way we work and live", "请修订"),
            Row(3, "1", "丙", "讲稿里没有", "", "", "", ""),
        ]

    def assert_rule(self, rule, rows):
        self.assertIn(rule, [code for code, _ in check_audit(rows, PAGE, self.root)])

    def test_extract_v05(self):
        page_path = FIXTURES / "page_v05.html"
        report = self.root / "audit.md"
        result = run_script("extract_claims.py", page_path, "-o", report, "--auditor", "tester")
        self.assertEqual(result.returncode, 0, result.stderr)
        header, rows = read_report(report)
        self.assertEqual(header["核对者"], "tester")
        self.assertEqual(len(rows), 67)
        self.assertEqual((rows[0].video, rows[0].time), ("Introduction", "0:44"))
        self.assertEqual((rows[1].verdict, rows[1].quote), ("", ""))

    def test_inherited_source(self):
        page = PAGE.replace(f"<p>乙{SOURCE}</p>", "<ul><li>乙</li></ul>")
        self.assertEqual(extract_claims(page)[1].video, VIDEO)

    def test_roundtrip(self):
        report = self.root / "report.md"
        rows = [replace(self.rows[0], advice=r"A | B \\ C \| D")]
        write_report(report, HEADER, rows)
        self.assertEqual(read_report(report), (HEADER, rows))

    def test_audit_ok(self):
        self.assertEqual(check_audit(self.rows, PAGE, self.root), [])
        report = self.root / "report.md"
        page = self.root / "page.html"
        write_report(report, HEADER, self.rows)
        page.write_text(PAGE, encoding="utf-8")
        result = run_script("check_audit.py", report, "--page", page, "--transcripts", self.root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_a1_missing_row(self):
        self.assert_rule("A1", self.rows[1:])

    def test_a2_verdict(self):
        self.assert_rule("A2", [replace(self.rows[0], verdict="待核对"), *self.rows[1:]])

    def test_a3_missing_quote(self):
        self.assert_rule("A3", [replace(self.rows[0], quote=" "), *self.rows[1:]])

    def test_a4_quote_not_found(self):
        self.assert_rule("A4", [replace(self.rows[0], quote="invented"), *self.rows[1:]])

    def test_a5_quote_wrong_time(self):
        self.assert_rule("A5", [replace(self.rows[0], time="2:00"), *self.rows[1:]])

    def test_quote_across_lines(self):
        quote = "Welcome to AI for everyone. AI is changing the way we work and live"
        rows = [replace(self.rows[0], quote=quote), *self.rows[1:]]
        self.assertEqual(check_audit(rows, PAGE, self.root), [])

    def test_quote_punct_case(self):
        quote = "“ＷＥＬＣＯＭＥ   TO AI FOR EVERYONE！”"
        rows = [replace(self.rows[0], quote=quote), *self.rows[1:]]
        self.assertEqual(check_audit(rows, PAGE, self.root), [])

    def test_duplicate_opening_requires_two_rows(self):
        page = PAGE.replace(f"<p>乙{SOURCE}</p>", f"<p>甲{SOURCE}</p>")
        self.assertIn("A1", [code for code, _ in check_audit(self.rows, page, self.root)])

    def test_score(self):
        report = self.root / "report.md"
        answers = self.root / "answers.json"
        write_report(report, HEADER, self.rows)
        answers.write_text(json.dumps([{"start": "乙", "type": "错"},
                                       {"start": "丁", "type": "例子错位"}]), encoding="utf-8")
        result = run_script("score_seeded.py", report, "--answers", answers)
        self.assertEqual(result.returncode, 0, result.stderr)
        score = json.loads(result.stdout)
        self.assertEqual((score["recall"], score["precision"], score["type_accuracy"]), (0.5, 0.5, 1))
        self.assertEqual([len(score[key]) for key in ("hits", "misses", "false_positives")], [1, 1, 1])
