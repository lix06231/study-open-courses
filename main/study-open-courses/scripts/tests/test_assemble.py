from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.soc_common import parse_html
from scripts.tests.test_normalize import run_script

TEMPLATE = Path(__file__).resolve().parents[2] / "assets" / "template.html"


class AssembleTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.body = self.root / "body.html"
        self.page = self.root / "page.html"

    def assemble(self, days, content="", *flags, code=0):
        fragment = "".join(f'<section class="pane day" data-pane="{day}" hidden>'
                           f'<h2>第 {day} 天</h2>{content}</section>' for day in days)
        self.body.write_text(fragment, encoding="utf-8")
        result = run_script("assemble.py", "--body", self.body, "--template", TEMPLATE,
                            "--title", "课程 A & B <章节>", "-o", self.page, *flags)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return self.page.read_text(encoding="utf-8") if code == 0 else result.stderr

    def numeric_tabs(self, html):
        return [button.attrs["data-go"] for button in parse_html(html).find_all("button", "tab")
                if button.attrs["data-go"].isdigit()]

    def test_two_days(self):
        self.assertEqual(self.numeric_tabs(self.assemble([1, 2])), ["1", "2"])

    def test_five_days(self):
        self.assertEqual(self.numeric_tabs(self.assemble(range(1, 6))), list("12345"))

    def test_non_contiguous_days(self):
        self.assertEqual(self.numeric_tabs(self.assemble([2, 12])), ["2", "12"])

    def test_fig_inline(self):
        (self.root / "diagram.svg").write_text("<svg/>", encoding="utf-8")
        output = self.assemble([1], '<img src="{{FIG:diagram.svg}}" alt="图">', "--figs", self.root)
        self.assertIn("data:image/svg+xml;base64,PHN2Zy8+", output)

    def test_missing_fig_exit1(self):
        error = self.assemble([1], '<img src="{{FIG:missing.svg}}">', "--figs", self.root, code=1)
        self.assertIn("missing.svg", error)
        self.assertFalse(self.page.exists())

    def test_no_placeholders_left(self):
        internal = self.root / "internal.html"
        internal.write_text("<p>内部改版说明</p>", encoding="utf-8")
        output = self.assemble([1], "", "--internal", internal)
        self.assertNotIn("{{", output)
        self.assertEqual(output.count("</body>"), 1)
        self.assertIn("<p>内部改版说明</p>", output)
        self.assertIn("<title>课程 A &amp; B &lt;章节&gt;</title>", output)

    def test_unknown_placeholder_fails(self):
        self.assertIn("占位符", self.assemble([1], "{{UNKNOWN}}", code=1))
