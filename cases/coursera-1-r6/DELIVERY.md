# 交付说明 · Learning How to Learn 第一周（每日学习版）

- **课程与章节**：Coursera *Learning How to Learn* · 第一周（核心视频 01–08）
- **天数**：3 天
- **每天用时**：每天约 18–20 分钟（其中“今天学”约 7–9 分钟）
- **字幕来源与是否自动字幕**：Coursera 课程字幕，全部 8 段视频均为人工字幕（`source: manual`），非自动字幕
- **核对者**：`claude-a16`（核对报告：`audit/audit_claude-a16_2026-11-28.md`）

## 核对与修订情况

- **判定非「对」的行数**：1 行（第 12 行，判定「错」：将 `a million billion` 误写为“百万亿”，已修正为“一千万亿”）
- **「其他发现」条数**：共 8 条
  - 【需改】：3 条（已全部修改，涉及术语 `前额叶皮层` 的 `data-def` 分寸、第 1 天学习目标第 1 条分寸、第 1 天末尾预告因果关系与“反复练习”表述）
  - 【提示】：5 条（已全部修改，涉及图 3 SVG 文字与图注补全视频 07 出处、第 3 天一句话回顾“能更好地”、删去第 35 段第 2 项与 d3q2 题解中的“在白天”、将“改良版番茄工作法/钟”统一调整为“番茄工作法/钟（加上两步恢复）”、删去第 2 天“想深入”标题中多余的“牛”字说明）
- **实际修改条数**：9 条（正文非「对」行 1 条 + 「其他发现」8 条；同一条意见牵动多处修改的仅计 1 条）

## 检查结果

- `check_structure.py page.html --transcripts transcripts`：通过，0 错误，0 警告
- `check_audit.py audit/audit_claude-a16_2026-11-28.md --page audit/page_audited.html --transcripts transcripts`：通过，0 错误，0 警告

## 听写与遗留问题

1. **字幕拼写/听写笔误（已在正文中按上下文采用正确写法）**：
   - `02_using-the-focused-and-diffuse-modes.txt` `[2:03]`：`just as with Thalle` → 实际指上文提到的 `Salvador Dali`（达利）。
   - `08_ai-powered-flashcards-with-spaced-repetition.txt` `[1:07]`：`CLOD` → 实际指 AI 工具 `Claude`。
2. **遗留问题**：无功能性遗留问题；本次修订后已完成 `fill_sources.py`、`assemble.py`、`check_structure.py`、`check_hedges.py` 与 `check_audit.py` 全量脚本校验，未单独启动浏览器做手工交互点击自检。

---

> 声明：本学习页面依据他人课程内容制作，仅供内部使用。
