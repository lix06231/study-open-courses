# Codebasics 深度学习教程 · 第 1–4、6 集 · 每日学习版

依据 Codebasics 在 YouTube 公开的课程内容制作，仅供内部使用，不对外发布。

- 课程为 Codebasics《Deep Learning Tutorials》第 1–4 集和第 6 集，共 5 段视频，合计约 39 分钟。拆成 5 天，每天 18–20 分钟，各天分别为 19、19、20、19、18 分钟。热身 2 分钟、今天学 8–9 分钟、马上试 3 分钟、用到你身上 5–6 分钟。另有章末小测（6 题）和错题本。
- 字幕是 YouTube **自动字幕**（`source: auto`），统一格式文件和要点索引见 [transcripts/](transcripts/)。正文共 53 个出处单位。
- 独立核对者为 agy，2026-11-26 核对 53 段，全部判“对”，没有需要修订的条目。核对者还检查了 5 个补充理解框、3 张示意图和全部“马上试”题目，没有发现问题。详见 [核对报告](audit/audit_agy_2026-11-26.md)。
- `check_structure.py --transcripts` 和 `check_audit.py` 均零错误。用 Playwright 在 420px 宽度下检查过小测、错题本、完成进度、第 2 天回顾卡和术语注释，没有横向滚动。

## 自动字幕的处理

正文没有依赖听写不清的内容：

- 第 3 集 5:06 的 "Z is Euler's number" 实际指 e，正文按公式写 e。
- 第 3 集 10:43 没讲清 0.48 是哪一步算出的。正文只写“两步算完是 0.48”，自算过程放在补充理解框里。
- 第 3 集 13:29 多特征例子里的权重数字听写不清，讲者也说是随手写的，所以正文不写具体数字。
- 第 4 集人名听写前后不一（Shakib / Sakib / Saket，Chain），正文统一写 Shakib 和 Chain。
- 第 2 集讲者只给前三个原因编了号，云和 AI 热潮是接着讲的。正文照此写，补充理解框里也说明了。
- 字幕里的 Kira's、PI torch、Sigma function、paper install 分别是 Keras、PyTorch、sigmoid、pip install，正文用正确写法。

## 已知限制

- YouTube 带 `&t=` 的时间跳转还没验证。出处链接打开的是视频本身，悬停会提示“打开后拖到 X:XX”。
- 案例不含课程第 5 集，所以第 5 天对应的是课程第 4 集后半和第 6 集。

可直接打开 [page.html](page.html)。重建素材为 [body.html](body.html)、[sources.json](sources.json)、[plan.md](plan.md) 和 [figs/](figs/)。
