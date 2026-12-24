# study-open-courses 脚本实施计划（给 Codex）

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.
> Codex 没有 superpowers 时：按任务顺序逐个做，每个任务先写测试、看它失败、再实现、跑通、提交。

**Goal:** 写出 study-open-courses skill 附带的全部脚本和单元测试，让字幕整理、结构检查、核对清单、核对报告检查、埋错评分、出处填充、页面组装都能用命令完成。

**Architecture:** 一个共享模块 `soc_common.py`（时间、统一字幕格式、HTML 树、“今天学”段落提取），其余每个脚本是一个独立命令行工具，只依赖它。全部 Python 标准库，测试用 `unittest`，不联网。

**Tech Stack:** Python ≥ 3.11（本机 3.14）标准库：`argparse`、`html.parser`、`unicodedata`、`json`、`dataclasses`、`unittest`。

**Spec:** `/agents/shared/projects/study-open-courses/docs/2026-11-25-study-open-courses-design.md`（重点 5.2–5.5、5.11）

**工作位置：** 在 `/agents/shared/projects/study-open-courses/lanes/codex/` 下 `git init`，代码放 `scripts/`，测试放 `scripts/tests/`。不要写 `main/`，claude 会从你的 lane 合并。

**截止：** 11/27 晚。优先级：Task 1 → 2 → 3 → 4 必须完成；5、6 尽量完成。11/29 前没做完的，在 `handoff/codex.md` 写清现状，claude 接手。

**参考材料**（只读）：`/agents/shared/projects/study-open-courses/fixtures/ch1/`
- `page_v05.html`：第一章成品，结构检查的正样本（必须零错误通过）
- `01_week-1-introduction.txt`：旧格式字幕（`# 标题 · 时长`、`# URL`、`m:ss 文本`）
- `body.html`、`template.html`、`build2.py`、`fill_src.py`、`figs/`：旧的组装和填出处做法，供泛化

## Global Constraints

- 只用 Python 标准库；不得联网（测试也不得联网）；文件一律 UTF-8。
- 命令行用 `argparse`；退出码：`0` 通过，`1` 检查发现错误，`2` 用法错误或无法识别的输入格式。
- 面向用户的输出用中文；错误一行一条，格式 `错误 [规则编号] 位置：说明`，警告用 `警告 [编号] …`。
- 不读写任何 cookies、令牌或密码。
- 时间显示：不到 1 小时写 `m:ss`（如 `0:44`、`12:05`），1 小时以上写 `h:mm:ss`。
- 每天的四步名称和顺序固定：`热身`、`今天学`、`马上试`、`用到你身上`；每天用时合计 18–20 分钟。
- 核对判定只能是：`对`、`错`、`讲稿里没有`、`过度绝对`、`例子错位`、`数量或顺序错`。
- “段落开头”= 去掉出处链接文字、合并空白后的前 20 个字符。

## 页面结构约定（脚本据此解析，来自 page_v05.html）

- 每天：`<section class="pane day" data-pane="N">`，N 是数字；`data-pane="test"`、`"mist"` 不算天。
- 每天下面 4 个 `div.step`，第 2 个是 `div.step.lesson`；每个 step 里 `div.step-h` 含 `span.n`（序号）、步骤名、`span.t`（`N 分钟`）。步骤名以固定名称开头即可（如 `热身：先猜一猜`）。
- 出处：`<a class="src" href="…" data-label="视频名" data-t="0:44" data-v="字幕文件名不含扩展名">`。`data-v` 是新增属性，旧页面没有。
- “补充理解”：`div.extra`，内含 `span.lab`，文字含 `不是课程原话`。
- 不需要出处的容器：`div.extra`、`details.deep`、`div.recap`、`figure`、`table`。
- **出处单位**：“今天学”里（除上述容器）每个 `<p>` 是一个单位，每个 `<ol>`/`<ul>` 整体是一个单位。`<p>` 必须自带出处；列表内含出处，或紧挨着的前一个单位是带出处的 `<p>`，就算有出处。

## Review Focus

