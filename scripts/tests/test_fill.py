import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.soc_common import Transcript, parse_html, write_transcript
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
        result = self.run_fill()
        self.assertEqual(result.stdout.strip(), "已填 1 处出处")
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
        result = self.run_fill()
        self.assertEqual(self.contents(), initial)
        self.assertEqual(result.stdout.strip(), "已填 1 处出处")

    def test_missing_start_exit1(self):
        self.write(f"<p>{EXAMPLE}</p>")
        before = self.contents()
        self.set_map([[EXAMPLE, "01_intro", "0:44"], ["不存在", "01_intro", "0:45"]])
        result = self.run_fill(code=1)
        self.assertNotIn("已填", result.stdout)
        self.assertEqual(self.contents(), before)

    def test_duplicate_start_exit1(self):
        self.write(f"<p>{EXAMPLE}甲</p><ul><li>{EXAMPLE}乙</li></ul>")
        before = self.contents()
        result = self.run_fill(code=1)
        self.assertIn(EXAMPLE + "甲", result.stdout)
        self.assertIn(EXAMPLE + "乙", result.stdout)
        self.assertEqual(self.contents(), before)

    def test_dry_run(self):
        self.write(f"<p>{EXAMPLE}</p><p>另一段没有出处</p>")
        before = self.contents()
        result = self.run_fill("--dry-run")
        self.assertEqual(self.contents(), before)
        self.assertIn("将填 1 处", result.stdout.splitlines())
        self.assertIn("警告 [S3]", result.stdout)
        self.assertIn("另一段没有出处", result.stdout)

    def test_map_counts_only_selected_sources(self):
        self.write(f'<p>{EXAMPLE}</p><p>第二段</p><p>已有出处<a class="src">出处</a></p>')
        self.set_map([[EXAMPLE, "01_intro", "0:44"], ["第二段", "01_intro", "0:45"]])
        result = self.run_fill()
        self.assertEqual(result.stdout.strip(), "已填 2 处出处")
        self.set_map([])
        result = self.run_fill()
        self.assertEqual(result.stdout.strip(), "已填 0 处出处")

    def test_missing_source_prints_full_text(self):
        long_text = "这段文字很长，需要完整的提示方便作者在文档中找到。可定位的段落末尾。"
        self.write(f"<p>{EXAMPLE}</p><p>{long_text}</p>")
        result = self.run_fill("--dry-run")
        self.assertIn(long_text, result.stdout)


class MarkerTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.page = self.root / "body.html"
        self.output = self.root / "body_sourced.html"
        self.transcripts = self.root / "transcripts"
        self.transcripts.mkdir()
        self.add_video("03_neuron", url="https://example.org/watch?v=abc&x=1")
        self.add_video("04_case", platform="bilibili", url="https://www.bilibili.com/video/example?p=2&t=0")

    def add_video(self, name, *, platform="youtube", url="https://example.org/video"):
        write_transcript(Transcript({"video": '课 "A"', "url": url, "duration": "2:00",
                                     "platform": platform}, [(0, "示例")]),
                         self.transcripts / f"{name}.txt")

    def run_markers(self, fragment, *, dry_run=False, expected=0):
        body = (BEGIN + fragment + END).encode()
        self.page.write_bytes(body)
        flags = ["--dry-run"] if dry_run else []
        result = run_script("fill_sources.py", self.page, "--markers", "--transcripts",
                            self.transcripts, "-o", self.output, *flags)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        self.assertEqual(self.page.read_bytes(), body)
        return result

    def test_repeated_openings_and_multiple_sources(self):
        result = self.run_markers('<p>同一段首 &amp; 内容 [[03@1:24]][[04@0:03]]</p>'
                                  '<ul><li>同一段首 [[03@0:08]]</li></ul>'
                                  '<p>末尾 [[03@2:00]]</p>')
        self.assertEqual(result.stdout.strip(), "已填 4 处出处")
        text = self.output.read_bytes().decode()
        sources = [node.attrs for node in parse_html(text).find_all("a", "src")]
        self.assertEqual([(link["data-v"], link["data-t"]) for link in sources],
                         [("03_neuron", "1:24"), ("04_case", "0:03"), ("03_neuron", "0:08"), ("03_neuron", "2:00")])
        self.assertEqual(sources[0]["href"], "https://example.org/watch?v=abc&x=1&t=84")
        self.assertEqual(sources[0]["data-label"], '课 "A"')
        self.assertEqual(sources[1]["href"], "https://www.bilibili.com/video/example?p=2&t=3")
        self.assertIn("&amp; 内容", text)
        self.assertTrue(text.endswith(END))
        self.assertNotIn("[[", text)

    def test_attributes_and_comments_are_preserved(self):
        fragment = '<!-- [[03@1:24]] --><p title="[[03@1:24]]">甲[[03@1:24]]</p>'
        self.run_markers(fragment)
        text = self.output.read_text()
        self.assertEqual(text.count("[[03@1:24]]"), 2)
        self.assertEqual(len(parse_html(text).find_all("a", "src")), 1)

    def test_marker_inside_inline_element(self):
        self.run_markers("<p>甲<b>重点[[03@1:24]]</b></p>")
        text = self.output.read_text()
        self.assertNotIn("[[", text)
        self.assertEqual(len(parse_html(text).find_all("a", "src")), 1)

    def test_marker_outside_lesson_units_exit1(self):
        self.output.write_text("之前的成品")
        for fragment in ('<p>甲[[03@0:03]]</p><div class="extra"><p>补充 [[03@1:24]]</p></div>',
                         '<p>甲[[03@0:03]]</p></div><div class="step"><p>练习 [[03@1:24]]</p>'):
            with self.subTest(fragment=fragment):
                result = self.run_markers(fragment, expected=1)
                self.assertIn("今天学", result.stdout)
                self.assertEqual(self.output.read_text(), "之前的成品")

    def test_markers_in_deep_paragraph_and_list(self):
        fragment = ('<p>课程 [[03@0:03]]</p><details class="deep"><summary>想深入</summary>'
                    '<p>深读 <b>例子[[03@0:05]]</b></p>'
                    '<ul><li>深读列表 [[04@0:08]]</li></ul><p>不用标记</p></details>')
        result = self.run_markers(fragment)
        self.assertEqual(result.stdout.splitlines(), ["已填 3 处出处"])
        page = parse_html(self.output.read_text())
        deep = page.find_all("details", "deep")[0]
        self.assertEqual([(link.attrs["data-v"], link.attrs["data-t"])
                          for link in deep.find_all("a", "src")],
                         [("03_neuron", "0:05"), ("04_case", "0:08")])

    def test_extra_nested_in_lesson_list_still_rejects_markers(self):
        for extra in ('<div class="extra"><p>补充 [[03@0:05]]</p></div>',
                      '<div class="extra">补充 [[03@0:05]]</div>'):
            with self.subTest(extra=extra):
                result = self.run_markers(f'<ul><li>课程 [[03@0:03]]{extra}</li></ul>', expected=1)
                self.assertIn("补充", result.stdout)
                self.assertFalse(self.output.exists())

    def test_marker_errors_leave_existing_output_untouched(self):
        self.add_video("04_duplicate")
        self.output.write_text("之前的成品")
        for marker in ("[[03@2:01]]", "[[03@0:60]]", "[[09@0:10]]",
                       "[[04@0:10]]", "[[03@0:10", "[[03:0:10]]"):
            with self.subTest(marker=marker):
                result = self.run_markers(f"<p>这段有极易定位的完整文字供作者核读。[[03@0:03]]{marker}</p>",
                                          expected=1)
                self.assertIn("这段有极易定位的完整文字供作者核读", result.stdout)
                self.assertIn(marker, result.stdout)
                self.assertNotIn("已填", result.stdout)
                self.assertEqual(self.output.read_text(), "之前的成品")

    def test_marker_dry_run_and_repeat(self):
        fragment = "<p>甲[[03@0:03]]</p>"
        result = self.run_markers(fragment, dry_run=True)
        self.assertEqual(result.stdout.strip(), "将填 1 处")
        self.assertFalse(self.output.exists())
        self.run_markers(fragment)
        first = self.output.read_bytes()
        self.run_markers(fragment.replace("甲", "乙"))
        self.assertEqual(self.output.read_bytes(), first.replace("甲".encode(), "乙".encode()))

    def test_zero_markers(self):
        result = self.run_markers("<p>甲</p>")
        self.assertIn("已填 0 处出处", result.stdout.splitlines())
