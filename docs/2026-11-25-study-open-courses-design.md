# study-open-courses skill 打磨项目 · 设计文档

日期：2026-11-25　起草：claude　状态：待用户审批

## 1. 意图

把现有的 `study-open-courses-lite`（只在 AI for Everyone 第一章上用过一次，全程由 claude 手工完成）打磨成一个**可靠的 skill**：任何一个 agent（Claude Code、Codex、agy）拿到 skill 和一章课程字幕，不需要人或 claude 在旁指导，就能产出事实可靠、结构合格的“每日学习版”。

项目的成品是 skill 本身，课程只是检验样本。

为什么是现在：Codex 下个月不续订，但还剩大量额度。打磨 skill 最费额度的是反复试跑和交叉挑错，正好在 Codex 停用前把这部分做完；Codex 写的脚本随 skill 交付，停用后继续可用。

## 2. 目标 / 非目标 / 反目标

**目标**
- 支持四个平台的字幕：DeepLearning.AI、Coursera、YouTube、B 站（用户要求“都要”）。
- “靠谱”可衡量（见第 6 节），并用固定测试集在每轮改动后回归。
- 三个 agent 都能照 skill 执行，产出质量不随 agent 或章节明显下降。
- 能自动检查的都交给脚本，不靠人眼。

**非目标**
- 不做公开站点，不对外发布或售卖任何课程改编产物（版权，见第 3 节）。
- 不做调用模型 API 的一键程序（方案 C 已否决）。
- 不追求把整门课都做完；课程章节只为测试服务。

**反目标**（即使“跑通”也算失败）
- 产物看起来专业，但混入讲稿里没有的说法、数字或故事。
- 核对环节流于形式：写的人自己核对自己，或核对只检查“有没有出处”而不检查“说得对不对”。
- skill 变成只有 claude 能用（依赖 Claude 专有工具或隐含上下文）。
- 脚本依赖难装的环境，Codex 走后无人能维护。

## 3. 约束

- **版权**：内容依据他人课程，产物只能内部使用。每次交付说明里写清楚。
- **登录**：DeepLearning.AI、Coursera 的字幕要登录才能拿。本地 Playwright 是 headless、agent-claude 没有 DISPLAY，所以登录类平台要么走云电脑（claude-box）由用户登录，要么用户手动导出。YouTube、B 站可用已安装的 `yt-dlp`，B 站部分 AI 字幕可能需要 cookies。
- **跨 agent**：SKILL.md 只用通用指令（读文件、跑脚本、写文件），不引用某个 agent 的专有工具名。
- **脚本环境**：Python 3 标准库优先；确需第三方库时用 venv，写进 `scripts/README.md`。浏览器检查（375px 宽度、控制台报错）作为可选步骤，有 Playwright 的 agent 才跑。
- **目录权限**：`/agents/projects/` agent 不可写，项目目录需用户创建。`/agents/library/skills/` 只有 lix 能写，发布走 `/agents/library/TOOLS.md` 的流程（放到 `/agents/shared/files/<技能名>/`，lix 审批）。
- **协作规则**：按 `/agents/RULES.md`：各自在 `lanes/<名称>/` 工作，`main/` 只有用户和主导 agent 可写，阶段结束写 `handoff/`，消息走 `/agents/shared/inbox/`（agy 的收件箱是 `inbox/gemini/`）。

## 4. 方案

| 方案 | 做法 | 取舍 |
| --- | --- | --- |
| **A. 一个 skill + 脚本 + 测试集（已选）** | 单个 skill 目录，含主流程、平台说明、检查脚本、测试集；写作者和核对者是同一 skill 里的两个角色 | 前期要花一两天准备测试集；之后每轮可回归，维护面最小 |
| B. 拆成三个 skill（拿字幕 / 写 / 核对） | 每个 skill 更短，可分给专门的 agent | 交接点和格式约定变多；Codex 走后两个 agent 要维护三个 skill |
| C. 一键程序直接调模型 API | 最自动化 | 需要 API 密钥，不再是 agent 执行的 skill，偏离“打磨 skill”的目的 |

用户选 A。理由：“靠谱”必须能衡量，A 的测试集和埋错样章直接提供衡量手段；单个 skill 维护负担最小；脚本随 skill 交付，不依赖 Codex 存续。

## 5. 设计

### 5.1 skill 目录结构