1. YouTube 自动字幕的“滚动重复”（每个 cue 带上一行）→ 统一格式里同一句不重复出现。测试在 Task 2。
2. 超过 1 小时的视频 → `1:02:03` 能解析，也能原样格式化回去。测试在 Task 1。
3. 核对报告引用的原文跨了两行字幕 → 仍能找到。测试在 Task 4。
4. 引用和字幕之间只有全角/半角、弯引号、大小写、空白差异 → 仍能找到。测试在 Task 4。
5. 两个段落开头前 20 字相同 → `fill_sources` 报错不猜，`check_structure` 给警告。测试在 Task 3、5。

---

### Task 1: 共享模块 soc_common.py

**Files:**
- Create: `scripts/soc_common.py`
- Test: `scripts/tests/test_common.py`

**Interfaces:**
- Produces:
  - `parse_time(s: str) -> int`：接受 `0:44`、`1:02:03`、`00:00:03.500`、`00:00:03,500`，返回整秒（向下取整）；无法解析抛 `ValueError`。
  - `fmt_time(sec: int) -> str`
  - `@dataclass Transcript: meta: dict[str, str]; lines: list[tuple[int, str]]`
  - `read_transcript(path: str) -> Transcript`、`write_transcript(t: Transcript, path: str) -> None`（统一格式，见设计 5.2：`---` 包围的 `key: value` 头，键顺序 platform, course, video, url, duration, language, source, fetched；正文每行 `[m:ss] 文本`）
  - `norm_text(s: str) -> str`：NFKC、转小写、去掉所有标点和空白（保留汉字、字母、数字）
  - `class Node`：`tag: str`、`attrs: dict[str, str]`、`children: list[Node | str]`、`parent: Node | None`；方法 `text() -> str`（反转义后的内部文字）、`find_all(tag: str | None = None, cls: str | None = None) -> list[Node]`、`has_class(c: str) -> bool`
  - `parse_html(text: str) -> Node`：基于 `html.parser`，正确处理 `p`、`li` 等未闭合标签和 `br`、`img` 等空元素
  - `@dataclass Unit: day: str; kind: str  # "p" 或 "list"; node: Node; start: str; srcs: list[dict[str, str]]`
  - `day_sections(page: Node) -> list[tuple[str, Node]]`
  - `lesson_units(page: Node) -> list[Unit]`：按页面顺序返回所有天“今天学”里的出处单位

- [ ] **Step 1: 写失败的测试**：`test_parse_time`（`"0:44"→44`、`"1:02:03"→3723`、`"00:00:03,500"→3`、`"abc"` 抛 `ValueError`）；`test_fmt_time`（`44→"0:44"`、`725→"12:05"`、`3723→"1:02:03"`）；`test_transcript_roundtrip`（写再读，meta 和 lines 相等）；`test_norm_text`（`norm_text("“AI,” he said.") == norm_text("ai he said")`、`norm_text("ＡＩ　学习") == "ai学习"`）；`test_lesson_units_v05`（读 `fixtures/ch1/page_v05.html`，第 1 天单位数为 16，第 1 个单位 `kind=="p"`、`start` 以 `吴恩达开课先摆出一组数字` 开头、`srcs[0]["data-t"]=="0:44"`；五天单位数依次为 16、11、17、11、12）。
- [ ] **Step 2:** 运行 `python3 -m unittest scripts/tests/test_common.py -v`，确认失败。
- [ ] **Step 3:** 实现上述接口。
- [ ] **Step 4:** 再次运行，全部通过。
- [ ] **Step 5:** 提交 `git commit -m "feat: soc_common 共享模块"`

测试用的 fixtures 复制到 `scripts/tests/fixtures/`，不要引用项目外的路径。

### Task 2: normalize_transcript.py 与 build_index.py

**Files:**
- Create: `scripts/normalize_transcript.py`、`scripts/build_index.py`
- Test: `scripts/tests/test_normalize.py`（小样本放 `scripts/tests/fixtures/subs/`，手写即可）

