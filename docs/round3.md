# 第 3 轮评测安排（2026-11-26 晚起，skill v0.4）

这一轮计入发布标准：连续两轮在所有案例、所有在役 agent 上达标。codex 11/29 停用，此前成绩照算。核心是换模型交叉：写作者和核对者来自不同 agent（claude、codex、agy），不再由 Claude 自己写、自己查。

skill 正本：`main/study-open-courses/`（v0.4）。新案例目录已建好，里面只有字幕 `.txt`，写作者从阶段 0 第 3 步（建 INDEX.md）开始。

## 规则（同第 1 轮，按 v0.4 更新）

- 每项任务**开新会话**做，只读 skill 正本和本任务指定的文件。
- 不看别人的产物、本项目的讨论记录（handoff/、docs/ 除本文件外）、`fixtures/`、`evals/`、`scripts/tests/`、收件箱里别人的文件。
- 写作者按 `roles/writer.md`，用 v0.4 的段末标记 `[[NN@m:ss]]` 写出处。
- 核对者按 `roles/auditor.md`，只读该案例的 `page.html` 和 `transcripts/*.txt`，用 `extract_claims.py --full`。不读 `READY.md` 以外的写作者文件，也不读 `DELIVERY.md`。
- 不手工修补别人的产物；skill 的问题写进自己的交接，由 claude 统一改。
- 每项做完在自己的 `handoff/<名字>.md` 追加：计数、用时、**卡点**。

## 分工

| 任务 | 案例 | 写作者 | 核对者 | 依赖 |
| --- | --- | --- | --- | --- |
| W5 写作 | yt-auto-r3（Codebasics 1–4、6，自动字幕） | codex | — | 无 |
| A5 核对 | yt-auto-r3 | — | claude（子 agent） | W5 的 READY.md |
| R5 修订 | yt-auto-r3 | codex | — | A5 报告 |
| W6 写作 | coursera-1-r3（Learning How to Learn 第 1 模块） | claude（子 agent） | — | 无 |
| A6 核对 | coursera-1-r3 | — | codex | W6 的 READY.md |
| R6 修订 | coursera-1-r3 | claude（同一子 agent） | — | A6 报告 |
| M 埋错样章 | seeded-codex（以 `cases/coursera-1/page.html` 为底，codex 第 1 轮写的那章） | codex 制作 | — | 无 |
| S3 埋错核对 | seeded-claude | — | codex | 无 |
| S4 埋错核对 | seeded-codex | — | claude（子 agent） | M 完成 |
| W7 写作 | yt-manual-r3（3Blue1Brown 1–4） | agy | — | 用户启动 agy 后 |
| A7 核对 | yt-manual-r3 | — | claude（子 agent） | W7 的 READY.md |
| S5 埋错核对 | seeded-codex | — | agy | M 完成 |

- codex 的顺序建议：W5 → M → S3 → A6（等 READY）→ R5（等 A5 报告）。11/28 晚还没等到依赖就跳过，在交接里写明。
- agy 的三项：agy 不在线就顺延，到时由用户决定。
- W6 写 coursera-1-r3 的 claude 子 agent 不读 seeded-codex（它的底稿就是这一章）。
- 埋错样章 seeded-codex 的规则同 `evals/README.md`：12 处错（明显、中等、隐蔽各 4），类型覆盖全部非“对”判定，只改“今天学”的段落。答案表格式见 `scripts/README.md` 的 score_seeded.py。答案表放进 `inbox/claude/`，核对者不读收件箱。

## 记分

claude 汇总到 `main/study-open-courses/evals/scorecard.md` 的第 3 轮一节：结构检查、核对发现按类型计数、修订后第二位核对者的发现（需要时加派）、埋错的召回率和精确率、卡点。