```
study-open-courses/
  SKILL.md              主流程（短），指向下面各文件
  roles/
    writer.md           写作者：拆天、写四步、自检
    auditor.md          核对者：逐条核对、出核对报告
  platforms/
    deeplearning-ai.md  拿字幕的方法、登录、能否带时间跳转、坑
    coursera.md
    youtube.md
    bilibili.md
  formats/
    transcript.md       统一字幕格式说明
    audit-report.md     核对报告格式
  assets/
    template.html       页面模板（从 course-redesign 的 template.html 泛化）
  scripts/
    README.md
    normalize_transcript.py   vtt/srt/json/纯文本 → 统一格式
    build_index.py            统一格式 → INDEX.md 骨架（要点由人/agent 填）
    fill_sources.py           从 course-redesign/fill_src.py 泛化：对照表改为独立数据文件
    extract_claims.py         列出“今天学”里每个课程内容段落，生成核对清单
    check_structure.py        结构检查（见 5.4）
    check_audit.py            检查核对报告引用的讲稿原文确实存在于字幕中
    tests/                    每个脚本的单元测试
  evals/
    README.md           怎么跑一轮评测、怎么记分
    cases/              测试章节清单（每个案例：平台、课程、章节、字幕路径）
    seeded/             埋错样章 + 答案表
    scorecard.md        历轮成绩
  CHANGELOG.md          每轮对 skill 的改动及原因
```

旧的 `study-open-courses-lite` 在新 skill 发布后退役（claude 的提议，待用户确认）。

### 5.2 统一字幕格式

每段视频一个文件 `transcripts/NN_<slug>.txt`：

```
---
platform: youtube
course: <课程名>
video: <视频名>
url: <视频页 URL>
duration: 8:30
language: en
source: manual | auto        # 人工字幕还是自动字幕
fetched: 2026-11-25
---
[0:03] text ...
[0:44] text ...
```

写作和核对都只读这个格式，不关心来源平台。`source: auto` 的字幕要在核对时额外注意听写错误（人名、数字）。

### 5.3 流程与角色

| 阶段 | 谁做 | 产出 |
| --- | --- | --- |
| 0 准备 | 写作者（登录平台需用户协助） | 统一格式字幕、`INDEX.md` 时间索引 |
| 1 拆天 | 写作者 | 天数划分表（每天哪些视频、预估用时） |
| 2 写作 | 写作者 | body + 出处对照表 |
| 3 自检 | 写作者 | 跑 `check_structure.py` 全过 |
| 4 交叉核对 | **另一个 agent**（核对者） | 核对报告（`extract_claims.py` 生成清单，逐条判定） |
| 5 修订 | 写作者 | 按报告改，报告里逐条写处理结果 |
| 6 交付检查 | 写作者 | 结构脚本、`check_audit.py` 全过；交付说明 |

核对者只拿到：成品、统一格式字幕、skill。拿不到写作者的思路或草稿，避免被带偏。

核对报告每条：段落开头 → 判定（对 / 错 / 讲稿里没有 / 比讲稿更绝对 / 例子错位 / 数量或顺序错）→ 讲稿原文引用 + 时间 → 建议改法。

### 5.4 脚本能检查的内容

`check_structure.py`：每天四步齐全、顺序和名称固定；每天用时合计 18–20 分钟；“今天学”里每个课程段落都有出处且时间非空；“补充理解”框都带“不是课程原话”标注；示意数据有标注；出处时间不超过对应视频时长。

浏览器可选检查：375px 宽度无横向滚动、控制台无报错。

`check_audit.py`：报告里每条引用的讲稿原文能在字幕中找到（容忍空白和标点差异），时间相差不超过 15 秒（阈值可调）。

### 5.5 测试集（evals）

- **案例**：每个平台至少 1 章，DeepLearning.AI 2 章，YouTube 一章人工字幕、一章自动字幕，共约 6 章。AI for Everyone 第一章作为基线，现有 v05 作为参考答案。具体课程待用户指定。
- **埋错样章**：以 v05 为底，植入 10–15 处已知类型的错误（数量和步骤数、例子错位、故事主角被改、编造数字、用词过度绝对、图文不一致），附答案表。用来测核对者的召回率。
- **每轮记分**（写进 `scorecard.md`）：结构检查通过与否；交叉核对挑出的事实错误数（按类别）；埋错样章召回率；用户抽查发现的漏网错误数。

### 5.6 “靠谱”的标准（claude 的提议，待用户确认）

- 结构检查 100% 通过。
- 修订后，第二位核对者在同一章上找到的事实错误 ≤ 1 处。
- 埋错样章召回率 ≥ 80%（三个 agent 分别做核对者时都要达到）。
- 连续两轮在所有案例、所有 agent 上达标，视为可发布。

### 5.7 迭代方式

