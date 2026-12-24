from base64 import b64encode
from dataclasses import replace
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import quote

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
            Row(1, "1", "甲", "对", VIDEO, "0:03", "Welcome to the specimen desk.", ""),
            Row(2, "1", "乙", "错", VIDEO, "0:10", "Each paper sample travels with a card", "请修订"),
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
        self.assertEqual((rows[0].video, rows[0].time), ("Specimen Desk Orientation", "0:44"))
        self.assertEqual((rows[1].verdict, rows[1].quote), ("", ""))

    def test_extract_creates_output_dir(self):
        report = self.root / "audit" / "audit.md"
        result = run_script("extract_claims.py", FIXTURES / "page_v05.html", "-o", report)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(read_report(report)[1]), 67)
        self.assertIn("## 其他发现", report.read_text())
        self.assertFalse(report.with_stem("audit-full").exists())

    def test_extract_full_checklist(self):
        svg = '<svg xmlns="http://www.w3.org/2000/svg"><text>图中文字<tspan>与数值</tspan></text></svg>'
        base64 = b64encode(svg.encode()).decode()
        other_svg = quote(svg.replace("图中文字", "百分号编码"))
        extra_source = '<a class="src" data-v="02_other" data-t="1:23" href="https://example.org/">出处</a>'
        page_html = PAGE.replace(f"<p>乙{SOURCE}</p>",
                                 '<ul><li>乙的全文<button class="term" data-def="完整定义">术语</button>'
                                 f'{SOURCE}</li><li>另一个要点{extra_source}</li></ul><ol><li>继承不了</li></ol>')
        page_html = page_html.replace(f"<p>丙{SOURCE}</p>", f"<p>丙{SOURCE}</p><ol><li>紧邻继承</li></ol>")
        figures = ('<figure><svg><text>直接内联</text></svg><figcaption>图注也要看</figcaption></figure>'
                   f'<img alt="编码图" src="data:image/svg+xml;base64,{base64}">'
                   f'<img alt="转义图" src="data:image/svg+xml;utf8,{other_svg}">'
                   '<img alt="损坏的图" src="data:image/svg+xml;base64,not*base64">')
        page_html = page_html.replace("</div></section>", figures + "</div></section>")
        report = self.root / "audit.md"
        page = self.root / "page.html"
        page.write_text(page_html)
        result = run_script("extract_claims.py", page, "-o", report, "--full")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(read_report(report)[1], extract_claims(page_html))
        full = report.with_stem("audit-full").read_text()
        for text in ("## #2 · 第 1 天", "第 1 项 · 乙的全文术语", "第 2 项 · 另一个要点",
                     "出处 · 02_other · — · 1:23 · https://example.org/", "术语 · 术语 · 完整定义",
                     "继承出处", "缺少出处", "图注也要看", "直接内联", "alt · 编码图",
                     "图中文字与数值", "百分号编码与数值", "无法读取 SVG"):
            self.assertIn(text, full)
        self.assertNotIn("乙的全文术语视频", full)

    def test_extract_full_collects_panels_and_each_step(self):
        page_html = (
            '<section class="pane" data-pane="home"><h1>首页导读</h1></section>'
            '<section class="pane day" data-pane="1" hidden><h2>第一天导语</h2>'
            '<div class="step"><div class="step-h"><span class="n">1</span>热身'
            '<span class="t">2 分钟</span></div><p>热身题干</p>'
            '<details><summary>展开</summary><p>热身答案</p></details></div>'
            '<div class="step lesson"><div class="step-h">2 今天学</div>'
            f'<p>唯一的课程段落{SOURCE}</p><h3>小节标题</h3>'
            '<ul><li>课程列表项<div class="extra">嵌套补充</div></li></ul>'
            '<div class="recap">一句话回顾内容</div><div class="extra">补充说明内容</div>'
            f'<details class="deep"><summary>想深入</summary><p>深读正文{SOURCE}'
            '<button class="term" data-def="术语释义">深读术语</button></p></details></div>'
            '<div class="step"><div class="step-h">3 马上试</div>'
            '<div class="quiz" data-id="d1q1" data-answer="b"><p class="q">当日题干</p>'
            '<button class="opt" data-k="a">当日选项甲</button>'
            '<button class="opt" data-k="b">当日选项乙</button>'
            '<div class="explain" hidden>当日解析</div></div></div>'
            '<div class="step"><div class="step-h">4 用到你身上</div><p>练习说明</p>'
            '<textarea placeholder="练习示例"></textarea>'
            '<button class="copy" data-prompt="完整提问">复制提问</button></div>'
            '<p hidden>明天学预告</p></section>'
            '<section class="pane day" data-pane="2" hidden><h2>第二天导语</h2></section>'
            '<section class="pane" data-pane="test" hidden>'
            '<div class="quiz" data-id="t1" data-correct="a"><p>章末题干</p>'
            '<button class="opt" value="a">章末选项</button>'
            '<div class="explain" hidden>章末解析</div></div></section>'
            '<section class="pane day" data-pane="mist" hidden><p>错题本说明</p></section>'
            '<script>动态实现代码</script>'
        )
        report = self.root / "audit.md"
        page = self.root / "page.html"
        page.write_text(page_html, encoding="utf-8")
        result = run_script("extract_claims.py", page, "-o", report, "--full")
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = read_report(report)[1]
        self.assertEqual(rows, extract_claims(page_html))
        self.assertEqual(len(rows), 2)
        units, other = report.with_stem("audit-full").read_text().split("## 表外内容", 1)
        expected = [
            "### 首页", "首页导读", "### 第 1 天", "第一天导语",
            "#### 1 热身 2 分钟", "热身题干", "热身答案", "#### 2 今天学",
            "小节标题", "嵌套补充", "一句话回顾内容", "补充说明内容", "想深入", "深读正文",
            f"出处 · {VIDEO} · — · 0:03 · —", "术语 · 深读术语 · 术语释义",
            "#### 3 马上试", "当日题干", "选项 a · 当日选项甲", "选项 b · 当日选项乙",
            "正确答案 · b", "当日解析", "#### 4 用到你身上", "练习说明",
            "练习提示 · 练习示例", "复制提问 · 完整提问", "明天学预告",
            "### 第 2 天", "第二天导语", "### 章末小测", "章末题干", "选项 a · 章末选项",
            "正确答案 · a", "章末解析", "### 错题本", "错题本说明",
        ]
        positions = [other.index(value) for value in expected]
        self.assertEqual(positions, sorted(positions))
        self.assertNotIn("唯一的课程段落", other)
        self.assertNotIn("课程列表项", other)
        self.assertNotIn("动态实现代码", other)
        self.assertNotIn("嵌套补充", units)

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
        with report.open("a", encoding="utf-8") as stream:
            stream.write("\n未发现问题（已扫：题解和图注）。\n")
        page.write_text(PAGE, encoding="utf-8")
        result = run_script("check_audit.py", report, "--page", page, "--transcripts", self.root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout.strip(), "通过：0 错误，0 警告")
        write_report(report, HEADER, self.rows[1:])
        result = run_script("check_audit.py", report, "--page", page, "--transcripts", self.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("警告 [A6]", result.stdout)
        self.assertNotIn("通过", result.stdout)

    def test_other_findings_warning(self):
        report = self.root / "report.md"
        page = self.root / "page.html"
        write_report(report, HEADER, self.rows)
        page.write_text(PAGE, encoding="utf-8")
        template = report.read_text(encoding="utf-8")
        table, _, _ = template.partition("## 其他发现")
        for suffix in ("", "\n## 其他发现\n\n", template[len(table):],
                       "\n## 其他发现\n<!-- 占位\n## 注释里的标题\n-->\n\n## 附录\n有正文\n",
                       "<!--\n## 其他发现\n假内容\n-->\n"):
            with self.subTest(suffix=suffix):
                report.write_text(table + suffix, encoding="utf-8")
                result = run_script("check_audit.py", report, "--page", page, "--transcripts", self.root)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn("警告 [A6] 其他发现", result.stdout)
                self.assertIn("通过：0 错误，1 警告", result.stdout)

    def test_a1_missing_row(self):
        self.assert_rule("A1", self.rows[1:])

    def test_start_ending_in_space_survives_report_roundtrip(self):
        # 第 20 个字符正好是空格时，报告读回会去掉单元格两端空白，不能因此误报 A1。
        text = "一二三四五六七八九十一二三四五六七八九 尾巴"
        page = PAGE.replace("<p>甲", f"<p>{text}")
        rows = extract_claims(page)
        self.assertFalse(rows[0].start.endswith(" "))
        report = self.root / "report.md"
        filled = [replace(rows[0], verdict="对", quote="Welcome to the specimen desk.")] + self.rows[1:]
        write_report(report, HEADER, filled)
        _, read_back = read_report(report)
        self.assertNotIn("A1", [code for code, _ in check_audit(read_back, page, self.root)])

    def test_a2_verdict(self):
        self.assert_rule("A2", [replace(self.rows[0], verdict="待核对"), *self.rows[1:]])

    def test_a3_missing_quote(self):
        self.assert_rule("A3", [replace(self.rows[0], quote=" "), *self.rows[1:]])

    def test_a4_quote_not_found(self):
        self.assert_rule("A4", [replace(self.rows[0], quote="invented"), *self.rows[1:]])

    def test_a5_quote_wrong_time(self):
        self.assert_rule("A5", [replace(self.rows[0], time="2:00"), *self.rows[1:]])

    def test_quote_across_lines(self):
        quote = "Welcome to the specimen desk. Each paper sample travels with a card"
        rows = [replace(self.rows[0], quote=quote), *self.rows[1:]]
        self.assertEqual(check_audit(rows, PAGE, self.root), [])

    def test_quote_punct_case(self):
        quote = "“ＷＥＬＣＯＭＥ   TO THE SPECIMEN DESK！”"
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
