# 交付说明

- 课程和章节：DeepLearning.AI《AI for Everyone》第 1 周，共 9 段视频（最后两段为可选视频）
- 成品：page.html（单文件网页，含 3 张内联 SVG 示意图）
- 写作者：claude-w11
- 核对者：agy，报告 audit/audit_agy_2026-11-27.md

## 天数和用时

共 6 天，另有章末小测（7 题）和错题本。

| 天 | 视频 | 每天用时 | 今天学字数 |
| --- | --- | --- | --- |
| 1 | 01 Week 1 Introduction；02 Machine Learning | 20 分钟 | 1903 |
| 2 | 03 What is data? | 20 分钟 | 1452 |
| 3 | 04 The terminology of AI | 19 分钟 | 1500 |
| 4 | 05 What makes an AI company?；06 What machine learning can and cannot do | 20 分钟 | 1676 |
| 5 | 07 More examples of what machine learning can and cannot do | 19 分钟 | 1311 |
| 6 | 08、09 Non-technical explanation of deep learning（Part 1、2，原课可选） | 19 分钟 | 1401 |

## 字幕来源

DeepLearning.AI 课程页的 Transcript 面板，平台提供的人工字幕（source: manual），不是自动字幕。统一格式文件在 transcripts/01–09_*.txt。

## 核对结果

- 判定非「对」的行数：0（共 99 行，全部判「对」）
- 实际改动处数：0（没有修订，未生成 audit/page_audited.html）
- 「其他发现」条数：0（【需改】0 条，【提示】0 条；核对者写明“未发现问题”及已扫范围）

## 检查

- `check_structure.py page.html --transcripts transcripts`：通过：0 错误，0 警告
- `check_audit.py audit/audit_agy_2026-11-27.md --page page.html --transcripts transcripts`：通过：0 错误，0 警告

## 听写问题

人工字幕里有几处听写小错，正文按正确写法处理：

- 01 6:32 “narrow A and I toss” → narrow AI tasks（狭义 AI 任务）。
- 01 2:49 有一行重复的“web search or AI applications in farming or in the factory”，按意思并入 ANI 的例子。
- 02 6:42 “neuronet” → neural net。
- 05 1:23 “AB testing” → A/B testing。
- 08 1:03 “neuro network”，08 6:25、09 0:18 和 09 2:31 的 “new network” → neural network。
- 08 2:10 “a big power” 疑为 “a big tower”。正文只写“堆成一个大网络”，不依赖这个词。

## 已知遗留问题

- 视频 05 的五步 AI 转型手册：讲者说是五步，但只明说了第一步和第二步；“建内部 AI 团队”和“提供广泛 AI 培训”在同一句里。正文按内容拆成五项，并在正文和补充框里写明第 3–5 步的编号不是讲者原话。
- 3 张示意图都依据讲述绘制，作者看不到原视频画面，与原幻灯片的样子可能不同。
- 平台不支持带时间跳转，出处链接只打开课程页，悬停提示“打开后拖到 X:XX”。
- 浏览器 375px 自检没有做：本环境不允许启动本地 HTTP 服务。

## 使用范围

本产物依据 DeepLearning.AI 的课程内容改写，版权属于原课程方，仅供内部使用，不得公开发布。
