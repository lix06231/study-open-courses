# DELIVERY

- 课程：DeepLearning.AI《AI for Everyone》
- 章节：第 1 周（9 段视频，其中最后两段为可选视频）
- 成品：page.html（单文件，已内联 3 张 SVG 示意图）
- 写作者：claude-w14
- 核对者：agy（报告 audit/audit_agy_2026-11-29.md；核对时页面 audit/page_audited.html）

## 天数与每天用时

共 5 天，另有章末小测（6 题）和错题本。

| 天 | 视频 | 每天用时（热身/今天学/马上试/用到你身上） | 今天学字数 |
| --- | --- | --- | --- |
| 1 | 01 第 1 周介绍；02 机器学习 | 20 分钟（2/9/3/6） | 2291 |
| 2 | 03 什么是数据 | 19 分钟（2/8/3/6） | 1693 |
| 3 | 04 AI 术语；05 什么让公司成为 AI 公司 | 20 分钟（2/9/3/6） | 2458 |
| 4 | 06 机器学习能做和不能做什么；07 更多例子 | 20 分钟（2/9/3/6） | 2012 |
| 5 | 08、09 深度学习非技术讲解（可选视频） | 18 分钟（2/7/3/6） | 1502 |

## 字幕来源

- 平台：learn.deeplearning.ai 课程页 Transcript 面板，人工字幕（`source: manual`），非自动字幕。统一格式字幕在 transcripts/。
- 平台不支持带时间跳转：出处链接只指向课程页，显示时间，悬停提示“打开后拖到 X:XX”。

## 核对与修订

- 判定非「对」的行数：0（共 87 个单位，全部判「对」）。
- 修改条数：0。page.html 与 audit/page_audited.html 相同。
- 「其他发现」：0 条（【需改】0，【提示】0）。核对者写明“未发现问题”，并列出了已扫范围。
- 检查结果：
  - `check_structure.py page.html --transcripts transcripts`：通过，0 错误，0 警告。
  - `check_audit.py audit/audit_agy_2026-11-29.md --page audit/page_audited.html --transcripts transcripts`：通过，0 错误，0 警告。

## 听写问题（字幕原文未改，正文用正确写法）

- 02 6:42 “neuronet” → neural net；02 3:54 “chat GPT” → ChatGPT。
- 09 0:16 “a more comp perfect example” → more complex example；09 0:18、2:31 “new network” → neural network。
- 01 6:27 “narrow A and I toss” → narrow AI tasks。
- 03 9:09 “0.001,000, just for $1”：正文只写“1 美元”。

## 已知遗留问题

- 视频 05 的“五步 AI 转型手册”：讲者说是五步，但只明确编号了第 1、2 步，其余按顺序串联（“提供 AI 培训”也可读作第 2 步的一部分）。正文按讲者顺序列五项，并写明“讲者明确编号的是第 1、2 步”。
- 三张示意图只依据字幕讲述绘制（看不到原幻灯片），图注已注明；数据量–性能图不含数值。
- 第 3 天“今天学”2458 字，接近 2500 字上限。
- 可选的浏览器自检（375px 点击各天、热身、小测、保存、完成）未做。

## 使用范围

本页内容依据 DeepLearning.AI 的课程讲稿改写，版权属于原课程方，仅供内部学习使用，不得公开发布。
