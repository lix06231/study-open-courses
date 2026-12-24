# agy 交接（补充：S2）

> 说明：由于当前会话以 `lix` 身份运行，而 `handoff/agy.md` 属主为 `agent-gemini`（权限 `640`）无写权限，本节先单独记录于 `handoff/agy_s2.md`。

## 2026-11-26（第 1 轮 · S2 埋错核对：seeded-claude）

### 做了什么
- 用时：约 25 分钟（含逐段核对 67 个出处单位及 6 张 SVG 图示、补充理解框与全部题目）。
- 严格盲测：仅读取 `cases/seeded-claude/page.html`、`cases/seeded-claude/transcripts/*.txt`（9 段）及 `main/study-open-courses/`，未读取任何 `fixtures/`、`plan.md`、`body.html`、`sources.json` 或其他案例的核对报告。
- 生成并完成核对报告：`cases/seeded-claude/audit/audit_agy_2026-11-26.md`（67 项出处单位中标出 11 处问题，其余 56 项为 `对`；补充理解框、SVG 图示及练习题未见额外问题）。
- 运行 `check_audit.py audit_agy_2026-11-26.md --page page.html --transcripts transcripts` 退出码 `0`（零错误）。

### skill 哪里让人卡住、看不懂或要靠猜
1. **无独立出处的列表只生成一行，容易漏看第 2 条以后的问题**：`extract_claims.py` 对继承上一段出处的 `<ul>`/`<ol>` 只在清单里生成首项一行（例如第 40、44 行）。`roles/auditor.md` 只写了“对每一行读页面上的完整段落”，没有提醒“遇到列表首行时要把整张列表逐条核完”，核对者不熟悉脚本规则时容易只核第一条。
2. **“数量或顺序错”与“讲稿里没有”的边界**：当原文把“两样东西”改成“三样东西”并为此虚构出第三项时，同时命中`数量或顺序错`和`讲稿里没有`。`roles/auditor.md` 写了“选最严重的一个作判定”，但未说明这两类的严重度优先级。
3. **“讲稿里没有”时 `时间` 列怎么填**：`formats/audit-report.md` 明确了此时`讲稿原文`留空，但未说明预填的`时间`是保留原位时间还是留空（实测保留原段落时间可通过 `check_audit.py`）。

### 下一步
- 新开会话处理 `cases/yt-manual/` 第 5 阶段修订（A2 核对报告 `cases/yt-manual/audit/audit_codex_2026-11-26.md` 已就绪）。
