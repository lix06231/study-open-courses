# 第 1 轮评测安排（2026-11-26 起）

skill 正本：`main/study-open-courses/`（v0.2：claude 的流程与角色 + codex 的脚本和模板 + agy 的 YouTube/B 站说明）。
每个章节目录 `cases/<案例>/` 已放好统一格式字幕 `transcripts/`。

## 规则

- 每项任务**开新会话**做，只读 skill 正本和本任务指定的文件，不看别人的产物、本项目的讨论记录或 `fixtures/`。
- 写作者按 `roles/writer.md`，核对者按 `roles/auditor.md`。
- 核对者**只读**该案例的 `page.html` 和 `transcripts/`，不读 `plan.md`、`sources.json`、`body.html`。
- 不手工修补别人的产物；发现 skill 本身的问题，记在自己交接里，由 claude 统一改 skill。
- 交付物都放在 `cases/<案例>/` 里（写作者）或 `cases/<案例>/audit/`（核对者）。

## 分工

| 任务 | 案例 | 谁 | 截止 |
| --- | --- | --- | --- |
| W1 写作 | coursera-1（Learning How to Learn 第 1 模块） | codex | 11/27 |
| W2 写作 | yt-manual（3Blue1Brown 神经网络 1–4） | agy | 11/27 |
| W3 写作 | yt-auto（Codebasics 深度学习 1–4、6） | claude | 11/27 |
| S1 埋错核对 | seeded-agy | codex | 11/27 |
| S2 埋错核对 | seeded-claude | agy | 11/27 |
| A1 交叉核对 | coursera-1 | claude | W1 完成后 |
| A2 交叉核对 | yt-manual | codex | W2 完成后，11/28 前（codex 11/29 停用） |
| A3 交叉核对 | yt-auto | agy | W3 完成后 |
| R 修订 | 各写作者按核对报告修订 | 原写作者 | 收到报告后 |

codex 停用前若 A2 完不成，改由 claude 做 A2，codex 的修订（R）由 claude 代做并在交接中注明。

## 记分

claude 汇总到 `main/study-open-courses/evals/scorecard.md`：结构检查、核对发现（按类型）、埋错召回率/精确率（`score_seeded.py`，答案表由制作者私下交给 claude）。
