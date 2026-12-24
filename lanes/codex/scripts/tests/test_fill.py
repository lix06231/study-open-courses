import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.soc_common import parse_html
from scripts.tests.test_normalize import run_script

BEGIN = '<section class="pane day" data-pane="1"><div class="step lesson">\r\n'
END = '\r\n</div></section>\r\n'
EXAMPLE = "这是需要补充出处的一段话"


class FillTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.page = self.root / "body.html"
        self.mapping = self.root / "sources.json"
        self.set_map([[EXAMPLE[:8], "01_intro", "0:44"]])

    def set_map(self, rows):
        self.mapping.write_text(json.dumps({
            "videos": {"01_intro": {"url": "https://example.org/?x=1&y=2", "label": '引言 "Intro"'}},
            "map": rows,
        }), encoding="utf-8")

    def write(self, fragment):
        self.page.write_bytes((BEGIN + fragment + END).encode())

    def run_fill(self, *flags, code=0):
        result = run_script("fill_sources.py", self.page, "--map", self.mapping, *flags)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result

    def contents(self):
        return self.page.read_bytes().decode()

    def test_insert(self):
        self.write(f"  <p><b>这是</b>{EXAMPLE[2:]}</p>")
        self.run_fill()
        output = self.contents()
        source = parse_html(output).find_all("a", "src")[0]
        self.assertEqual(source.attrs["data-v"], "01_intro")
        self.assertEqual(source.attrs["data-t"], "0:44")
        self.assertEqual(source.attrs["data-label"], '引言 "Intro"')
        self.assertEqual(source.attrs["href"], "https://example.org/?x=1&y=2")
        self.assertTrue(output.startswith(BEGIN + f"  <p><b>这是</b>{EXAMPLE[2:]}"))
        self.assertTrue(output.endswith(END))

    def test_update(self):
        anchor = "<a\n    class='src' aria-label='data-t=old' data-t='0:44'>原出处</a>"
        self.write(f"<p>{EXAMPLE}{anchor}</p>")
        self.set_map([[EXAMPLE, "01_intro", "0:45"]])
        self.run_fill()
        output = self.contents()
        sources = parse_html(output).find_all("a", "src")
        self.assertEqual(len(sources), 1)
        self.assertEqual(sources[0].attrs["data-t"], "0:45")
        self.assertIn("<a\n    class='src' aria-label='data-t=old' data-t='0:45'", output)
        self.assertIn(">原出处</a>", output)

    def test_idempotent(self):
        self.write(f"<p>{EXAMPLE}</p>")
        self.run_fill()
        initial = self.contents()
        self.run_fill()
        self.assertEqual(self.contents(), initial)

    def test_missing_start_exit1(self):
        self.write(f"<p>{EXAMPLE}</p>")
        before = self.contents()
        self.set_map([[EXAMPLE, "01_intro", "0:44"], ["不存在", "01_intro", "0:45"]])
        self.run_fill(code=1)
        self.assertEqual(self.contents(), before)

    def test_duplicate_start_exit1(self):
        self.write(f"<p>{EXAMPLE}甲</p><ul><li>{EXAMPLE}乙</li></ul>")
        before = self.contents()
        self.run_fill(code=1)
        self.assertEqual(self.contents(), before)

    def test_dry_run(self):
        self.write(f"<p>{EXAMPLE}</p><p>另一段没有出处</p>")
        before = self.contents()
        result = self.run_fill("--dry-run")
        self.assertEqual(self.contents(), before)
        self.assertIn("警告 [S3]", result.stdout)
        self.assertIn("另一段没有出处", result.stdout)
