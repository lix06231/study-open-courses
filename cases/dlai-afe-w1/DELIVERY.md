# 交付说明 · AI for Everyone 第 1 周 · 每日学习版

> 依据他人课程内容（DeepLearning.AI《AI for Everyone》）改写，**仅供内部使用**，不得对外发布。

## 基本信息

- 课程和章节：DeepLearning.AI《AI for Everyone》第 1 周，9 段视频（08、09 为可选视频）。
- 成品：`page.html`（单文件，含 3 张内联 SVG 图）；正文源文件 `body.html`，出处对照表 `sources.json`，图 `figs/`。
- 写作者：claude-w。核对者：claude-a（报告 `audit/audit_claude-a_2026-11-26.md`，核对时的页面 `audit/page_audited.html`）。

## 天数和用时

共 7 天，每天约 19–20 分钟（热身 2 + 今天学 8–9 + 马上试 3 + 用到你身上 6），另有章末小测 7 题和错题本。

| 天 | 视频 | 总用时 |
| --- | --- | --- |
| 1 | 01 Week 1 Introduction | 19 分钟 |
| 2 | 02 Machine Learning | 20 分钟 |
| 3 | 03 What is data? | 20 分钟 |
| 4 | 04 The terminology of AI | 20 分钟 |
| 5 | 05 What makes an AI company? | 19 分钟 |
| 6 | 06 + 07 What machine learning can and cannot do / More examples | 20 分钟 |
| 7 | 08 + 09 Non-technical explanation of deep learning（可选） | 20 分钟 |

## 字幕来源

- DeepLearning.AI 课程页的 Transcript 面板讲稿，`source: manual`（平台人工字幕，非自动字幕），2026-11-26 抓取。
- 平台不支持带时间跳转：出处链接只指向课程页，显示时间，悬停提示“打开后拖到 X:XX”。
- 讲稿里的听写小错，正文按正确写法处理：`neuronet`、`neuro network`、`new network`（02 6:42、08 1:03、08 6:25、09 0:18、09 2:31）→ 神经网络；`narrow A and I toss`（01 6:32）→ ANI 任务（正文未直接引用）。

## 核对结果和处理

- 出处单位 110 个：判“对”109 个，判“过度绝对”1 个（第 69 行）。
- 已改 1 条：第 69 行，第 5 天互联网公司做法列表。补回“往往”（tend to）两处，并把“没法在两个平行宇宙里开两家”改为“很难……”。
- 其他发现 4 条：3 条确认没有问题；1 条提示语气偏强（第 7 天“只要……就能……”），已改为“如果……能……”。
- 第 77 行判“对”，建议栏有说明。核对者已确认有依据，不改。
- 处理结果都已追加在报告里。

## 检查

- `check_structure.py page.html --transcripts transcripts`：零错误、零警告。
- `check_audit.py audit/audit_claude-a_2026-11-26.md --page audit/page_audited.html --transcripts transcripts`：零错误。

## 已知遗留问题

1. 第 5 天五步 AI 转型手册：讲者只明确说了“第一步”“第二步”，第二步那句话把建团队和培训连着说，但总称“五步”。正文按讲到的事项列成五项，并加了补充理解框说明。如需更严格的处理，请项目主导裁定。
2. 第 2 天“小神经网络”一句依据的讲稿有乱码（02 6:24 “whereas if needed more data, performance keeps getting better for much longer”），正文按最可能的意思写成“性能能在更长一段时间里继续提升”。
3. 三张图是按讲者幻灯片上的示意图重画的，只表示结构或趋势，没有数值，也没加 `data-illustrative`。
4. 可选视频 08、09 单独作为第 7 天，没有放进“想深入”折叠块。
