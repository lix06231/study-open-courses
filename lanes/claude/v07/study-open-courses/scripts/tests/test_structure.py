from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

from scripts.check_structure import check
from scripts.soc_common import Transcript, write_transcript
from scripts.tests.test_normalize import run_script

FIXTURE = Path(__file__).parent / "fixtures" / "page_v05.html"
PAGE = FIXTURE.read_text(encoding="utf-8")


class StructureTests(unittest.TestCase):
    def assert_rule(self, page, rule, directory=None):
        self.assertIn(rule, [code for _, code, _ in check(page, directory)])

    def test_v05_passes(self):
        self.assertEqual([item for item in check(PAGE) if item[0] == "错误"], [])

    def test_cli_summary_and_warnings(self):
        result = run_script("check_structure.py", FIXTURE)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        warnings = sum(level == "警告" for level, _, _ in check(PAGE))
        self.assertIn(f"通过：0 错误，{warnings} 警告", result.stdout)
        with TemporaryDirectory() as directory:
            page = Path(directory) / "page.html"
            page.write_text(PAGE.replace('class="recap"', 'class="other"'))
            warnings = sum(level == "警告" for level, _, _ in check(page.read_text()))
            result = run_script("check_structure.py", page)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("警告 [W1]", result.stdout)
            self.assertIn(f"通过：0 错误，{warnings} 警告", result.stdout)
            page.write_text("<main></main>")
            result = run_script("check_structure.py", page)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertNotIn("通过", result.stdout)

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

    def test_lesson_chars_count_only_course_units_per_day(self):
        def panel(day, lesson):
            return (f'<section class="pane day" data-pane="{day}">'
                    '<div class="step"><p>热身内容</p></div>'
                    f'<div class="step lesson">{lesson}</div></section>')

        page = panel(1, '<h3>小标题</h3><p>甲<strong>乙</strong>&#19993; AI 123。'
                        '<a class="src">视频出处</a></p>'
                        '<ul><li>丁<ul><li>戊𠀀</li></ul>'
                        '<div class="extra"><p>补充</p></div>'
                        '<details class="deep"><summary>想深入</summary><p>折叠正文</p></details>'
                        '</li></ul><div class="recap"><p>回顾</p></div>'
                        '<figure><figcaption>图注说明</figcaption></figure>') + panel(2, "<p>己</p>")
        warnings = [(level, message) for level, code, message in check(page) if code == "W4"]
        self.assertEqual(warnings, [
            ("警告", "第 1 天：今天学共 6 个汉字，参考范围为 1200–2500 字"),
            ("警告", "第 2 天：今天学共 1 个汉字，参考范围为 1200–2500 字"),
        ])

    def test_lesson_chars_default_boundaries(self):
        for size, warns in ((0, True), (1199, True), (1200, False), (2500, False), (2501, True)):
            with self.subTest(size=size):
                page = ('<section class="pane day" data-pane="1"><div class="step lesson">'
                        f"<p>{'字' * size}</p></div></section>")
                self.assertEqual(any(code == "W4" for _, code, _ in check(page)), warns)

    def test_lesson_chars_cli_thresholds(self):
        default = run_script("check_structure.py", FIXTURE)
        self.assertEqual(default.returncode, 0, default.stdout + default.stderr)
        self.assertIn("警告 [W4]", default.stdout)
        result = run_script("check_structure.py", FIXTURE, "--min-chars", "0", "--max-chars", "10000")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("[W4]", result.stdout)
        invalid = run_script("check_structure.py", FIXTURE, "--min-chars", "2", "--max-chars", "1")
        self.assertEqual(invalid.returncode, 2)
        self.assertIn("字数范围无效", invalid.stderr)

    def test_cli_stats_matches_daily_minutes_and_chars(self):
        default = run_script("check_structure.py", FIXTURE)
        self.assertNotIn("分钟，今天学", default.stdout)
        result = run_script("check_structure.py", FIXTURE, "--stats")
        self.assertEqual(result.returncode, 0, result.stderr)
        stats = [line for line in result.stdout.splitlines() if "分钟，今天学" in line]
        self.assertEqual(stats, [
            f"第 {day} 天：20 分钟，今天学 {count} 个汉字"
            for day, count in enumerate((1235, 207, 1228, 259, 229), 1)
        ])
        self.assertIn("通过：0 错误，3 警告", result.stdout)

    def test_deep_content_only_checks_present_sources_and_leftovers(self):
        page = ('<section class="pane day" data-pane="1"><div class="step lesson"><ul><li>'
                '课程列表没有出处<details class="deep"><summary>想深入</summary>'
                '<p>深读锚点<a class="src" data-t="0:03">出处</a></p>'
                '<p>深读残留 [[03@1:24]]</p><p>深读可无出处</p>'
                '</details></li></ul></div></section>')
        issues = check(page)
        self.assertEqual(sum(code == "S3" for _, code, _ in issues), 1)
        self.assertIn("S8", [code for _, code, _ in issues])
        self.assertNotIn("S4", [code for _, code, _ in issues])

    def test_missing_figure_warning(self):
        codes = lambda page: [code for _, code, _ in check(page)]
        for phrase in ("这幅图说明了", "发散模式的图里", "上图是学习前", "如图所示"):
            self.assertIn("W3", codes(f"<main><p>{phrase}</p></main>"))
        self.assertNotIn("W3", codes("<main><p>他试图中途停下</p><p>一张张看图标注</p></main>"))
        self.assertNotIn("W3", codes('<main><p>这幅图</p><img src="a.svg" alt="图"></main>'))
        self.assertNotIn("W3", codes("<main><p>这幅图</p><svg></svg></main>"))
        self.assertNotIn("W3", codes("<main><script>// 这幅图</script></main>"))
        self.assertNotIn("W3", codes(PAGE))

    def test_leftover_marker(self):
        self.assert_rule("<main><p>练习 [[03@1:24]]</p></main>", "S8")
        self.assertNotIn("S8", [code for _, code, _ in check('<main><p title="[[03@1:24]]">甲</p></main>')])
        self.assertNotIn("S8", [code for _, code, _ in check(PAGE)])

    def test_duplicate_warning(self):
        match = re.search(r'<p>纸样入柜先看编号卡.*?</p>', PAGE)
        self.assert_rule(PAGE[:match.end()] + match[0] + PAGE[match.end():], "W2")