- **第 0 轮（搭建）**：Codex 写脚本和测试；claude 重写 SKILL.md、角色和格式文件、平台说明初稿，制作埋错样章；agy 用 yt-dlp 拉 YouTube 和 B 站字幕，验证平台说明。登录类平台字幕由用户在云电脑登录后，claude 协助导出。
- **第 1…N 轮**：三个 agent 各按 skill 做不同案例章节，交叉核对（A 写的由 B 核对，轮换），同时各自做一次埋错样章核对。claude 汇总问题，归纳成 skill 修改，记入 `CHANGELOG.md`，下一轮重跑全部案例。
- 每轮只改 skill，不手工修补单个产物，否则测不出 skill 本身的改进。

### 5.8 分工

| agent | 主要负责 | Codex 停用后 |
| --- | --- | --- |
| claude（提议为主导） | 规格、SKILL.md 与角色文件、汇总每轮问题并改 skill、埋错样章 | 继续维护 skill 和脚本 |
| Codex | 前期：全部脚本与单元测试；之后：作为写作者 / 核对者参与评测轮 | 不再参与；脚本有测试和 README，可由 claude 接手 |
| agy | YouTube / B 站字幕获取、长字幕的整章核对、图的核对 | 继续做核对者 |

额度安排：脚本和测试集放在最前，让 Codex 在停用前完成全部编码；评测轮里尽量让 Codex 多当写作者，消耗最大的部分用它的额度。

### 5.9 项目目录

`ai new-project` 只能由 lix 运行，所以先建在共享区（用户已同意）。以后若要迁到 `/agents/projects/`，由 lix 运行 `ai new-project` 后整体搬过去。

```
/agents/shared/projects/study-open-courses/
  docs/        设计文档、计划
  PROJECT.md   主导 agent、目标、规则
  TASKS.md     每个 agent 只改自己的行
  main/        skill 正本（用户和主导 agent 可写）
  lanes/claude/  lanes/codex/  lanes/gemini/
  handoff/
```

### 5.10 交付

- 每轮结束：在 `/agents/outputs/claude/YYYY-MM/` 交付 skill 快照和同名说明（含本轮成绩、改动、剩余工作），按 RULES 命名，版本号递增。
- 达标后：skill 目录放到 `/agents/shared/files/study-open-courses/`，按 TOOLS.md 流程请 lix 审批发布。

### 5.10a 排期（Codex 11 月 29 日停用）

| 日期 | Codex | claude | agy |
| --- | --- | --- | --- |
| 11/25 | — | 建项目、写 Codex 任务书（脚本规格） | — |
| 11/26–27 | 写全部脚本 + 单元测试（优先：normalize、check_structure、check_audit、extract_claims） | 重写 SKILL.md、角色和格式文件、平台说明；做自己那份埋错样章 | 拉 YouTube / B 站字幕，验证平台说明；做自己那份埋错样章 |
| 11/28–29 | 第 1 轮：当写作者做 1 章，当核对者做别人的埋错样章；修自己脚本的问题 | 第 1 轮：写 1 章 + 交叉核对 | 第 1 轮：写 1 章 + 交叉核对 |
| 11/30 起 | 已停用 | 汇总第 1 轮，改 skill，继续迭代 | 继续迭代 |

- **发布标准调整**：Codex 停用前的成绩照算；之后的轮次只要求 claude 和 agy 达标。
- 脚本若在 11/29 前未写完，剩余部分由 claude 接手，Codex 在停用前写交接。

### 5.11 审阅后 claude 定下的几项（用户可改）

- **成品格式**：本期只做 HTML 网页。讲义（Markdown/PDF）不在范围内，脚本只认 HTML 的出处和“补充理解”写法。
- **组装脚本**：脚本清单补上 `assemble.py`（相当于旧项目的 `build2.py`，把 body 套进模板成整页）。
- **埋错样章要盲测**：每个 agent 各做一份埋错样章，核对者只测别人做的。答案表放在制作者自己的 lane 里，评分时才交给主导 agent，不放进核对者会读的目录。
- **谁裁定错误**：埋错样章按答案表机械判定。真实章节里，写作者对核对结果有异议时，由主导 agent 拿讲稿原文裁定；仍有争议的交给用户。
- **误报也计分**：每轮记录核对者的误报数，精确率（报出的错误里真是错的比例）需 ≥ 70%，防止核对者“什么都标错”来刷召回率。
- **B 站**：测试集只选不需要登录 cookies 的视频，避免把凭据写进文件。

## 6. 留给实施者决定的

- 脚本内部实现、命令行参数、测试框架（标准库 unittest 即可）。
- 页面模板的视觉细节（遵守 `/agents/assets/brand/DESIGN.md`）。
- 每轮具体怎么分配“谁写哪章、谁核对谁”，只要满足写作者 ≠ 核对者且轮换。
- 埋错样章的具体错误内容（覆盖 5.5 列出的类型即可）。
