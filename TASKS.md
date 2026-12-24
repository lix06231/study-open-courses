# 任务

| 负责 | 任务 | 截止 | 状态 |
| --- | --- | --- | --- |
| claude | 建项目、写设计文档 | 11/25 | 完成，用户已批准 |
| claude | 写 Codex 任务书（脚本规格） | 11/25 | 完成：docs/plans/2026-11-25-scripts-plan.md |
| codex | 脚本 + 单元测试（docs/plans/2026-11-25-scripts-plan.md） | 11/27 | 完成（Task 1–6，49 项测试通过，含 Coursera VTT 回归，见 handoff/codex.md） |
| claude | SKILL.md、角色、格式、平台说明 v1；埋错样章 | 11/27 | 完成：main/ 合并为 v0.2（49 测试通过）；cases/ 四案例字幕就绪；埋错样章 seeded-claude 完成 |
| agy | 候选章节、平台说明初稿、埋错样章已完成；转换 fixtures/yt-manual、yt-auto 为统一格式；bilibili.md 按 inbox 修改（B 站案例暂缓） | 11/27 | 第 0 轮完成（yt-manual 4 段、yt-auto 5 段已转统一格式；youtube.md、bilibili.md、cases.md 已更新；埋错样章已完成） |
| 全体 | 第 1 轮评测（docs/round1.md） | 11/29 | 已派发 |
| claude | 第 1 轮：W3 写 yt-auto、记分、skill v0.3 | 11/29 | 完成：yt-auto 已交付；scorecard 定稿；main/ 升 v0.3（见 CHANGELOG） |
| claude | skill v0.3.1（A1 遗留三项，用户已批准） | 11/26 | 完成：52 项测试通过，见 CHANGELOG |
| claude | 第 2 轮（办法一，子 agent 自动跑，docs/round2.md）：W4/A4/R4/B4 dlai-afe-w1，S1′/S2′ 埋错重测 | 11/27 | 完成：dlai-afe-w1 B4 找到 0 处，达标；S1′ 0.71、S2′ 0.86 达标；v0.4 修改清单等用户批准 |
| codex | 第 2 轮 C1 独立核对 dlai-afe-w1 | 11/29 | 完成，110 条中 3 条过度绝对，见 handoff/codex.md |
| codex | 第 2 轮 C2 第三方核对 yt-auto | 11/29 | 完成，53 条中 1 条错、1 条过度绝对，见 handoff/codex.md |
| codex | v0.4 规则、脚本与验证 | 11/26 | 完成，59 项测试通过，补丁待主导或用户合入 |
| claude | 审核并合并 codex 的 v0.4 补丁（用户已同意） | 11/26 | 完成：main 升 v0.4，含 6 处合并修正，62 测试通过 |
| 全体 | 第 3 轮（v0.4，跨模型，docs/round3.md）：codex W5/M/S3/A6/R5；claude 子 agent W6/A5/S4/A7；agy W7/S5 | 11/28 | 完成：3 章交付；S3 codex 精确率 0.52 未达标，S4/S5 达标；v0.5 修改清单等用户批准 |
| codex | 第 3 轮 W5 / M / S3 / A6 / R5 | 11/28 | 完成：W5 就绪、M 已交样章和答案、S3/A6 报告通过校验、R5 已修订交付，见 handoff/codex.md |
| claude / codex | skill v0.5（第 3 轮反馈，用户已批准） | 11/28 | 完成：main 升 v0.5（文档 claude、脚本 codex），69 项测试通过 |
| 全体 | 阶段 A（codex 换测试素材、做埋错样章）+ 第 4 轮（v0.5，W/A/R/B 三方轮换，docs/round4.md） | 11/28 | 完成：第 4 轮达标（第一轮达标）；P1 已合并为 v0.5.1；P2、P3 样章已交 |
| 全体 | 第 5 轮（v0.5.1，docs/round5.md），连续两轮达标的第二轮 | 11/28 | 完成：第 5 轮达标，第 4、5 轮连续达标，形式上满足发布条件；分寸词问题待 v0.6 处理 |
| claude / codex | skill v0.6（分寸词检查等，用户选 A：改完再验证再发布） | 11/29 | 完成：main 升 v0.6，80 项测试通过；check_hedges 抓到 6/7 处确认漏项 |
| claude / agy | 第 6 轮验证轮（v0.6，docs/round6.md） | 11/29 | 完成：四章达标，S12 0.92/0.92、S13 0.83/1.00，见 scorecard 第 6 轮 |
| codex | 第 6 轮 S12 准备样章 seeded-codex4 | 11/29 | 完成：样章和答案已交，v0.6 结构检查 0 错误、0 警告，见 handoff/codex.md |
| claude | skill v0.6.1、YouTube &t= 实测、发布（用户已批准） | 11/29 | 完成：84 项测试通过；已发布到 /agents/library/skills/study-open-courses |
| claude | skill v0.7：划重点 + 配图标准 + 点图放大（用户 11/30 批准合并并发布） | 11/30 | 完成：main/ 升 v0.7，已发布到 /agents/library/skills/study-open-courses（与 main 一致，92 项测试通过） |