def _codes(page):
    return [code for _, code, _ in check(page)]


def _svg_img(font_size, width=600):
    import base64
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 100">'
           f'<text font-size="{font_size}">甲</text></svg>')
    return f'<img alt="测试图" src="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}">'


class HighlightAndFigureTests(unittest.TestCase):
    FIRST_P = re.search(r"<p>纸样入柜先看编号卡(.*?)</p>", PAGE)

    def with_first_p(self, inner):
        match = self.FIRST_P
        return PAGE[:match.start()] + f"<p>{inner}</p>" + PAGE[match.end():]

    def test_fixture_has_no_new_warnings(self):
        for code in ("W5", "W6", "W7"):
            self.assertNotIn(code, _codes(PAGE))

    def test_key_points_do_not_count_as_recap(self):
        page = PAGE.replace('class="recap"', 'class="recap key-points"')
        self.assertIn("W1", _codes(page))

    def test_key_points_limit(self):
        box = '<div class="recap key-points"><b>这一节记住</b><ol>{}</ol></div>'
        three = self.with_first_p("甲").replace("<p>甲</p>", box.format("<li>一</li>" * 3) + "<p>甲</p>")
        four = self.with_first_p("甲").replace("<p>甲</p>", box.format("<li>一</li>" * 4) + "<p>甲</p>")
        self.assertNotIn("W7", _codes(three))
        self.assertIn("W7", _codes(four))

    def test_one_mark_per_paragraph(self):
        body = self.FIRST_P[1]
        self.assertNotIn("W6", _codes(self.with_first_p("纸样入柜<mark>先看编号卡</mark>" + body)))
        self.assertIn("W6", _codes(self.with_first_p("<mark>纸样</mark>入柜<mark>先看编号卡</mark>" + body)))

    def test_mark_must_not_wrap_source(self):
        body = self.FIRST_P[1]
        split = body.index("<a ")
        self.assertIn("W6", _codes(self.with_first_p("纸样入柜先看编号卡" + body[:split] + "<mark>" + body[split:] + "</mark>")))

    def test_mark_limit_per_day(self):
        paragraphs = list(re.finditer(r"(<p>)([^<]{4})", PAGE))
        page = PAGE
        for m in reversed(paragraphs[1:11]):
            page = page[:m.start(2)] + "<mark>" + m[2] + "</mark>" + page[m.end(2):]
        self.assertIn("W6", _codes(page))

    def test_mark_in_extra_box(self):
        page = PAGE.replace('不是课程原话</span>', '不是课程原话</span><mark>甲</mark>', 1)
        self.assertIn("W6", _codes(page))

    def test_figure_font_size(self):
        self.assertIn("W5", _codes(f"<main>{_svg_img(14)}</main>"))
        self.assertIn("W5", _codes(f"<main>{_svg_img(15, 680)}</main>"))
        self.assertNotIn("W5", _codes(f"<main>{_svg_img(16)}</main>"))
        self.assertNotIn("W5", _codes(f"<main>{_svg_img(19, 680)}</main>"))
        self.assertIn("W5", _codes('<main><svg viewBox="0 0 600 50"><text style="font-size:12px">甲</text></svg></main>'))
        self.assertNotIn("W5", _codes('<main><svg viewBox="0 0 600 50"><text font-size="20">甲</text></svg></main>'))
        self.assertNotIn("W5", _codes('<main><img src="a.svg" alt="外链"></main>'))