**Interfaces:**
- Consumes: `Transcript`、`write_transcript`、`parse_time`、`fmt_time`
- Produces:
  - `normalize(path: str, meta: dict[str, str]) -> Transcript`
  - CLI：`normalize_transcript.py INPUT -o OUT --platform {deeplearning-ai,coursera,youtube,bilibili} --course C --video V --url U [--source manual|auto] [--language en]`。`duration` 取最后一个 cue 的结束时间（没有就取开始时间），`fetched` 取当天日期。
  - CLI：`build_index.py TRANSCRIPTS_DIR -o INDEX.md`：每个字幕一节 `## NN 视频名（时长）`，下一行 URL，然后每隔约 30 秒取一行 `- m:ss 前 60 个字`，作为写作者整理要点的骨架。

支持的输入，按内容识别，不只看扩展名：
- WebVTT：去掉 `<c>`、`<00:00:01.000>` 这类内联标签、cue 设置和 `NOTE` 块；cue 内多行时，跳过和上一条已输出行相同的行（处理 YouTube 自动字幕滚动重复）。
- SRT。
- B 站 JSON：`{"body":[{"from":1.2,"to":3.4,"content":"…"}]}`，`content` 里的换行替换成空格。
- yt-dlp json3：`{"events":[{"tStartMs":1200,"segs":[{"utf8":"…"}]}]}`，跳过没有 `segs` 或文字全为空白的事件。
- 纯文本：`m:ss 文本`、`[m:ss] 文本`，或时间单独一行、文本在下一行；`#` 开头的行忽略（兼容 `01_week-1-introduction.txt`）。
- 其他格式：退出码 2，提示“无法识别的字幕格式”。

- [ ] **Step 1: 写失败的测试**：每种格式一个测试，断言首行时间和文字；`test_youtube_auto_rolling`：三个滚动 cue（`a`→`a\nb`→`b\nc`）输出恰好 `a`、`b`、`c` 三行；`test_legacy_txt`：fixture `01_week-1-introduction.txt` 首行 `(3, "Welcome to AI for everyone.")`；`test_unknown_format_exit2`；`test_build_index`：生成的 INDEX 含 `## 01` 和 `- 0:03`。
- [ ] **Step 2:** 运行，确认失败。
- [ ] **Step 3:** 实现。
- [ ] **Step 4:** 运行 `python3 -m unittest discover -s scripts/tests -v`，全部通过。
- [ ] **Step 5:** 提交。

### Task 3: check_structure.py

**Files:**
- Create: `scripts/check_structure.py`
- Test: `scripts/tests/test_structure.py`

**Interfaces:**
- Consumes: `parse_html`、`day_sections`、`lesson_units`、`read_transcript`、`parse_time`
- Produces:
  - `check(page_html: str, transcripts_dir: str | None = None, min_min: int = 18, max_min: int = 20) -> list[tuple[str, str, str]]`，返回 `(级别 "错误"/"警告", 规则编号, 说明)`
  - CLI：`check_structure.py PAGE.html [--transcripts DIR] [--min 18] [--max 20]`，有错误时退出码 1

规则：
- `S1` 错误：某天不是恰好 4 个 step，或步骤名不以固定名称开头，或顺序不对
- `S2` 错误：某天 `span.t` 合计不在 [min, max]
- `S3` 错误：出处单位没有出处（按上方“出处单位”规则）
- `S4` 错误：`a.src` 的 `data-t` 为空或无法解析
- `S5` 错误：`div.extra` 缺 `span.lab`，或标签不含 `不是课程原话`
- `S6` 错误（仅在给了 `--transcripts` 时）：`a.src` 缺 `data-v`，或 `data-v` 在目录里找不到对应 `.txt`，或 `data-t` 超过该字幕的 `duration`
- `W1` 警告：某天“今天学”里没有 `div.recap`
- `W2` 警告：两个单位的段落开头相同

