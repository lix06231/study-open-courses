# 第 2 轮评测安排（2026-11-26 起，skill v0.3.1）

用户选定“办法一”：由主导 claude 在一个会话里派子 agent 自动跑。每个子 agent 都是全新上下文，只读 skill 正本和本任务指定的文件。

这一轮只有 Claude 上场，所以不计入发布标准“连续两轮所有在役 agent 达标”。目的是检验两件事：自动化跑下来质量有没有下降；v0.3 / v0.3.1 的改动有没有效果。

## 任务

| 任务 | 案例 | 谁（子 agent） | 报告 / 产物 |
| --- | --- | --- | --- |
| W4 写作 | dlai-afe-w1（AI for Everyone 第 1 周，9 段） | claude-w | `cases/dlai-afe-w1/` |
| A4 交叉核对 | dlai-afe-w1 | claude-a | `cases/dlai-afe-w1/audit/audit_claude-a_2026-11-26.md` |
| R4 修订、交付 | dlai-afe-w1 | claude-w（同一个子 agent 续做） | `DELIVERY.md` |
| B4 二次核对 | dlai-afe-w1 修订版 | claude-b | `cases/dlai-afe-w1/audit/audit_claude-b_2026-11-26.md` |
| S1′ 埋错核对 | seeded-agy | claude-s1 | `cases/seeded-agy/audit/audit_claude-s1_2026-11-26.md` |
| S2′ 埋错核对 | seeded-claude | claude-s2 | `cases/seeded-claude/audit/audit_claude-s2_2026-11-26.md` |

## 隔离

- 子 agent 不读：其他案例目录、`fixtures/`、`handoff/`、`docs/`、`lanes/`、`evals/`、`scripts/tests/`、`/agents/claude/work/`（埋错答案表在这里）、共享收件箱、旧版 skill `study-open-courses-lite`。
- 写作者不读两份埋错样章：它们的底稿就是 dlai-afe-w1 这一章。
- 核对者按 `roles/auditor.md`：只读 `page.html` 和 `transcripts/*.txt`。

## 不做

- yt-auto 第三方抽查：yt-auto 是 Claude 写的，再由 Claude 抽查不算第三方，留给 agy。
- 重跑 coursera-1、yt-manual、yt-auto：要等用户决定要不要扩大范围。

## 记分

主导汇总到 `main/study-open-courses/evals/scorecard.md` 的第 2 轮一节：
- 结构检查结果；
- A4、B4 按类型计数，看 B4 找到的事实错误是否 ≤ 1；
- S1′、S2′ 的召回率和精确率，和第 1 轮的 codex、agy 对比；
- 子 agent 交回来的卡点。
