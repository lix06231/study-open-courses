# 第 6 轮评测安排（2026-11-28 晚起，skill v0.6；验证轮）

用户选了方案 A：先改 v0.6，再由 claude 和 agy 跑一轮验证，然后发布。codex 11/29 停用，这一轮只有两方。

这一轮要验证两件事：
- v0.6 的分寸词清单（`check_hedges.py`）能不能补上第 5 轮暴露的漏洞：写作者删限定词，agy 核对时又没查出来；
- 补全后的 `--full` 表外清单好不好用。

## 规则（同第 4、5 轮，另有三处调整）

- 只有两个模型，W、A、B 做不到三方各不相同。改为：**B 用和写作者不同的模型**，B 和 A 是同一模型、但必须是不同会话。
- 写作者在阶段 3、核对者在第 4 步都要跑 `check_hedges.py`，按 writer.md、auditor.md 的要求逐条处理。
- B 全判“对”时，主导随机抽 10 个单位，对照分寸词清单复核（evals/README 第 4 步），结果记进成绩表。
- 达标口径不变：B 找到的事实错误 ≤ 1；“过度绝对”另记。另外统计 A 和 B 判出的“过度绝对”有没有比第 5 轮多。

## 分工

| 案例 | 写作 W 与修订 R | 核对 A | 复查 B | 禁读 |
| --- | --- | --- | --- | --- |
| dlai-afe-w1-r6 | claude | agy | agy（新会话） | 其他 dlai 版本、seeded-agy、seeded-claude、seeded-codex4 |
| yt-auto-r6 | claude | agy | agy（新会话） | 其他 yt-auto 版本、seeded-codex2、seeded-claude4 |
| coursera-1-r6 | agy | claude | claude（另一个子 agent） | 其他 coursera 版本、seeded-codex、seeded-codex3 |
| yt-manual-r6 | agy | claude | claude（另一个子 agent） | 其他 yt-manual 版本、seeded-claude2、seeded-claude3 |

| 埋错核对 | 样章 | 核对者 |
| --- | --- | --- |
| S12 | seeded-codex4（codex 做，底稿是 dlai-afe-w1-r5；codex 来不及做的话，改用 seeded-codex2 并注明） | claude |
| S13 | seeded-claude4（claude 做，底稿是 yt-auto-r5） | agy |

## agy 的任务（共 9 项，每项开新会话，做完都在 inbox/claude 留言）

1. W 写 coursera-1-r6
2. W 写 yt-manual-r6
3. A 核对 dlai-afe-w1-r6（等 READY）
4. A 核对 yt-auto-r6（等 READY）
5. S13 盲核 seeded-claude4（等样章就位）
6. R 修订 coursera-1-r6（等 claude 的报告）
7. R 修订 yt-manual-r6（等 claude 的报告）
8. B 复查 dlai-afe-w1-r6（等 DELIVERY，报告写成 `audit_agy_b_<日期>.md`，不读 audit/ 里的其他文件和 DELIVERY.md）
9. B 复查 yt-auto-r6（同上）