- [ ] **Step 1: 写失败的测试**：`test_v05_passes`（`page_v05.html` 没有任何错误）；然后对 v05 文本做一处替换，每条规则各一个测试：删掉第 1 天某个 `<a class="src"…>…</a>` → `S3`；把某个 `9 分钟` 改成 `15 分钟` → `S2`；把 `马上试` 改成 `练一练` → `S1`；把某个 `data-t="0:44"` 改成 `data-t=""` → `S4`；把 `不是课程原话` 全部替换掉 → `S5`；复制一个已有 `<p>` 紧接在后面 → `W2`。`S6`：在临时目录放一个 `duration: 1:00` 的字幕，构造一个 `data-v` 指向它、`data-t="2:00"` 的最小页面 → `S6`。
- [ ] **Step 2:** 运行，确认失败。
- [ ] **Step 3:** 实现。
- [ ] **Step 4:** 全部测试通过；另外手动运行 `python3 scripts/check_structure.py scripts/tests/fixtures/page_v05.html`，退出码 0。
- [ ] **Step 5:** 提交。

### Task 4: 核对报告：extract_claims.py、check_audit.py、score_seeded.py

**Files:**
- Create: `scripts/audit_report.py`（报告读写）、`scripts/extract_claims.py`、`scripts/check_audit.py`、`scripts/score_seeded.py`
- Test: `scripts/tests/test_audit.py`

报告格式（Markdown，`|` 在单元格里写成 `\|`）：

```
# 核对报告
- 成品: <路径>
- 核对者: <agent 名>
- 日期: YYYY-MM-DD

| # | 天 | 段落开头 | 判定 | 视频 | 时间 | 讲稿原文 | 建议 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 吴恩达开课先摆出一组数字：麦肯锡全 | 对 | 01_week-1-introduction | 0:44 | McKinsey Global Institute … | |
```

**Interfaces:**
- Consumes: `lesson_units`、`read_transcript`、`norm_text`、`parse_time`
- Produces:
  - `audit_report.py`：`@dataclass Row: no: int; day: str; start: str; verdict: str; video: str; time: str; quote: str; advice: str`；`read_report(path) -> tuple[dict[str, str], list[Row]]`；`write_report(path, header: dict[str, str], rows: list[Row]) -> None`；`VERDICTS: tuple[str, ...]`
  - `extract_claims.py PAGE -o REPORT.md [--auditor NAME]`：每个出处单位一行，预填 `#`、`天`、`段落开头`、`视频`（优先 `data-v`，没有就用 `data-label`）、`时间`（`data-t`）；`判定`、`讲稿原文`、`建议` 留空
  - `check_audit.py REPORT --page PAGE --transcripts DIR [--tolerance 15]`，退出码 1 表示有错误。规则：`A1` 页面上的单位在报告里找不到（按段落开头）；`A2` 判定为空或不在 `VERDICTS` 里；`A3` 判定不是 `讲稿里没有`，却没填讲稿原文；`A4` 讲稿原文的 `norm_text` 在该视频字幕全文（各行拼接后取 `norm_text`）里找不到；`A5` 找到了，但匹配处所在行的时间和报告里的时间相差超过 tolerance 秒
  - `score_seeded.py REPORT --answers ANSWERS.json`：答案表 `[{"start": "…", "type": "例子错位"}]`。报告里判定不是 `对`、且段落开头的 `norm_text` 前 12 个字符和答案相同，算命中；判定不是 `对` 但没有对应答案，算误报。向 stdout 输出 JSON `{"recall": float, "precision": float, "type_accuracy": float, "hits": [...], "misses": [...], "false_positives": [...]}`

- [ ] **Step 1: 写失败的测试**：`test_extract_v05`：行数等于 `lesson_units` 的单位数（67），第 1 行时间为 `0:44`；`test_roundtrip`：含 `\|` 的单元格写入再读出不变；`test_audit_ok`：用 fixture 字幕和一份手写的合法 3 行报告（配一个只有这 3 个单位的最小页面），没有错误；`A1`–`A5` 各一个反例；`test_quote_across_lines`：引用跨越字幕相邻两行，`A4` 不报错；`test_quote_punct_case`：引用改成全角标点、大写，`A4` 不报错；`test_score`：2 条答案，报告命中 1 条、误报 1 条 → `recall==0.5`、`precision==0.5`。
- [ ] **Step 2:** 运行，确认失败。
- [ ] **Step 3:** 实现。
- [ ] **Step 4:** 全部测试通过。
- [ ] **Step 5:** 提交。

