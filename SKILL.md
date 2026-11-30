---
name: study-open-courses
description: 把一门公开课的一章改写成“每日学习版”网页时使用：按天拆分，每天固定四步（热身、今天学、马上试、用到你身上），每段课程内容逐条对照讲稿并标出处和视频时间，最后由另一个 agent 交叉核对。支持 DeepLearning.AI、Coursera、YouTube、B 站等有字幕的课程。
---

# 公开课每日学习版

把一章公开课改成学习者每天花约 20 分钟、几天学完的网页。两条底线：**结构固定**，**每句课程内容都对得上讲稿**。

本 skill 里有两个角色，必须由**不同的 agent（或不同的新会话）**担任：

| 角色 | 做什么 | 说明 |
| --- | --- | --- |
| 写作者 | 拿字幕、拆天、写、自检、按核对结果修订、交付 | `roles/writer.md` |
| 核对者 | 只拿成品和字幕，逐条判定对错 | `roles/auditor.md` |

你是哪个角色，就只读对应的说明和它引用的文件。

## 流程

| 阶段 | 谁 | 做什么 | 命令 |
| --- | --- | --- | --- |
| 0 准备 | 写作者 | 按平台说明拿字幕，转成统一格式，生成时间索引 | `normalize_transcript.py`、`build_index.py` |
| 1 拆天 | 写作者 | 定每天学哪几段视频，写 `plan.md` | — |
| 2 写作 | 写作者 | 写 `body.html`，在段末标记视频和时间，生成带链接的正文 | `fill_sources.py`、`assemble.py` |
| 3 自检 | 写作者 | 结构检查全过，再自己逐条对一遍，写 `READY.md` 通知核对者 | `check_structure.py`、`check_hedges.py` |
| 4 交叉核对 | **核对者** | 生成核对清单，逐条判定，写核对报告 | `extract_claims.py`、`check_hedges.py`、`check_audit.py` |
| 5 修订 | 写作者 | 先存一份核对时的页面，再按报告逐条处理，在报告里写处理结果 | — |
| 6 交付 | 写作者 | 全部检查通过，写交付说明 | `check_structure.py`、`check_audit.py` |

脚本在 `scripts/`，用法见 `scripts/README.md`。在章节目录运行，命令用技能目录下的脚本路径。所有脚本只需要 Python 3.11+ 标准库。

## 一个章节的工作目录

```
<章节目录>/
  transcripts/   统一格式字幕 NN_<slug>.txt，以及 INDEX.md
  plan.md        拆天表
  figs/          SVG 示意图
  body.html      正文原稿，含各面板和出处标记
  body_sourced.html  脚本生成的带链接正文
  sources.json   旧版前缀映射方式使用
  page.html      组装好的整页
  READY.md       写作者自检完成，可以开始核对
  audit/         核对报告 audit_<核对者>_<日期>.md；修订前的页面 page_audited.html
  DELIVERY.md    交付说明
```

## 红线（任何角色都不能违反）

1. 讲稿是唯一依据。旧教材、笔记、自己的印象都不算。
2. 讲稿以外的解释只能放进“补充理解 · 不是课程原话”框，不能混进课程讲解。
3. 写作者不能核对自己的成品。核对者只看成品、字幕 `.txt`、本技能的工作说明和自己生成的清单。核对期间避开写作者草稿、`INDEX.md`、旧版、他人报告、`evals/`、`scripts/tests/` 和脚本源码。
4. 用词不比讲稿更绝对；数量、步骤、顺序逐条数讲稿原文，不凭印象。
5. 产物依据的是别人的课程，只能内部使用，交付说明里写明。

## 文件索引

- 页面结构约定：`formats/page.md`（含「划重点」和「配图标准」）
- 统一字幕格式：`formats/transcript.md`
- 核对报告格式：`formats/audit-report.md`
- 各平台拿字幕的方法：`platforms/<平台>.md`
- 页面模板：`assets/template.html`
- 评测方法（维护本 skill 的人看）：`evals/README.md`
