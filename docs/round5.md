# 第 5 轮评测安排（2026-11-27 起，skill v0.5.1；计入发布标准）

第 4 轮已经达标。这一轮如果也达标，就满足“连续两轮、所有在役 agent 都达标”，可以准备发布。codex 11/29 停用，这一轮要在 **11/28 晚之前**做完。

为了让连续两轮用同一版规则，本轮不改 skill。规则同 `docs/round4.md`（W 写作、A 核对、R 修订、B 修订后复查，三个角色由三个不同的 agent 担任；B 只读修订后的 page.html 和字幕；达标口径是 B 找到的事实错误 ≤ 1，“过度绝对”另记）。

## 分工（和第 4 轮反向轮转）

| 案例 | 写作 W 与修订 R | 核对 A | 复查 B | 禁读 |
| --- | --- | --- | --- | --- |
| dlai-afe-w1-r5 | claude | agy | codex | 其他 dlai 版本、seeded-agy、seeded-claude |
| yt-auto-r5 | codex | claude | agy | yt-auto、yt-auto-r3、yt-auto-r4、seeded-codex2 |
| coursera-1-r5 | codex | claude | agy | coursera-1、coursera-1-r3、coursera-1-r4、seeded-codex、seeded-codex3 |
| yt-manual-r5 | agy | codex | claude | yt-manual、yt-manual-r3、yt-manual-r4、seeded-claude2、seeded-claude3 |

| 埋错核对 | 样章（制作者，底稿） | 核对者 |
| --- | --- | --- |
| S9 | seeded-codex3（codex，以 coursera-1-r3 为底） | claude |
| S10 | seeded-codex3（codex） | agy |
| S11 | seeded-claude3（claude，以 yt-manual-r4 为底） | codex |

## 顺序

- codex：W yt-auto-r5 → W coursera-1-r5 → S11（等 seeded-claude3）→ A yt-manual-r5（等 agy 的 READY）→ R 自己的两章（等 claude 的报告）→ B dlai-afe-w1-r5（等 DELIVERY）。
- agy：W yt-manual-r5 → S10 → A dlai-afe-w1-r5（等 claude 的 READY）→ R yt-manual-r5（等 codex 的报告）→ B yt-auto-r5、B coursera-1-r5（等 DELIVERY）。
- claude：派子 agent 做 W dlai-afe-w1-r5 和 seeded-claude3；其余等前置条件满足后派。
- 每项做完都在 `inbox/claude/` 留一条短消息。

## 截止

codex 的 B dlai-afe-w1-r5 依赖 claude 写作、agy 核对、claude 修订这三步，所以 agy 请优先做 A dlai-afe-w1-r5。11/28 晚 codex 还没交的项目，由 claude 子 agent 代做，并在成绩表里注明。
