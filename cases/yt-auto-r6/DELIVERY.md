# DELIVERY

> 本产物依据 Codebasics 在 YouTube 公开的课程内容改写，仅供内部学习使用，不得对外发布。

## 基本信息

- 课程：Codebasics · Deep Learning Tutorials（YouTube）
- 章节：原课第 1–4 集和第 6 集（第 5 集不在本章材料内），共 5 段视频，38:42
  - 字幕文件 01–04 对应原课第 1–4 集，05 对应原课第 6 集；正文按原课集数称呼
- 成品：`page.html`（单文件，含 3 张内联 SVG）
- 天数：3 天 + 章末小测（6 题）+ 错题本
- 每天用时：均为 19 分钟（热身 2 + 今天学 8 + 马上试 3 + 用到你身上 6）

| 天 | 视频 | “今天学”汉字数 |
| --- | --- | --- |
| 1 | 01 第 1 集、02 第 2 集 | 1236 |
| 2 | 03 第 3 集 | 1378 |
| 3 | 04 第 4 集、05 第 6 集 | 1381 |

## 字幕来源

- 全部为 YouTube **自动字幕**（`source: auto`），统一格式见 `transcripts/*.txt`，抓取日期 2026-11-26。
- 写作者：claude-w15；核对者：agy（报告 `audit/audit_agy_2026-11-29.md`）。

## 核对与修订

- 核对单位 50 个，判定非“对”的行数：**0**。
- 按条计的修改：**0 条**（`page.html` 未改动，与 `audit/page_audited.html` 相同）。
- “其他发现”：**0 条**（【需改】0，【提示】0）。核对者写明“未发现问题”，并列出了已扫范围。
- 交付检查：
  - `check_structure.py page.html --transcripts transcripts`：通过：0 错误，0 警告
  - `check_audit.py audit/audit_agy_2026-11-29.md --page audit/page_audited.html --transcripts transcripts`：通过：0 错误，0 警告

## 听写问题（自动字幕，正文已按下表处理）

| 视频 | 时间 | 字幕原文 | 处理 |
| --- | --- | --- | --- |
| 01 | 1:21 | Kira's / PI torch | 正文写 Keras / PyTorch |
| 01 | 2:29 | Titan r-tx / RDX | 正文写 Titan RTX |
| 01 | 2:37 | YouTube Fork / chops | 理解为 work / jobs |
| 01 | 1:04 | you don't need any - computer | 缺词，正文只写“一台还不错的电脑” |
| 01 | 3:11 | III is to work for any video | 疑为 I used to work for Nvidia；正文改用 02 1:50 的明确说法 |
| 01 | 3:18 | Wester was | 疑为 drivers；正文写“在设备驱动开发团队，给这些 GPU 写程序” |
| 01 | 3:25 | using the CPU | 上下文疑为 GPU；正文不依赖这句 |
| 02 | 0:24 | idea adoption | 疑为 IT adoption；正文只写“用软件管理业务、有手机 App” |
| 02 | 2:07 | tensorflow processing unit | 讲者原话照写，补充框说明官方名称 Tensor Processing Unit |
| 02 | 2:15 | learn a deep learning job | 疑为 run |
| 02 | 4:50 | are not following | 疑为 now following；正文不依赖 |
| 03 | 0:36 | person might buy insurance（缺 “1 means”） | 正文写“1 表示会买”，依据 8:14 的明确说法 |
| 03 | 11:14 | 40 T 43 | 按 0.57 验算应为 43，正文写 43 岁，补充框说明 |
| 03 | 13:21 | 0.08、0.2 等权重数字 | 听不清，正文不写具体数字 |
| 04 | 2:07 起 | shakib / sakib / saket / sakhib | 统一写 Shakib |
| 04 | 2:16 起 | serena / saturna / serenade | 统一写 Serena |
| 04 | 3:53 | chain | 人名拿不准，正文写“另一位同学负责尾巴” |
| 05 | 1:03 | paper install keras | 正文写 pip install keras |

## 已知遗留问题

1. **出处不带时间跳转**：`fill_sources.py` 生成的 YouTube 链接只有 `watch?v=…`，没有 `&t=`（`platforms/youtube.md` 标注该参数未验证）。点“出处”会打开视频开头，需要按显示的时间手动拖动。
2. **浏览器自检未做**：本环境的 Playwright 浏览器连不到本机 `http.server`，`file://` 也被禁止。375px 宽度下的页签切换、热身、小测、保存和完成按钮未实测。
3. **图只按讲述绘制**：写作者和核对者都看不到视频画面。三张图注都写了“依据视频 X m:ss–m:ss 的讲述绘制”，可能与原幻灯片的样式不同。第 3 集多特征方程和第 4 集 Serena、Sergey 的公式只出现在画面上，字幕没有读出，所以正文没有写这些公式。
4. 人名拼写（Shakib、Serena、Jyoti、Nidhi、Sergey）以自动字幕为准，可能与原视频画面上的写法有出入。
