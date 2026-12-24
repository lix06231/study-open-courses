# DELIVERY

- 课程：Codebasics · Deep Learning Tutorials（YouTube）
- 章节：入门，原课第 1、2、3、4 集和第 6 集（原课第 5 集不在本章；文件 05 = 原课第 6 集）
- 天数：3 天，每天约 20 分钟（热身 2 + 今天学 9 + 马上试 3 + 用到你身上 6）
  - 第 1 天：第 1、2 集，今天学 1251 字
  - 第 2 天：第 3 集，今天学 1722 字
  - 第 3 天：第 4 集 + 原课第 6 集，今天学 1588 字
  - 另有章末小测 6 题、错题本
- 字幕来源：YouTube 自动字幕（全部 `source: auto`），统一格式见 `transcripts/01–05_*.txt`
- 写作者：claude-w8；核对者：codex（`audit/audit_codex_2026-11-27.md`，核对时页面 `audit/page_audited.html`）
- 出处：129 处，链接为视频页，不带时间参数（YouTube `&t=` 未验证），悬停提示拖到对应时间

## 核对与修订

- 判定非「对」的行：2 条（错 1 条 #35，过度绝对 1 条 #32），2 条都已改。
- 实际改动：8 条（2 条表内行 + 6 条【需改】）全部改动；另外 5 条【提示】也都做了改动，其中 2 条部分不改并写了理由。按条数算，共 13 条有改动。
- 「其他发现」：11 条，其中【需改】6 条、【提示】5 条。
- 每条处理结果已追加在报告里。

## 检查

- `check_structure.py page.html --transcripts transcripts`：通过：0 错误，0 警告
- `check_audit.py audit/audit_codex_2026-11-27.md --page audit/page_audited.html --transcripts transcripts`：通过：0 错误，0 警告

## 已知遗留问题

- 第 2 天 43 岁的例子：自动字幕记为 “40 T 43”，正文按 43 岁写，依据是按讲者给的 m、b 验算得 0.569，与讲者说的 0.57 吻合，验算写在补充框里。
- 第 2 天 35 岁的例子：讲者没讲清 0.48 是哪一步的结果，正文没有把它归到某一步，验算放在补充框里。
- 第 3 集讲三个特征时给的系数（字幕 “point zero eight and point two”）听不准，正文没写具体数。
- 第 4 集认尾巴的同学名字听不准（字幕 “chain”），正文写“另一位同学”；认耳朵的同学写作 Shakib，字幕里拼法不一。
- 字幕看不到画面，3 张图都是“依据讲述绘制”，不是幻灯片重画。

## 听写问题（自动字幕，正文已按正确写法或避开）

- 01 1:21 “Kira's” → Keras；“PI torch” → PyTorch。
- 01 2:29 “Titan r-tx”、2:45 “RDX” → Titan RTX。
- 01 2:37 “YouTube Fork” → work；2:45 “chops” → jobs。
- 01 3:11 “III is to work for any video” → 应为 I used to work for Nvidia（结合 02 1:50 “i used to work for nvidia”）。正文只写他在 02 里说过的版本。
- 01 3:18 “Wester was” → 疑为 drivers [?]，正文写“给这些 GPU 写驱动”依据的是“device driver programming team”，不依赖这个词。
- 01 3:25 “using the CPU” → 上下文是 GPU [?]，正文不写这句。
- 02 0:24 “idea adoption” → 疑为 IT adoption [?]，正文写“用软件管业务、有手机 App”，不依赖这个词。
- 02 2:07 讲者说 TPU 是 “tensorflow processing unit”，正文照讲者说法，补充框说明常见全称。
- 02 2:22 “learn a deep learning job” → run。
- 02 4:50 “are not following” → 疑为 now following [?]，正文写“大公司跟进”依据上下文，语气从宽。
- 03 1:37 “having shown us” → having insurance。
- 03 2:40 “dadima” 是印地语“奶奶”，讲者紧接着说 grandmother。
- 03 4:59 “as safe function” → S-shaped function。
- 03 5:06 “Z is Euler's number” → e 是欧拉数。
- 03 7:49 “Sigma function”“the vibe” → sigmoid function、the y。
- 03 9:42 “Milan logistic regression tutorial” → my logistic regression tutorial [?]。
- 03 11:14 “age 40 T 43” → 43 [?]（代入 m、b 验算得 0.57，与讲者结果一致，验算放补充框）。
- 03 11:21 “you want to lottery” 意义不明 [?]，正文不用。
- 03 13:21 三个特征时的系数“point zero eight and point two”听不准 [?]，正文不写具体数，只写“讲者说是凭空编的”。
- 03 15:29 “Iran is deactivated” → neuron is deactivated。
- 04 2:07 等处 “shakib / sakib / saket / sakhib” 是同一人，正文写 Shakib [?]。
- 04 2:24 “saturna”、3:12 “serenade” → Serena。
- 04 3:53 “chain” 认尾巴的同学名字不确定 [?]，正文写“另一位同学”。
- 05 1:03 “paper install keras” → pip install keras。
- 05 1:53 “cnk” → CNTK。

## 使用范围

本页依据 Codebasics 在 YouTube 发布的课程内容改写，版权属原作者，仅供内部学习使用，不对外发布。
