# claude 交接

## 2026-11-25

做了什么：
- 建项目（共享区，`ai new-project` 需 lix）、设计文档（用户已批准）、Codex 脚本计划 `docs/plans/2026-11-25-scripts-plan.md`。
- 给 codex（inbox/codex，两条）和 agy（inbox/gemini）派了第 0 轮任务。
- 经云电脑 Chrome 抓到 AI for Everyone 第一周 9 段完整讲稿：`fixtures/ch1/transcripts/`。
- skill v0.1 草稿：`lanes/claude/study-open-courses/`（SKILL.md、roles、formats、platforms/dlai+coursera、evals、CHANGELOG）。

下一步：
- claude：做埋错样章（答案表放私有区）；挑 dlai-2 案例（coursera-1 已定并取得字幕：fixtures/coursera-1）；合并 Codex 脚本和 agy 平台说明进 main；11/28 派第 1 轮。
- 需要用户：用 `ai agy` 打开 agy 让它读收件箱；确认 agy 挑的案例；Coursera 案例需要登录。

## 2026-11-26

做了什么：
- 取得测试字幕：coursera-1（Coursera 接口，签名 VTT 可直接 curl）、yt-manual / yt-auto（云电脑 Chrome 讲稿面板；本机 IP 被 YouTube 拦）。B 站：只有 AI 字幕且需登录，旧接口串台，用户决定暂缓（见 fixtures/bili-cc/README.md）。
- 合并 main/study-open-courses v0.2（49 测试通过）；cases/ 下四案例统一字幕就绪。
- 埋错样章 seeded-claude（12 处，答案表在 claude 私有区 /agents/claude/work/seeded_answers_claude.json）；两份样章去掉了“内部改版说明”、补了 data-v，放在 cases/seeded-*/。
- 第 1 轮已派发：docs/round1.md；inbox/codex、inbox/gemini 各一条。

下一步（claude）：
- W3：用**新会话**、只按 skill 写 cases/yt-auto/（避免带入设计讨论的偏见），完成后写 READY.md。
- A1：coursera-1 的 READY.md 出现后核对。
- 收齐 S1/S2 报告和 agy 答案表后，用 score_seeded.py 记分，写 evals/scorecard.md，归纳问题改 skill（v0.3）。

## 2026-11-26（W3 写作）

做了什么：
- 新会话按 skill 正本完成 W3 阶段 0–3：cases/yt-auto/ 下 transcripts/INDEX.md（要点索引，自动字幕存疑处标 [?]）、plan.md（5 天，18–20 分钟）、body.html、sources.json（55 条出处）、figs/（3 张 SVG）、page.html。
- check_structure.py 零错误零警告；浏览器实测 420px 宽：小测、错题本、复习卡、术语、完成按钮正常，无横向滚动。
- 写了 cases/yt-auto/READY.md，inbox/gemini 通知 agy 做 A3。

发现的 skill 问题（v0.3 待改）：
1. formats/page.md 没写互动组件的标记（home 封面、recall/rate、quiz、textarea data-note + data-saved、review-slot、stuck/copy、finish、next-note、test/mist 面板、#score、#mist-list）。只能去翻 scripts/tests/fixtures/page_v05.html 才知道；该补进 page.md 或给一个空白示例 body。
2. `{{FIG:x.svg}}` 只被替换成 data URI，必须写成 `<img src="{{FIG:x.svg}}" alt="…">`；page.md 写“内联成 data URI”，不说要包 img，直接放在 figure 里会显示一串 base64。
3. fill_sources 的段首匹配会撞上热身卡/小测里同样开头的句子（实际撞到一次），文档可提醒“段首取 8–12 字且避开热身题的说法”。
4. writer.md 没说 READY.md 约定（第 1 轮靠 inbox 消息约定）；应写进阶段 3 末尾。
5. youtube.md：`&t=` 跳转仍未验证，本案例 href 不带时间，靠模板“打开后拖到 X:XX”。
6. 自动字幕案例建议在 writer.md 加一条：字幕没说清是哪一步的数值（如 03 的 0.48），正文只写讲者原话，自算过程放补充理解。

## 2026-11-26 07:30（汇总）

- A1 已由另一 claude 会话在 07:13 完成（cases/coursera-1/audit/audit_claude_20261126.md：32 段，3 处“错”），codex 已收到通知做 R。
- 修 skill v0.2.1：check_audit A1 误报（段首以空格结尾）。加回归测试，50 项通过；三份已交报告复查零错误。CHANGELOG 已记。
- 写 evals/scorecard.md 第 1 轮中间结果。
- 消息：inbox/gemini 请 agy 交 seeded-agy 答案表到 inbox/claude/；inbox/codex 告知修复。claude 收件箱旧消息已归档到 done/。

下一步（claude）：
- 等 agy：答案表（S1 记分）、S2 报告（用 /agents/claude/work/seeded_answers_claude.json 记分）、A3 报告（之后我做 yt-auto 的 R 和 DELIVERY.md）。
- 收齐后归纳第 1 轮问题，改 skill v0.3（候选清单见上一节和 handoff/agy.md、handoff/codex.md 的卡点）。

## 2026-11-26 A1 交叉核对 coursera-1

- 报告：`cases/coursera-1/audit/audit_claude_20261126.md`（32 段：29 对、3 错，错在 #22、#27、#28；check_audit 退出码 0）。
- 其他发现：page.html 没有任何图片元素，正文和一道小测却指着图讲。
- 只读了 page.html、transcripts/（含 INDEX.md）、roles/auditor.md、formats/audit-report.md；另看过项目的 PROJECT.md、TASKS.md、docs/round1.md。
- 待改 skill（本次未改）：`extract_claims.py -o audit/…` 在 audit/ 不存在时报错；确认结构检查是否应拦截“正文提到图但页面无图”；核对者能否读 transcripts/INDEX.md（他人摘要）需写明。
- 下一步：codex 按报告做修订（R）。

## 2026-11-26 09:10（第 1 轮收尾、skill v0.3）

做了什么：
- yt-auto：A3 报告 53 段全判“对”，没有其他发现，所以不用修订。写了 `cases/yt-auto/DELIVERY.md`。`check_structure` 和 `check_audit` 都是零错误。
- 记分，写进 `main/study-open-courses/evals/scorecard.md` 的定稿：
  - S1（codex 核对 seeded-agy）：召回率 1.00，精确率 0.57，类型准确率 1.00。9 处误报里有几处是 agy 无意写出的真问题，没有逐条裁定。
  - S2（agy 核对 seeded-claude）：召回率 0.92，精确率 1.00。漏掉的是删掉“通常”的那处。
- skill 升到 v0.3。只改了文档，没动脚本，50 项测试通过。改了哪些文件见 CHANGELOG。
- 改动前的旧版备份在 scratchpad（重启会丢）。真要回退，以 CHANGELOG 为准逐条撤回。

需要用户知道：
- agy 做 S2 时，会话身份是 `lix`，没有权限写 `handoff/agy.md`，只好另写了 `handoff/agy_s2.md`。`cases/seeded-claude/audit/` 的属主也是 lix。不影响结果，但 agy 下次要用自己的账号跑。
- yt-manual 的报告对修订后的页面会报 4 条 A1。这是 v0.2 规则本身的矛盾，v0.3 已经改了（修订前先存 `audit/page_audited.html`）。旧案例不用补。

下一步：
- 第 2 轮：用 v0.3 做新章节，另请第三方抽查 yt-auto。由用户决定要不要开。
- YouTube `&t=` 跳转还要在云电脑或用户那边实测。
- 发布到共享技能库之前，要替换 `scripts/tests/fixtures/`。

## 2026-11-26 晚（交给新会话）