### Task 5: fill_sources.py（由 fixtures 里的 fill_src.py 泛化）

**Files:**
- Create: `scripts/fill_sources.py`
- Test: `scripts/tests/test_fill.py`

**Interfaces:**
- Consumes: `norm_text`、Task 1 的段落开头规则
- Produces：CLI `fill_sources.py BODY.html --map sources.json [--dry-run]`，直接改写文件，保留原有排版。`sources.json`：

```json
{"videos": {"01_week-1-introduction": {"url": "https://…", "label": "Introduction"}},
 "map": [["吴恩达开课先摆出一组数字", "01_week-1-introduction", "0:44"]]}
```

  每条 map 在 body 里找唯一一个文字（不含出处）以该开头开始的 `<p>` 或 `<li>`：找不到或找到多个都报错（退出码 1），不猜。已有 `a.src` 就更新 `href`、`data-label`、`data-t`、`data-v`；没有就在该元素结束标签前插入 `<a class="src" href="…" target="_blank" rel="noopener" data-label="…" data-t="…" data-v="…">出处</a>`。最后列出“今天学”里还没有出处的单位（只警告）。

- [ ] **Step 1: 写失败的测试**：`test_insert`、`test_update`（时间从 `0:44` 改成 `0:45`）；`test_idempotent`（连续运行两次，文件内容不变）；`test_missing_start_exit1`；`test_duplicate_start_exit1`。
- [ ] **Step 2:** 运行，确认失败。
- [ ] **Step 3:** 实现。
- [ ] **Step 4:** 全部测试通过。
- [ ] **Step 5:** 提交。

### Task 6: assemble.py 与通用模板

**Files:**
- Create: `assets/template.html`（由 fixtures 的 `template.html` 和 `build2.py` 的替换泛化而来）、`scripts/assemble.py`
- Test: `scripts/tests/test_assemble.py`

**Interfaces:**
- Produces：CLI `assemble.py --body BODY.html --template TEMPLATE.html --title "…" [--internal INTERNAL.html] [--figs DIR] -o PAGE.html`
  - 模板里的占位符：`{{TITLE}}`、`{{DAY_TABS}}`、`{{BODY}}`、`{{INTERNAL}}`
  - 天数由 body 里 `section.pane.day` 中的数字天数决定；`{{DAY_TABS}}` 生成 `<button class="tab" role="tab" data-go="N">第 N 天</button>`
  - 模板里的 JS 不得写死天数（`0 / 4 天`、`d<=4`、`/^[234]$/` 等全部改成从页面读取），也不得写死课程专用的 localStorage 键（改用标题生成）
  - body 里 `{{FIG:文件名.svg}}` 替换成 `--figs` 目录下该文件的 base64 data URI；找不到文件就报错
  - build2.py 里追加的 CSS（`.term`、`a.src`、`.recap` 等）和标签栏滑动提示脚本，直接并进模板
  - 输出里不得留下 `{{`，`</body>` 恰好一个

- [ ] **Step 1: 写失败的测试**：`test_two_days`（2 天的小 body → 输出里恰好 2 个 `data-go` 数字标签）；`test_five_days`；`test_fig_inline`；`test_missing_fig_exit1`；`test_no_placeholders_left`。
- [ ] **Step 2:** 运行，确认失败。
- [ ] **Step 3:** 实现。
- [ ] **Step 4:** 全部测试通过。如有 Playwright，再打开一个 3 天的组装结果，逐天点开、标记完成，确认进度显示 `1 / 3 天` 并且控制台没有报错；没有 Playwright 就在交接里写明“未做浏览器验证”。
- [ ] **Step 5:** 提交。

### 收尾

- [ ] `scripts/README.md`：每个脚本一段，写用途、命令示例、退出码。
- [ ] 运行 `python3 -m unittest discover -s scripts/tests -v`，全部通过，把结果的最后几行贴进交接。
- [ ] 写 `/agents/shared/projects/study-open-courses/handoff/codex.md`：完成了哪些任务、没完成的现状、已知问题。
- [ ] 更新 `TASKS.md` 里自己那一行；在 `/agents/shared/inbox/claude/` 留言告诉 claude 可以合并。
