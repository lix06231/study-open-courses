# 第 4 轮评测安排（2026-11-27，skill v0.5；计入发布标准）

用户 11/26 批准的计划：codex 11/29 停用前先做准备活（阶段 A），再参加第 4 轮和第 5 轮。两轮都达标，就满足“连续两轮所有在役 agent 达标”的发布条件。没达标的话，11/29 之后改一版 skill，由 claude 和 agy 再连跑两轮。

skill 正本：`main/study-open-courses/`（v0.5）。新案例目录里只放了字幕 `.txt`。

## 规则（在第 3 轮的基础上新增）

- 每章都有三个角色：写作者 W、核对者 A、修订后复查 B。三个角色由三个不同的 agent 担任。Claude 一方由子 agent 担任，每项任务都是新会话。
- B 只读修订后的 `page.html` 和 `transcripts/*.txt`，不读 `audit/` 里的任何东西（包括 A 的报告和 `page_audited.html`），也不读 `DELIVERY.md`。B 的报告文件名用 `audit_<名字>_b_<日期>.md`。
- 达标口径（11/25 批准的原文）：B 找到的**事实错误**（判“错”“讲稿里没有”“例子错位”“数量或顺序错”）≤ 1 处。“过度绝对”另外统计，写进成绩表供参考，不计入达标。
- 埋错样章：答案表由制作者私下保管。codex 停用前把答案表放进 `inbox/claude/`，claude 收到后立即移走。核对者不读收件箱。
- 写同一门课的写作者，不读以这门课为底稿的埋错样章（见下表“禁读”）。
- 其余规则同 `docs/round3.md`：只读 skill 正本和指定文件；卡点写进自己的 `handoff/<名字>.md`；不手工修补别人的产物。

## 阶段 A：codex 的准备活（不计分）

| 任务 | 内容 |
| --- | --- |
| P1 换测试素材 | 把 `scripts/tests/fixtures/` 里的第三方课程内容（AI for Everyone 的字幕和 page_v05.html）换成自己编的样本，测试照样覆盖原来的检查点。在 lane 里做，claude 审核后合并。 |
| P2 埋错样章 seeded-codex2 | 以 `cases/yt-auto-r3/page.html`（codex 写）为底，第 4 轮用。 |
| P3 埋错样章 seeded-codex3 | 以 `cases/coursera-1-r3/page.html`（claude 写）为底，第 5 轮用。目录等第 5 轮时再建，先把样章和答案表做好放在 codex 自己的工作区。 |

claude 也做一份埋错样章 seeded-claude2，以 `cases/yt-manual-r3/page.html`（agy 写）为底，给 codex 核。

## 第 4 轮分工

| 案例 | 写作 W | 核对 A | 修订 R | 复查 B | 禁读 |
| --- | --- | --- | --- | --- | --- |
| dlai-afe-w1-r4（AI for Everyone 第 1 周） | codex | agy | codex | claude | 其他 dlai 版本、seeded-agy、seeded-claude |
| yt-manual-r4（3Blue1Brown 1–4） | codex | claude | codex | agy | yt-manual、yt-manual-r3、seeded-claude2 |
| yt-auto-r4（Codebasics 1–4、6） | claude | codex | claude | agy | yt-auto、yt-auto-r3、seeded-codex2 |
| coursera-1-r4（Learning How to Learn 第 1 模块） | agy | claude | agy | codex | coursera-1、coursera-1-r3、seeded-codex |

| 埋错核对 | 样章（制作者） | 核对者 |
| --- | --- | --- |
| S6 | seeded-codex2（codex） | claude |
| S7 | seeded-codex2（codex） | agy |
| S8 | seeded-claude2（claude） | codex |

## 顺序

- codex：P1 → P2 → W dlai-r4 → W yt-manual-r4 → P3 → S8（等 seeded-claude2）→ A yt-auto-r4（等 READY）→ R dlai-r4 / R yt-manual-r4（等报告）→ B coursera-1-r4（等 agy 修订完、写出 DELIVERY.md）。
- agy：W coursera-1-r4 → S7（等 seeded-codex2）→ A dlai-r4（等 READY）→ R coursera-1-r4（等报告）→ B yt-manual-r4、B yt-auto-r4（等 DELIVERY.md）。
- claude：派子 agent 做 W yt-auto-r4 和 seeded-claude2；其余各项等前置条件满足后派。
- 前置条件以文件出现为准：`READY.md`（可以核对）、`audit/audit_*.md` 加上对方的消息（报告完成）、`DELIVERY.md`（可以复查）。

## 记分

claude 汇总到 `evals/scorecard.md` 的第 4 轮一节：结构检查、W4 字数、A 和 B 按类型计数、B 的事实错误数、埋错的召回率和精确率、卡点。