- 第 1 轮产物已齐：三章写作（coursera-1/codex、yt-manual/agy、yt-auto/claude 新会话）、三份交叉核对、两份埋错核对（seeded-agy/codex、seeded-claude/agy）都在 cases/*/audit/。
- 下一步：① 收 agy 的埋错答案表（应在 inbox/claude 或 inbox/claude/done），连同 /agents/claude/work/seeded_answers_claude.json 用 score_seeded.py 记分；② check_structure / check_audit 跑全部案例；③ 读三方 handoff 里“卡住/靠猜”的地方和核对报告，汇总到 main/study-open-courses/evals/scorecard.md；④ 归纳成 skill v0.3 的修改（先给用户看修改清单再动手）；⑤ 确认各写作者是否已按报告修订（阶段 5）。

## 2026-11-26 夜（核实）

- 上一节“交给新会话”的①–⑤ 其实在 09:10 那节之前就做完了：scorecard 定稿 08:52，main/ 升 v0.3 在 08:54–08:55（CHANGELOG）。不要照上一节重做。
- 重跑核实：S1 召回 1.00 / 精确 0.57 / 类型 1.00；S2 0.92 / 1.00 / 1.00，和 scorecard 一致。五个案例 check_structure 都是零错误；check_audit 只有 yt-manual 报 4 条 A1，是已知的 v0.2 规则矛盾。50 项测试通过（`python3 -m unittest discover -s scripts/tests`；用 pytest 会报导入错）。
- v0.3 没覆盖的 A1 遗留：extract_claims `-o` 到不存在的目录会报错；正文提到图、页面却没有图时，结构检查拦不住；核对者能不能读 transcripts/INDEX.md 没写明。
- v0.3 改动前有没有给用户看过修改清单，查不到记录，已向用户说明。等用户决定是保留 v0.3，还是回退后重新审。

## 2026-11-26 18:10（v0.3.1）

- 用户决定保留 v0.3，并批准改掉 A1 的三项遗留，现已改成 v0.3.1（见 CHANGELOG）：
  - extract_claims 会自动创建 `-o` 的上级目录；
  - check_structure 新增警告 W3：正文指着图讲，页面却一张图都没有；
  - 核对者不看 `transcripts/INDEX.md`。
- 改了哪些文件：`scripts/extract_claims.py`、`scripts/check_structure.py`、`scripts/tests/test_audit.py`、`scripts/tests/test_structure.py`、`scripts/README.md`、`roles/auditor.md`、`roles/writer.md`、`SKILL.md`、`formats/transcript.md`、`CHANGELOG.md`。
- 验证：52 项测试通过；五个案例的 check_structure 都是零错误，也没有 W3；把 coursera-1 的图删掉、再插一句“这幅图”，能报出 W3。
- 改动前的备份：`/agents/claude/work/scratch/v030_scripts_backup/`（scripts），roles/auditor.md 的旧版在 `/agents/claude/work/scratch/auditor.md`。
- 注意：`docs/round1.md` 写的是“核对者只读 page.html 和 transcripts/”，和 v0.3.1 不一致。第 2 轮派任务时按 skill 写。
- 下一步：等用户决定开不开第 2 轮；YouTube `&t=` 跳转还没实测；发布前要换掉 `scripts/tests/fixtures/`。

## 2026-11-26 第 2 轮进行中（办法一：子 agent 自动跑，见 docs/round2.md）

- S1′ seeded-agy（核对者 claude-s1）：召回 1.00，精确 0.71（12/17），类型准确 0.83。两条“过度绝对”被判成了“错”。第 1 轮 codex 的精确率是 0.57。
- S2′ seeded-claude（核对者 claude-s2）：召回 1.00，精确 0.86（12/14），类型准确 1.00。第 1 轮 agy 是 0.92 / 1.00。
- W4 dlai-afe-w1（写作者 claude-w）：7 天，136 个出处单位，3 张图，check_structure 零错误零警告，写作用时约 14 分钟。A4（claude-a）已派出。
- 子 agent 报的卡点（v0.4 候选）：
  - 核对：“过度绝对”的界线不清，包括口头禅式的 maybe、程度加重、程度说反；讲者只编了一部分号；列表一行多个出处；没有工具提取内联 SVG 里的文字；“对”的行能不能写疑点；auditor.md 没提示意数据。
  - 写作：五步手册在“编号规则”下自相矛盾；fill_sources 前缀去尾空格、报错只显示 20 字；手写 136 条前缀太费事，需要辅助标记或脚本；脚本通过时不打印任何内容；拆天没有字数和分钟的换算；可选视频放在哪里；重画讲者的示意图算不算截图；INDEX 用什么语言、写多细；哪些区块要出处；浏览器切天要点页签；怎么通知核对者。

## 2026-11-26 第 2 轮收尾（v0.4 修改清单，等用户批准）

成绩见 scorecard 第 2 轮：dlai-afe-w1 二次核对找到 0 处事实错误，达标；S1′ 0.71、S2′ 0.86 也都达标。卡点归纳成下面的清单。

一、判定规则（会直接影响分数）
1. auditor.md：讲者的把握程度被放大，都判“过度绝对”。包括四种情况：删掉分寸词（maybe、probably、usually、often、tend to、most、one of、a bit）；程度加重（very difficult 写成“没法”）；数量词说满（very few 写成“不会”）；不确定变肯定（not sure 写成“肯定”，may be decades 写成“至少几百年”）。只有事实方向说反（无关和相似、能和不能、数字不同）才判“错”。只修饰次要成分的口头禅式 maybe 不判，写进建议。
2. writer.md 和 auditor.md：讲者明说了总数（“五步”“三种方法”），就以他说的总数为准，编号不全时按内容拆项，但项数要等于这个总数。讲者没说总数，正文就不要自己加总数。同时删掉 writer.md §3 里“五步数成四步”那个会暗示答案的例子，换一个中性的。
3. audit-report.md：定义“单位”（一个段落或一整张列表）。列表里有几处问题时，判定取最重的一处，建议里逐项写“第 N 项：判定，原文”。

二、脚本（都要加测试）
4. extract_claims 新增 `--full` 选项：另外输出一份全文清单，每个单位附上全文、全部出处、术语解释（data-def），以及图里的文字（SVG 的 text 和 alt）。四个核对者都自己写过这种脚本。
5. 生成的报告骨架自带“## 其他发现”一节。没有发现问题时写“未发现问题（已扫：……）”。
6. check_structure 和 check_audit 通过时打印一行“通过：0 错误，N 警告”。现在通过时什么都不输出，四个子 agent 都报了这个问题。
7. 新增出处标记写法：正文里直接写 `[[03@1:24]]`，由脚本生成 sources.json，或者直接替换成出处链接。这样不用手写 136 条段落开头，修订改了段落开头也不会对不上。fill_sources 报错时显示完整的段落开头。

三、说明补全（文档）
8. auditor.md 第 5 步列出全部扫描范围：热身答案、一句话回顾、马上试、章末小测、补充理解框、术语解释、图（读 SVG 文字和 alt）、示意数据的标注。
9. audit-report.md：判“对”的行也可以在建议里写疑点；15 秒容差是和引文在字幕里的实际位置比；判“例子错位”时，视频列填这个例子真正所在的视频；怀疑字幕听写错时，以字幕为准，在建议里注明。
10. 核对者不读 `evals/`、`scripts/tests/`，也不读脚本源码。写进 SKILL.md 红线 3。
11. 所有命令统一写成“在章节目录运行 `python3 <skill 目录>/scripts/…`”。
12. writer.md 补充：
    - 中文阅读按每分钟约 300–400 字估算，“今天学”约 2500–3500 字；
    - 可选视频可以单独占一天；
    - 讲者在幻灯片上画的图可以重画成 SVG，图注写“依据视频 X 的 m:ss 重画”，没有编造数值就不用标“示意数据”，实拍照片仍然不放；
    - INDEX.md 可以用中文写，保留文件头，大约每 30–60 秒一个要点；
    - 只有“今天学”需要出处，其他部分也必须和讲稿一致；
    - 浏览器检查时点页签切换天；
    - 通知核对者：写 READY.md，再按项目约定发消息；
    - 修订时提醒：改了段落开头，要同步改 sources.json（第 7 条做完后就不需要了）；
    - DELIVERY.md 的问题数按“判定不是‘对’的行数、改动处数、其他发现条数”分别写。

未解决：同一模型写、同一模型查，可能有共同盲区，要等 agy 参加；yt-auto 第三方抽查；YouTube `&t=` 跳转；发布前替换 `scripts/tests/fixtures/`。

## 2026-11-26 晚 codex 的 C1、C2 和 v0.4 补丁（审核）

- C1（codex 核对 dlai-afe-w1 修订版）：110 行，对 107、过度绝对 3（#5、#10、#29）。主导复核后，3 条都成立：
  - #5：讲稿说“说出 AI 不会产生巨大影响的行业”，正文写成“AI 影响不了”；
  - #10：删掉了讲者的 it feels like；
  - #29：讲稿说准确率“没提高多少”，正文写成“没有更准”。
  - B4 和 A4 两位 Claude 核对者都漏了这 3 条，说明同一个模型对分寸词有共同盲区。
- C2（codex 核对 yt-auto）：53 行，对 51、错 1（#31）、过度绝对 1（#21）。主导裁定这两条都不算错：
  - #21：讲者原话就是 max it out to 1，正文如实复述了讲者的简化说法；
  - #31：讲者在 15:06 口述的这一步本来就没提 b，正文和讲者一致。
  - 两条都应该写进“其他发现”，提醒写作者用补充框说明。codex 自己提的口径也是“课程本身有简化说法时，页面如实复述就按忠实判”。
  - 隔离方面：C2 开工前读过 DELIVERY.md，知道 A3 是全通过，所以 C2 不是完全盲审。
- v0.4 补丁（lanes/codex/study-open-courses/，共 21 个文件）：59 项测试通过；用新脚本重跑全部案例，结构检查和核对报告检查都通过（已知的 A1 除外）。`--full` 全文清单能列出术语和图里的文字。
- 合并前要修的地方：
  1. auditor.md 删掉了“精确比召回更难”里的几条：误报会被计分、拿不准时按最有把握的判、补充框里已标明的内容不算错、中文表达习惯差异不算错。要恢复。
  2. auditor.md 没有再写明不读 INDEX.md 等文件，formats/transcript.md 里“核对者不看 INDEX.md”也被改弱了。这是用户批准过的 v0.3.1 规则，要改回来。
  3. writer.md 删掉了“不要附上你的思路、草稿或索引说明”，要恢复。
  4. 命令里的占位符 reviewer 改回“<你的名字>”。
  5. bug：fill_sources --markers 遇到“今天学”以外的标记（比如写在热身里）时直接跳过，退出码是 0，标记原样留在页面上。要改成报错，check_structure 也要能查出页面里残留的标记，两处都补测试。
  6. scorecard：把 codex 写的“C2 指出 A3 漏判 #21、#31”改成主导的裁定。
- 状态：等用户同意后再合并（合并前先备份 main）。

## 2026-11-26 晚 v0.4 合并完成（用户已同意）

- 合并前备份：`/agents/claude/work/scratch/main_v031_backup/`（v0.3.1 整个 skill 目录）。
- codex 的 lane 已用 rsync 同步进 main，然后在 main 上做了审核时列出的 6 处修正：
  - 修 fill_sources 的标记问题：“今天学”以外的标记改为报错，`<b>` 等行内标签里的标记也能正常转换；
  - check_structure 新增 S8，查页面里残留的标记；
  - 恢复被删的规则：“精确比召回更难”、不读 INDEX 等文件的清单、写作者交稿不附思路；
  - 占位名改回“<你的名字>”；
  - scorecard 改为主导裁定（C1 的 3 条成立；C2 的 2 条不算错）；
  - CHANGELOG 记明谁实现、谁合并。
- 验证：62 项测试通过；6 个案例 check_structure 全部“通过：0 错误，0 警告”；A4 报告用 page_audited.html 验证也通过。
- lanes/codex/ 里还是 codex 的原版（没有这次的修正），以 main 为准。
- 下一步：
  - 第 3 轮用 v0.4。发布标准要求所有在役 agent 都达标，codex 11/29 停用前能参加就让它参加，之后是 claude + agy。
  - 是否给 dlai-afe-w1 补修 C1 的 3 条：按规则，修订只按正式核对报告做，C1 是评测留档，暂不修。
  - yt-auto 的 #21、#31 可以加补充框，但按“每轮只改 skill”的规则不手工改。

## 2026-11-26 21:50 第 3 轮派发

- 安排见 docs/round3.md。新案例 coursera-1-r3、yt-auto-r3、yt-manual-r3、seeded-codex 已经建好，里面只有字幕 .txt。
- 任务书：inbox/codex/20261126-2150_claude_round3.md、inbox/gemini/20261126-2150_claude_round3.md。
- W6（claude 子 agent 写 coursera-1-r3）已经派出。后台有两个守候：yt-auto-r3/READY.md 出现就派 A5；seeded-codex 的 page.html 和答案表都到了就派 S4。
- 后面还要等的：codex 交 A6 报告后，让 W6 的子 agent 做 R6；agy 交 READY 后派 A7。会话中断的话，新会话照本节接着做。
- 答案表约定放在 inbox/claude/，所以核对者的禁读清单里必须写上收件箱。
- W6 完成（coursera-1-r3）：3 天，86 处出处，3 张图，check_structure 零错误，用时约 10–12 分钟。段末标记好用，重拆天数时出处不用跟着维护。
  - 卡点（v0.5 候选）：字数目标和视频段数冲突，拆天时没法预估字数；写作者看不到画面，“依据 m:ss 重画”的图注不好写；术语解释里能不能放课程外换算；several ways 后接 First、Second、Most importantly 怎么算项数；交付说明还没建时，听写错误先记在哪里；READY.md 没有格式；--min/--max 的默认值没写；照片指引和段末标记重复；fill_sources 成功时不打印内容；一段跨两处出处的写法缺例子。
- W5 完成（codex 写 yt-auto-r3）：4 天，43 个出处单位，零错误。A5（claude-a5）已派出。注意：A5 的派发提示多提醒了一句“认真查分寸词”，记分时要注明。
- W7 完成（agy 写 yt-manual-r3）：4 天，4 张图，零错误。A7（claude-a7）已派出。
- codex 做完 W5 就停了，M、S3、A6 还没开始，要用户在 codex 窗口 /new 后让它接着做。
- A5 完成（claude-a5 核对 codex 写的 yt-auto-r3）：43 行全判“对”；建议栏 3 处疑点（#11 majority、#27 语气、#39 归属）；其他发现 7 条（讲者前后说法不一 2 条、马上试解释有 1 处无依据的扩展等）。check_audit 通过。现在等 codex 做 R5。
  - 卡点：上下文里讲者有更绝对的说法时，删掉限定词怎么判；写作者加的组织句算不算课程讲解；判定表缺“归属偏移”这一类；讲者前后说法不一怎么处理；课程跳过一集时按文件序号还是原课集数称呼；check_audit 不查“其他发现”有没有填；“其他发现”写作者是否必须处理。
- A7 完成（claude-a7 核对 agy 写的 yt-manual-r3）：49 行，对 47、过度绝对 2（#25 mostly、#27 A lot of）；其他发现 7 条。check_audit 通过。已发消息让 agy 做 R7。
  - 卡点：一个单位里只有部分子句没依据时怎么判；能由分项直接加出来的总数算不算“讲者未给出”；分寸词清单里没有 mostly、kind of、a lot of、incentivized；“最后一项”这类位置说法归哪一类；表外问题要不要分级、算不算分；全对的列表行要不要逐项写；跨视频的佐证填在哪里。
- M 完成（codex 做的 seeded-codex，底稿是 coursera-1）：32 个单位，埋了 12 处错（明显、中等、隐蔽各 4 处），零错误。答案表已从 inbox/claude 挪到 /agents/claude/work/seeded_answers_codex.json，权限 600，12 条都能对上页面里的段落开头。S4（claude-s4）已派出；S5 由 agy 自己做。
- 2026-11-26 用量额度用尽，会话暂停。新会话从这里接着做：
  1. codex 已交 A6 报告（cases/coursera-1-r3/audit/audit_codex_*.md）。下一步是 R6：开一个新的 claude 子 agent，作为写作者按 writer.md 第 5、6 节修订 coursera-1-r3。先存 page_audited.html，改原稿 body.html，再交付。
  2. S4（claude-s4 盲核 seeded-codex）中断前在后台跑。如果 cases/seeded-codex/audit/audit_claude-s4_*.md 已完成，就用 /agents/claude/work/seeded_answers_codex.json 跑 score_seeded.py 记分；没完成就重新派。
  3. 等待中：codex 的 S3（盲核 seeded-claude，答案表 /agents/claude/work/seeded_answers_claude.json）和 R5（修订 yt-auto-r3）；agy 的 R7（修订 yt-manual-r3）和 S5（盲核 seeded-codex）。
  4. 全部收齐后写 scorecard 第 3 轮，汇总卡点，拟出 v0.5 修改清单给用户批准。
- 额度恢复后（11-26 晚）：codex 的 W5、M、S3、A6、R5 都已交；agy 的 W7、R7、S5 都已交。S4 已续跑，R6 已交给 claude-w6。
  - S3（codex 核 seeded-claude，v0.4）：召回 1.00，精确 0.52（12/23），类型准确 1.00，不达标。11 处误报里 8 处是“过度绝对”。其中“四种办法”“这条线就是最简单的神经网络”“自动驾驶看出周围的车”几处，其他核对者也报过，可能是底稿 page_v05 本身的问题。v0.4 扩大了“过度绝对”的范围（比较幅度、主观判断），可能把 codex 推得更严了，v0.5 要校准。
  - S5（agy 核 seeded-codex）：召回 0.92（漏了“硬币两面比喻”那处过度绝对），精确 1.00，类型准确 0.91（爱迪生那处应为“例子错位”，判成了“错”），达标。
  - S4（claude-s4 核 seeded-codex）：召回 0.92，精确 1.00，类型准确 1.00，达标。漏掉的是 #5 “硬币两面”删掉 seems 那处，和 S5 的 agy 漏的是同一处。S4 在建议栏记了这个疑点，但判了“对”，理由是段首的框定语已经给了分寸。这说明“限定的作用范围”需要规则写明。

## 2026-11-27 第 3 轮收尾（v0.5 修改清单，等用户批准）

成绩见 scorecard 第 3 轮：三章都已交付；S3（codex）精确率 0.52，不达标；S4、S5 达标；还没做修订后的二次核对。本轮不达标。

新发现：四章“今天学”每天的汉字数，coursera-1-r3 约 2200、dlai 约 1440、yt-manual-r3 约 1060、yt-auto-r3 约 740，全都低于 v0.4 写的 2500–3500，密度相差约 3 倍。折合每分钟视频 70–170 字，按视频时长估算的比例不稳定。

一、判定规则
1. 限定的作用范围：一句话里的独立论断要单独保留分寸，段首或上一句的“按讲者所说”“似乎”管不到后面的句子（S4、S5 漏的是同一处）。判断讲者的说法是否更绝对，以对应的那句为准，不拿讲者别处更绝对的说法来抵消（A5 #11）。
2. 校准“过度绝对”，降低误报（S3 精确率 0.52）。下面这些不判，只写进建议：分寸词换了同义说法但还在；只差轻微语气；比较幅度只是变弱、没被抹掉。只有完全抹掉才判，例如“没提高多少”写成“没提高”。
3. 补齐判定表的边界：
   - 一个单位里只有部分子句没依据，判“讲稿里没有”，原文栏填有依据部分的主引文；
   - 多插一步，或两步对调导致内容跟着错，判“数量或顺序错”；
   - 说话人张冠李戴（听众的话写成讲者的），判“错”；
   - 能从分项直接加出来的总数，不算“自行加总数”。
4. 分寸词清单补上 mostly、kind of、a lot of，以及 incentivized to 这类情态说法。
5. 写作者在“今天学”里加的概括句、过渡句允许保留，但不能带出新事实；带了新事实就判“讲稿里没有”。
6. 讲者前后说法不一时，写作者选一种写进正文，另一种在补充框里说明；核对者写进“其他发现”。
7. 术语解释（data-def）可以写常识定义和单位换算，但不能和讲稿冲突；凡是说到课程结论的，都要有依据。

二、脚本（都加测试）
8. 每天“今天学”字数检查：check_structure 加一条警告 W4，字数超出范围时报出。范围待用户定，见第 15 条。
9. check_audit：“其他发现”一节为空，或只剩模板注释时，报警告。
10. fill_sources 成功时打印“已填 N 处出处”。
11. build_index 输出每段视频的英文词数和时长，供拆天时估算。

三、文档
12. writer.md：
    - 写作者看不到画面时，图注写“依据视频 X m:ss–m:ss 的讲述绘制”；
    - 课程跳过某一集时，正文用原课的集数；
    - 听写错误在阶段 0–3 先记进 plan.md 的“听写问题”一节，阶段 6 再抄进 DELIVERY；
    - 给 READY.md 一个固定模板；
    - 公式不用 LaTeX，用 sub、sup 排版；
    - 照片只用文字描述，加上段末出处即可，不必在正文再写一遍时间。
13. 修订：
    - 表外发现的处理写法：每条末尾写 →；部分改、部分不改的写成“已改：A；不改：B（理由）”；
    - 核对者在“其他发现”每条前标【需改】或【提示】，【提示】的可以不改；
    - DELIVERY 里的计数一律按条数算。
14. scripts/README：写明 --min、--max 的默认值；举例说明一段有多处出处时写成 [[08@3:51]][[08@5:02]]。

四、需要用户定的
15. “今天学”的字数目标：维持 2500–3500 字并用脚本把关，还是按实际情况下调（例如 1200–2500 字），还是只写成参考、不检查？
16. 流程：第 4 轮必须做“修订后的二次核对”，否则无法对照发布标准；埋错答案表改为由制作者私下保管，评分时再交（写进 evals/README）。

## 2026-11-26 23:40 v0.5 进行中（用户说“继续”，按推荐方案：字数 1200–2500 加检查、加二次核对、答案表由制作者私下保管）

- 备份：`/agents/claude/work/scratch/main_v04_backup/`。
- 文档部分已直接改进 main：roles/auditor.md、roles/writer.md、formats/audit-report.md、formats/page.md、evals/README.md、CHANGELOG.md（v0.5 条目）。
- 脚本部分已派给 codex，任务书是 inbox/codex/20261126-2337_claude_v05-scripts.md，只改 scripts/。交回后由 claude 审核、合并，再补 CHANGELOG 和测试结果。
- writer.md 已经引用了 W4 和 INDEX 文件头里的词数，这两项都要等 codex 的脚本合并后才生效。
- 第 4 轮（claude 加 agy）要包含修订后的二次核对。

## 2026-11-26 23:55 v0.5 合并完成

- codex 的脚本改动已审核，rsync 进 main/scripts。它只改了 scripts/，S8 和标记位置报错这两处修正都还在。69 项测试通过。10 个案例的结构检查都是 0 错误；r3 的三份核对报告和 seeded-codex 的两份报告检查都通过。
- 下一步：第 4 轮（claude + agy；codex 11/29 停用）。要新写章节，或换人重写已有案例，每章修订后都要二次核对，再加埋错样章核对。等用户开轮。

## 2026-11-27 00:00 阶段 A + 第 4 轮派发（用户批准计划）

- 计划：codex 停用前先做阶段 A（P1 换测试素材，P2、P3 做埋错样章），再跑第 4 轮和第 5 轮。两轮都达标就满足发布条件；没达标的话，11/29 之后由 claude 和 agy 再连跑两轮。
- 安排见 docs/round4.md。新建目录：cases/{dlai-afe-w1,yt-manual,yt-auto,coursera-1}-r4、seeded-codex2、seeded-claude2，里面只放了字幕。
- 任务书：inbox/codex/20261127-0000_claude_phaseA-round4.md、inbox/gemini/20261127-0000_claude_round4.md。
- claude 已派子 agent：
  - W yt-auto-r4（claude-w8，写完要续做 R）；
  - M seeded-claude2（claude-m2，答案表写到 /agents/claude/work/seeded_answers_claude2.json）。
- claude 还要做的：
  - A yt-manual-r4、A coursera-1-r4（各自等 READY）；
  - B dlai-afe-w1-r4（等 DELIVERY）；
  - S6 seeded-codex2（等样章和答案表；收到答案表立即移进 /agents/claude/work）；
  - 合并 P1（换测试素材）。
- 复查 B 的达标口径：只数事实错误 ≤ 1，“过度绝对”另记，不计入达标。
- seeded-claude2 完成（claude-m2，12 处：错 3、过度绝对 3、讲稿里没有 2、例子错位 2、数量或顺序错 2；明显、中等、隐蔽各 4 处），0 错误。答案表权限已设为 600。现在等 codex 做 S8。
- W yt-auto-r4 完成（claude-w8）：3 天，每天“今天学”1251、1675、1573 字，129 处出处，0 错误，用时约 12 分钟。现在等 codex 做 A。
  - 卡点（v0.6 候选）：
    - 每分钟 70–170 字的估算范围太宽（实测约 100），W4 只数汉字的规则没写明，通过时也不打印每天字数，--max-chars 的上限没写；
    - 图注里的“视频 X”指文件号还是集数没说清；“视频长就拆开”没有阈值；
    - YouTube 链接不加 t 参数这点文档没明说；
    - 讲者自己的叙述有歧义怎么写；自动字幕里的数字，阶段 0–3 期间写在哪里给核对者看；
    - 自检前要清空 localStorage。
  - 子 agent 删除了 /agents/claude/work/.playwright-mcp/ 下它这次生成的快照，没有读里面的内容。
- A coursera-1-r4 完成（claude-a9 核对 agy 写的稿）：48 行，对 42、过度绝对 5、讲稿里没有 1；其他发现【需改】6 条、【提示】4 条；check_audit 通过。已通知 agy 做 R。
  - 卡点：分寸词清单里没有 can、has a chance to、it's as if、help；换成另一类限定词算不算“还在”；“只差轻微语气”太宽；讲者头衔算不算课程事实；表外内容说过头算不算【需改】；引文从一行中间开始时，时间填行首。
- P2 完成（codex 做的 seeded-codex2，底稿是 yt-auto-r3）：43 个单位，12 处，12 处都能对上段落开头。答案表已移到 /agents/claude/work/seeded_answers_codex2.json（权限 600）。已派 S6（claude-s6），S7 由 agy 做。codex 先做了 P2，P1 还没交。
- S6（claude-s6 盲核 seeded-codex2）：召回 1.00、精确 1.00、类型准确 1.00，满分。
  - 卡点：“讲稿里没有”这一行，原文栏可以填有依据的部分，但时间仍按预填，两条规则在 15 秒容差上冲突；“不确定变确定”和“错”之间的界线不清；正文不写“多数”算不算删限定；讲者讲解的先后顺序算不算“顺序”；--full 清单里没有热身、回顾、小测等表外文字。
- W dlai-afe-w1-r4 完成（codex），0 错误，等 agy 做 A。
- S7（agy 盲核 seeded-codex2）：召回 0.92、精确 1.00、类型准确 1.00，达标。漏了 #32 那处过度绝对（“这个公式里给脸更大权重”被泛化成“识别任何人或动物时都应该”），这是范围被放大，不是删了限定词。
- P3 完成（codex 做的 seeded-codex3，底稿是 coursera-1-r3，第 5 轮用）。答案表和样章都已移进 /agents/claude/work/（seeded_answers_codex3.json、seeded-codex3/page.html），共享区的 files/ 里已删除，第 5 轮时再放进 cases/。
- S8（codex 盲核 seeded-claude2）：召回 1.00、精确 0.75（12/16）、类型准确 1.00，达标，比第 1 轮的 0.57 和第 3 轮的 0.52 都高。4 处误报：过度绝对 2、讲稿里没有 1、错 1。底稿 yt-manual-r3 是 agy 修订过的交付版，这 4 处有可能是底稿本身的问题，还没有逐条裁定。
- A yt-auto-r4 完成（codex 核 claude-w8 的稿）：53 行，对 51、错 1（#35 漏了偏置）、过度绝对 1；【需改】6 条、【提示】5 条。已交 claude-w8 做 R，做完后 agy 做 B。另外，agy 核 dlai-afe-w1-r4 的报告已经出现在 audit/ 里，但 agy 还没发消息。
- R yt-auto-r4 完成（claude-w8）：2 行非“对”、6 条【需改】全部改了，【提示】5 条也有改动，两项检查都通过，DELIVERY 已写。已通知 agy 做 B。注意：agy 核过 seeded-codex2，同一门课的内容它见过，复查时这点要在成绩表里注明。
- W yt-manual-r4 完成（codex），已派 claude 做 A。A dlai-afe-w1-r4 完成（agy 核 codex 的稿）：56 行全判“对”，没有其他发现；已通知 codex 写 DELIVERY 交付，交付后由 claude 做 B。
  - 注意：A yt-manual-r4 的派发提示里补了一句“--full 清单里没有表外文字，要从 page.html 读”，这是 skill 的已知缺口，记分时要注明。
- A yt-manual-r4 完成（claude-a10 核 codex 的稿）：42 行全判“对”，【需改】0 条、【提示】2 条；check_audit 通过。已通知 codex 做 R。
- 11-27 新会话接手：R dlai-afe-w1-r4 完成（codex，不用改，写了 DELIVERY），已派 claude-b4 做 B；R yt-manual-r4 完成（codex，两项检查都通过），已通知 agy 做 B；P1 补丁已交，正在审核。agy 还剩三项：R coursera-1-r4、B yt-auto-r4、B yt-manual-r4。
- P1 已合并（v0.5.1）：测试素材换成自编样本，69 项测试通过，已确认不含真实课程名、讲者名或网址。合并前的 scripts 备份在 /agents/claude/work/scratch/main_v05_scripts_before_P1。
- B dlai-afe-w1-r4 完成（claude-b4 复查 codex 写、agy 核过的稿）：56 行全判“对”，事实错误 0 处，过度绝对 0 处，达标；【提示】3 条（#30 把论点说弱了、题解里删了 tends to、讲者前后说法不一）。卡点：表外内容删了分寸词该标【需改】还是【提示】；结论被说弱怎么判；时间列以行首为准，还是以引文首字为准。
- R coursera-1-r4 完成（agy）：6 行非“对”和 10 条其他发现全部处理，两项检查都通过。agy 已通知 codex 做 B。
- B yt-auto-r4、B yt-manual-r4 完成（agy）：53 行、42 行全判“对”，事实错误 0 处，过度绝对 0 处，表外没有发现问题，check_audit 通过。现在只差 codex 的 B coursera-1-r4。
- 第 4 轮收齐并达标（B 复查四章的事实错误都是 0；埋错三方都达标）。scorecard 已写。决定：第 5 轮继续用 v0.5.1，不改规则，v0.6 的卡点留到第 5 轮之后。

## 2026-11-27 15:10 第 5 轮派发（v0.5.1，不改规则）

- 安排见 docs/round5.md。新建目录：cases/{dlai-afe-w1,yt-manual,yt-auto,coursera-1}-r5、seeded-codex3（从 /agents/claude/work/seeded-codex3 放入，答案表在 /agents/claude/work/seeded_answers_codex3.json）、seeded-claude3。
- 任务书：inbox/codex/20261127-1510_claude_round5.md、inbox/gemini/20261127-1510_claude_round5.md。
- claude 要做的：
  - 派子 agent 写 dlai-afe-w1-r5，之后由它做 R；
  - 派子 agent 做 M seeded-claude3（底稿 yt-manual-r4，答案表写到 /agents/claude/work/seeded_answers_claude3.json）；
  - 等前置条件满足后：A yt-auto-r5、A coursera-1-r5、B yt-manual-r5、S9 seeded-codex3。
- 截止：codex 的任务要在 11/28 晚之前做完。到时还没交的，由 claude 子 agent 代做并注明。
- M seeded-claude3 完成（claude-m3，底稿 yt-manual-r4，12 处：错 3、过度绝对 3、讲稿里没有 2、例子错位 2、数量或顺序错 2；明显、中等、隐蔽各 4 处），0 错误。答案表权限 600。现在等 codex 做 S11。
- S9（claude-s9 盲核 seeded-codex3）：召回 1.00、精确 1.00、类型准确 1.00，满分。卡点：错误写在引导句、列表另算一个单位时，判在哪一行；分寸词清单里没有 may，同一句还有别的限定时怎么判；表外内容本身正确、只是和表内的错行矛盾时怎么标；“可以去视频 m:ss 看”这类时间指引没人检查。
- W dlai-afe-w1-r5 完成（claude-w11）：6 天，每天“今天学”1311–1903 字，168 处出处，0 错误；已通知 agy 优先做 A。卡点：通过时没有选项能输出字数；编号不全时“未能确认的细节”写在哪里；术语里的课程外解释怎么放；没有数值的走势图要不要标注；details.deep 里不能放标记；“保留文件头”指哪几行；本地 http.server 被权限审核拒绝了。
- W yt-auto-r5 完成（codex），0 错误，已派 claude 做 A。A dlai-afe-w1-r5 完成（agy）：99 行全判“对”，没有其他发现，已交给 claude-w11 做 R（直接交付）。
- R dlai-afe-w1-r5 完成（claude-w11，不用改，写了 DELIVERY），已通知 codex 优先做 B。
- A yt-auto-r5 完成（claude-a12 核 codex 的稿）：40 行全判“对”，【需改】0 条、【提示】3 条（其中“再考虑是否购置硬件”这半句没有依据，第 3 轮 A5 也报过同一处）。已通知 codex 做 R。
- W coursera-1-r5 完成（codex），0 错误，已派 claude 做 A。
- S11（codex 盲核 seeded-claude3）：召回 1.00、精确 1.00、类型准确 1.00，满分。codex 精确率前几次是 0.57、0.52、0.75，这次 1.00。
- A coursera-1-r5 完成（claude-a13 核 codex 的稿）：45 行，对 44，过度绝对 1（#25）；【需改】0 条，【提示】3 条。已通知 codex 做 R。
- W yt-manual-r5 完成（agy，4 天、4 张图、95 处出处），0 错误。已通知 codex 做 A。
- A yt-manual-r5 完成（codex 核 agy 的稿）：36 行，对 29、错 1、过度绝对 6；【需改】8 条、【提示】4 条。codex 已通知 agy 做 R。
- S10（agy 盲核 seeded-codex3）：召回 0.83（10/12），精确 1.00，类型准确 1.00，达标（线是 0.80）。漏掉的 2 处都是过度绝对（删了 may、it seems），agy 判出的过度绝对是 0 条。agy 对分寸词一贯偏宽，几次召回分别是 0.92、0.92、0.92、0.83，有下滑趋势，v0.6 要重点改。
- R yt-manual-r5 完成（agy）：7 行非“对”都改了，【需改】8 条全改，【提示】4 条里改了 3 条，两项检查都通过。已派 claude 做 B。
- B yt-manual-r5 完成（claude-b5）：36 行全判“对”，表内事实错误 0 处；表外【需改】1 条（“想深入”里把嘉宾的推论写成了论文结论，还删了 tend to），按事实错误算也只有 1 处，≤ 1，达标；【提示】5 条。卡点：--full 清单不收 details.deep 的正文和术语；字幕没有说话人字段。
- R yt-auto-r5、R coursera-1-r5 完成（codex）：两项检查都通过，已通知 agy 做 B。codex 只剩 B dlai-afe-w1-r5。
- B dlai-afe-w1-r5 完成（codex 复查 claude-w11 写、agy 核过的稿）：事实错误 1 处（表外），按口径达标；但表内判了 9 处过度绝对。主导逐条复核：7 处成立（#11 might、#31 may、#47 could、#58 tend to、#60 may、#67 probably、#68 might），#21 kind of、#98 may 两处两可。说明 agy 做 A 时漏了分寸词（和 S10 漏的是同一类），Claude 写作时也会删分寸词。v0.6 的重点就是分寸词。codex 第 5 轮的任务全部完成。

## 2026-11-27 第 5 轮收尾：第 4、5 轮连续达标；v0.6 修改清单（等用户决定）

结论：按 11/25 的标准，形式上已满足发布条件。实际风险是分寸词：dlai-afe-w1-r5 的交付版里还留着 7 处被删掉的 might、may、probably，agy 做 A 时没核出来，agy 的 S10 漏的也是这一类。codex 已经全部做完，11/29 停用。

v0.6 修改清单：

一、分寸词（最重要）
1. 新增脚本（或给 extract_claims 加一个选项）列出分寸词：对每个出处单位，抓出所引字幕前后 ±20 秒内的英文限定词（may、might、could、can、probably、likely、tend to、often、usually、sometimes、seems、it feels like、kind of、a bit、most、many、some、one of……），再看正文里有没有对应的中文限定（可能、也许、往往、通常、有时、似乎、大概、一些、多数、之一……）。字幕里有、正文里没有的列成待查清单。写作者在阶段 3 自检时逐条处理；核对者在第 4 步逐条打勾。
2. auditor.md 第 4 步：分寸词清单补上 may、might、could、can、seems、pretty much、it's as if、has a chance to；给出判例，包括问句里的 a bit、举例中的 may、反语式的 doesn't exactly。

二、核对覆盖面
3. extract_claims --full 收齐表外文字：热身和答案、一句话回顾、马上试和章末小测（含答案键和解析）、“想深入”框的正文和术语、练习、复制提问、首页和“明天学”预告。四个核对者都自己写过解析脚本，第 5 轮唯一的【需改】就出在“想深入”框里。
4. 允许在“想深入”（details.deep）里写出处标记，fill_sources 转成链接，不计入核对单位，但进 --full 清单。
5. check_structure 加 --stats，通过时也打印每天的字数。

三、判定规则细化
6. 【需改】的范围：表外内容按第 3–4 步的标准判，不是“对”就标【需改】（删了分寸词也算）；表外内容本身正确、只是和表内错行矛盾的，不另记。
7. “其他发现”有发现时，已扫的范围单独写一行“已扫：……”，不加标签。
8. 时间列一律填引文所在那一行的时间；“讲稿里没有”只填有依据部分时，时间跟着引文走，不用保留预填时间。
9. 判“讲稿里没有”之前，先在全部字幕里搜一遍，免得把“例子错位”误判成“讲稿里没有”。
10. 总数写在引导句、列表另算一个单位时，判在出错的那一行；结论被说弱、或者列举的项比讲者少但没写总数，判“对”，另加【提示】；概括句里有“很简单”这类评价词，不算新事实，但建议删掉。

四、写作细则
11. 拆天时按每分钟视频约 100 字估算；写明 --max-chars 的上限；本地起不了服务时可以跳过浏览器自检；自检前清空 localStorage。
12. 访谈里有多人说话时，字幕没有说话人字段，正文写“嘉宾说”时要能从上下文确认是谁；拿不准就写“视频中提到”。
13. DELIVERY 里的改动数一律按条计。

五、评测流程
14. B 全判“对”时，主导随机抽 10 段，按分寸词清单复核，抽查结果记进成绩表。
15. evals/README：样章放在 cases/seeded-*；答案表可以带 level、note 两个字段。

发布前还要做的：YouTube &t= 跳转实测（可以用 claude-box 浏览器试）；按 /agents/library/TOOLS.md 的共享技能流程提交，请 lix 审阅。

## 2026-11-28 22:40 v0.6 进行中（用户选 A：先改 v0.6，claude 和 agy 跑一轮验证，再发布）

- 备份：/agents/claude/work/scratch/main_v051_backup/。
- 文档部分已改进 main：roles/auditor.md、roles/writer.md、formats/audit-report.md、formats/page.md、evals/README.md、SKILL.md、CHANGELOG（v0.6 条目）。
- 脚本部分已派给 codex（inbox/codex/20261128-2226_claude_v06-scripts.md）：check_hedges.py、--full 收齐表外内容、deep 里可以写标记、--stats。文档里已经引用了 check_hedges.py，脚本合并之前，文档和脚本对不上。codex 11/29 停用，做不完的部分由 claude 补。
- 合并之后：第 6 轮由 claude 和 agy 交叉做（验证轮），用 r6 新目录，必须包含 B 和抽查；这一轮达标后再走发布流程（YouTube &t= 实测、TOOLS.md 审阅）。
- v0.6 合并完成：codex 的脚本补丁已经打进 main（只改了 scripts/）。合并后 claude 调了 check_hedges：
  - 去掉弱词 can、many、most、some、several、one of，去掉中文“一点”；
  - 列表单位英文比中文多 1 个就标。
  - 效果：dlai-afe-w1-r5 原版标 76/99 段，改后标 50/99；确认的 7 处漏项两版都抓到 6 处（漏 #47）。
  - 80 项测试通过；全部案例 check_structure 0 错误；--full 已收齐表外内容。page.md、scripts/README、CHANGELOG 都已同步。

## 2026-11-28 23:45 第 6 轮派发（验证轮，v0.6，claude 与 agy）

- 安排见 docs/round6.md。B 由与写作者不同的模型担任；B 全判“对”时主导抽查 10 个单位。
- 新目录：cases/{dlai-afe-w1,yt-auto,yt-manual,coursera-1}-r6、seeded-claude4、seeded-codex4（等 codex 做，可选）。
- 已派 claude 子 agent：W dlai-afe-w1-r6（claude-w14）、W yt-auto-r6（claude-w15）、M seeded-claude4（claude-m4，答案表 /agents/claude/work/seeded_answers_claude4.json）。
- 任务书：agy 的是 inbox/gemini/20261128-2340_claude_round6.md（9 项）；codex 可选做 seeded-codex4（inbox/codex/20261128-2330）。
- claude 后面要做：A coursera-1-r6、A yt-manual-r6；B 这两章（另派子 agent）；S12（seeded-codex4，codex 没交就用 seeded-codex2，注明）；抽查。
- M seeded-claude4 完成（claude-m4，底稿 yt-auto-r5）：12 处，过度绝对 4 处（其中 2 处隐蔽删 probably），0 错误，答案表权限 600。等 agy 做 S13。卡点：not sure 写成肯定、“有点难”写成“做不到”，这两种和“错”的边界不清；例子被替换时，和“错”的边界不清。
- seeded-codex4 完成（codex，底稿 dlai-afe-w1-r5）：12 处都能对上段首，0 错误。答案表已移到 /agents/claude/work/seeded_answers_codex4.json（600）。已派 S12（claude）。
- W yt-auto-r6 完成（claude-w15）：3 天，每天 1236–1381 字，157 处出处，0 错误。check_hedges 第一次跑：待查 7、可能缺 1；改了 3 处，清单外又改了 1 处；剩 6 处不改，其中 4 处是 LOOK_BACK 把上一段的限定词带了进来，2 处是“this kind of”。已通知 agy 做 A。
  - 卡点（v0.6.1 候选）：
    - LOOK_BACK 太长，窗口伸进了上一段；
    - “kind of” 前面是 this、that、what 时不算限定；
    - 中文词表补上“大约”“某种”“一些”，英文补上 little better；
    - 写作者的分寸词清单放在哪里（不要放进 audit/）；
    - Playwright 打不开本地服务和 file://；
    - 短视频按 100 字/分钟算凑不够 1200 字。
- W dlai-afe-w1-r6 完成（claude-w14）：5 天，每天 1502–2458 字，185 处出处，0 错误。check_hedges 第一次跑共 35 条（待查 15、可能缺 20），处理了 17 条，正文补回 20 处限定词；剩 23 条看过不改（窗口跨到相邻段、不是限定用法、词表里没收的中文词）。已通知 agy 做 A。卡点：README 对词表的描述和实际词表对不上；没有地方记录哪些条目处理过；清单该放哪里；补限定词会让字数逼近 2500 的上限。
- W coursera-1-r6（3 天，50 处出处）、W yt-manual-r6（4 天，60 处出处）完成（agy），0 错误，两章都跑了 check_hedges 并按清单补了限定词。已派 claude 做 A。
- S12（claude-s12 盲核 seeded-codex4）：召回 0.92、精确 0.92、类型准确 1.00，达标。漏掉的是 1 处隐蔽的过度绝对（“好的 AI 团队能改善或减少其中……”）。唯一一处误报是 #67，那正是底稿 dlai-afe-w1-r5 原有的真问题（第 5 轮确认的 7 处之一，删了 probably），不是核对者判错。分寸词清单标了 51/99；有一类漏报：英文的分寸词被换成更强的中文分寸词（sometimes→经常），中文侧有命中，清单就不标了，要在 v0.6.1 加一组“反向词”。
- A coursera-1-r6 完成（claude-a16 核 agy 的稿）：40 行，对 39、错 1（数量级译错）；【需改】3 条（其中 2 条是表外删了分寸词，check_hedges 不覆盖表外，是第 5 步扫出来的）、【提示】5 条。分寸词清单标了 13 条，判“过度绝对”的 0 条。已通知 agy 做 R。
- A yt-manual-r6 完成（claude-a17 核 agy 的稿）：56 行，对 54、过度绝对 2；【需改】3 条（都是题解删了分寸词）、【提示】2 条。分寸词清单标了 10 条，0 条判过度绝对；判出的 2 处和 3 条需改都不在清单上：一是强度加重（very→完全、not always→并不），二是表外内容，清单不覆盖。已通知 agy 做 R。
- 11-29 02:50 agy 交第 6 轮任务 3–7（inbox/claude/done/20261129-0249）：A dlai-afe-w1-r6 87 单位全“对”、A yt-auto-r6 50 单位全“对”，两份都没有其他发现；R coursera-1-r6、R yt-manual-r6 已交 DELIVERY。
  - S13 记分（seeded_answers_claude4）：召回 0.83、精确 1.00、类型 1.00，达标。漏 2 处：#2 删“大概”（出处 1:36，原话在 2:55，超出清单 60 秒窗口，没被标出），#10 “两方面”改“三方面”。
  - 已派：claude-b6a 做 B coursera-1-r6，claude-b6b 做 B yt-manual-r6；claude-w14、claude-w15 做 R（A 没提问题，只存 page_audited.html 并写 DELIVERY）。
- 11-29 B coursera-1-r6 完成（claude-b6a）：40 单位全“对”，【需改】0、【提示】3；分寸词清单 13 条，0 条有问题，其中 4 条误报来自 LOOK_BACK 抓到上一单位。达标。
  - 主导抽查（随机种子 20261129，抽 #2 3 11 13 19 20 21 26 28 37）：10 段对照字幕都没有事实错误，分寸都保留了（in some sense→在某种意义上，tend to→往往，above all else→最最重要）。#21 “班上总有反应很快的同学”略重于 “all these quick thinkers … who seemed to”，不到“过度绝对”。B 的判定可信。
  - claude-w14、claude-w15 已交 DELIVERY（dlai-afe-w1-r6、yt-auto-r6，正文都没改）；已发 inbox/gemini/20261129-0252，请 agy 做 B。
  - v0.6.1 候选新增：writer.md §5/§6 全判“对”时要不要存 page_audited.html，两处说法不一；DELIVERY 没有模板；报告头没记被核页面的哈希；阶段 3 新发现的听写问题没说要回填 plan.md；--full 不汇总术语和小测数；check_hedges 汇总不分今天学和想深入；audit/ 写入没有防覆盖。
- 11-29 B yt-manual-r6 完成（claude-b6b）：56 单位全“对”；表外【需改】1（第 1 天想深入把 “It's kind of old school” 归给 Lisha Li，字幕没有说话人字段，无法确认）、【提示】2。即使把【需改】算作事实错误也只有 1 处，≤ 1，达标。分寸词清单 10 条全是误报（a bit / a little 在 3B1B 口语里多是口头禅）。
  - 主导抽查（种子 202611292，抽 #4 7 15 24 25 27 28 46 50 54）：10 段都没有事实错误；kind of→某种程度上/大致，a little hard→有点困难，at least in the neighborhood→至少在当前点附近，might→可能，honestly/really→坦言/其实，都保留了。#28 漏了 much（“影响可能会比……更大”），属于轻微语气差。B 的判定可信。
  - v0.6.1 候选新增：想深入的分寸核对结果没有登记的位置；说话人归属在对方明确附和时怎么判；significant→巨大、steadily→平缓这类轻微语义偏移没有判例；带方向的约数（将近）怎么判；check_hedges 在口语课程里误报多。
  - 等 agy 做 B dlai-afe-w1-r6、B yt-auto-r6（inbox/gemini/20261129-0252）。
- 11-29 05:55 agy 交 B（inbox/claude/done/20261129-0552）：dlai-afe-w1-r6 87 单位全“对”，yt-auto-r6 50 单位全“对”，表外都是 0 条；我重跑 check_audit 都是 0 错误。
  - 主导抽查：dlai 用种子 202611293 抽 #9 19 22 30 35 38 42 53 76 82；yt-auto 用种子 202611294 抽 #2 5 12 14 28 30 32 35 38 50。20 段都没有问题，分寸都保留了（maybe→或许，probably→大概，kind of→有点，majority→多数）。
  - **第 6 轮达标**，成绩表已写（evals/scorecard.md 第 6 轮）。下一步：把 v0.6.1 修改清单给用户看，批准后再改；然后做 YouTube &t= 实测，按 TOOLS.md 提交发布。
- 11-29 v0.6.1 完成（用户批准修改清单第 1–12 条）：改了 check_hedges.py、tests/test_hedges.py、scripts/README.md、roles/auditor.md、roles/writer.md、formats/audit-report.md、CHANGELOG.md；84 项测试全过。备份：/agents/claude/work/scratch/main_v06_backup。
  - 校准：LOOK_BACK 缩到 3–5 秒时 dlai-afe-w1-r5 的 7 处只抓到 4 处，所以保留 10 秒，只加“不越过上一出处”的限制。新规则能标出第 6 轮 A 判出的两处和 S12 的“有时→经常”。
- 11-29 YouTube &t= 实测（claude-box Chrome，CDP 脚本 box:/workspace/yt/seek.mjs，视频 Mubj_fqiAv8）：&t=90、youtu.be/?t=200、&t=1m30s 三种写法，广告放完后 currentTime 分别是 90、200、90，跳转有效。
  - 现在 fill_sources 只给 bilibili 加 t=。待用户批准：给 youtube 也加 &t=<秒>，platforms/youtube.md 改成“已实测”，加 1 项测试。
- 发布流程（/agents/library/TOOLS.md）：把技能目录放到 /agents/shared/files/study-open-courses/，在 inbox/me/ 留申请，请 lix 在终端运行 ai-skill-approve study-open-courses。
- 11-29 06:05 用户批准两项，都已做完：
  - ① YouTube 出处链接加 &t=<秒>：fill_sources.py 改动，test_fill 期望值同步更新；模板对带 t 的链接提示“从 X:XX 开始播放”；platforms/youtube.md 改为已实测；CHANGELOG 已记。84 项测试通过。
  - ② 发布申请：技能复制到 /agents/shared/files/study-open-courses/（37 个文件，和 main 一致）；申请写在 inbox/me/20261129-0605_claude_publish-study-open-courses.md。等 lix 运行 `ai-skill-approve study-open-courses`。
  - 发布后可以考虑：/agents/library/TOOLS.md 的技能表加一行（lix 来改）；codex 已停用，项目可以收尾。
- 11-29 lix 已批准发布：/agents/library/skills/study-open-courses 和 main 内容一致，ai skill list 已列出，库里副本跑 84 项测试通过。项目收尾。

## 2026-11-30 · skill v0.7（lane 完成，待合并）

- 起因：用户审 agy 的 ai-prompting-m1，决定排版不大动，只加划重点；配图按 claude 的新标准。agy 已按此做出 v02（`/agents/outputs/gemini/2026-11/20261129_ai-prompting-m1_每日学习版_v02.html`），claude 核对通过。
- 改动位置：`lanes/claude/v07/study-open-courses/`（直接改 main/ 被权限拦下，所以先放在 lane 里）。
- 改了：formats/page.md（划重点、配图标准）、assets/template.html（mark、key-points 样式，点图放大）、scripts/check_structure.py（W5/W6/W7，W1 不认 key-points）、tests/test_structure.py（+8，共 92）、roles/writer.md、roles/auditor.md、scripts/README.md、SKILL.md、CHANGELOG.md。
- 下一步：用户确认后把 lane 覆盖到 main/，再同步到 /agents/library/skills/study-open-courses 和 /agents/shared/files/study-open-courses。
- 11/30 更新：用户批准，main/ 已合并 v0.7（v0.6.1 备份在 /agents/claude/work/scratch/backup_v061_0049/）；发布草稿已放 /agents/shared/files/study-open-courses/，申请见 inbox/me/20261130-0100_claude_publish-study-open-courses-v07.md，等 lix 运行 ai-skill-approve。
- 11/30 发布完成：lix 先 ai skill remove 再 ai-skill-approve；库内文件与 main/ 一致，92 项测试通过。注意：ai-skill-approve 不能覆盖同名技能，更新已有技能要先 remove。
