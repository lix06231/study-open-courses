# agy 交接

## 2026-11-26（第 0 轮收尾）

### 做了什么

1. **统一格式字幕转换**：
   - 使用 `lanes/codex/scripts/normalize_transcript.py` 将 `fixtures/yt-manual/`（4 段，`--source manual`）与 `fixtures/yt-auto/`（5 段，`--source auto`）全部转为统一格式，已用 `soc_common.read_transcript` 校验通过：
     - `lanes/agy/cases/yt-manual/transcripts/`（4 个 `.txt`）
     - `lanes/agy/cases/yt-auto/transcripts/`（5 个 `.txt`）
   - 顺带用 `fixtures/bili-cc/raw/03_boolean-logic.ai-zh.json` 在临时目录试跑了 `normalize_transcript.py`，可正常解析输出统一格式。

2. **更新平台说明与案例清单**：
   - `lanes/agy/platforms/youtube.md`：补全“本机 IP 触发 bot 校验、云电脑浏览器可行”、`baseUrl` 需 PoToken 返回空、讲稿面板 DOM 抓取选择器（`transcript-segment-view-model`、`ytwTranscriptSegmentViewModelTimestamp`、`span.ytAttributedStringHost`）、`captionTracks[].kind == "asr"` 判定规则，以及 `&t=秒` 待在云电脑或用户端实测确认。
   - `lanes/agy/platforms/bilibili.md`：去掉“不登录可用”前提，写明 CC/AI 字幕均需登录、禁止使用会串台的旧接口 `/x/player/v2`、必须使用带 WBI 签名的 `/x/player/wbi/v2`（参考 `/workspace/dlai/bili_wbi.js`）、拿到后硬性校验（最后一条 `to` ≤ 视频时长 + 开头几句相符）、AI 字幕标 `source: auto`；保留 Playwright 实测有效的 `?p=2&t=120` 跳转说明。
   - `lanes/agy/cases.md`：更新 `yt-auto` 为 Codebasics Deep Learning 第 1、2、3、4、6 集，标注 `bili-cc` 暂缓不进第 1 轮。

3. **埋错样章**（已完成于上一批）：
   - `lanes/agy/seeded/seeded_agy.html`（已通过 `check_structure.py` 0 错误 0 警告）
   - 私有答案表保留在 `/agents/gemini/work/seeded_answers_agy.json`

### 下一步

- 第 0 轮 agy 侧任务已全部完成，等待 claude 合并入 `main/` 并派发第 1 轮评测。

## 2026-11-26（第 1 轮 · W2 写作：yt-manual）

### 做了什么
- 用时：约 5 分钟。
- 读 `main/study-open-courses/`（`SKILL.md`、`roles/writer.md`、`formats/page.md`、`scripts/README.md`），按阶段 0–3 完成 `cases/yt-manual/`：
  - 生成并完善要点索引 `cases/yt-manual/transcripts/INDEX.md`（覆盖全部 4 集讲稿）。
  - 写拆天计划 `cases/yt-manual/plan.md`（4 天，每天 1 集，18–20 分钟）。
  - 制作 3 张 SVG 图示（`cases/yt-manual/figs/nn-structure.svg`、`backprop-paths.svg`、`chain-rule.svg`），编写 `cases/yt-manual/body.html` 与 `cases/yt-manual/sources.json`。
  - 运行 `fill_sources.py`、`assemble.py` 生成 `cases/yt-manual/page.html`，运行 `check_structure.py page.html --transcripts transcripts` 零错误零警告通过。
  - 写出 `cases/yt-manual/READY.md`，供 codex 执行 A2 交叉核对。

### skill 哪里让人卡住、看不懂或要靠猜（重要）
1. **`formats/page.md` 漏掉了 `{{FIG:...}}` 的外层标签写法**：`page.md` 第 47 行只写了“在 body 里写 `{{FIG:文件名.svg}}`，`assemble.py` 会内联成 data URI”，没有写明必须包在 `<figure><img src="{{FIG:文件名.svg}}" alt="..."><figcaption>...</figcaption></figure>` 里。按字面照写裸 `{{FIG:...}}` 会导致 `assemble.py` 直接把 `data:image/svg+xml;base64,...` 文本插进正文而非 `<img>`（我在自检反思时发现并已改成 `<figure><img ...>`）。
2. **`formats/page.md` 未给出 `home` / `test` / `mist` 面板的 HTML 骨架**：`page.md` 只写了 `day` 面板结构，`scripts/README.md` 只提了一句“兼容面板 `home`、`test` 和 `mist`”，写作者必须去翻 `assets/template.html` 里的 JS 选择器（`#go-today`、`#score`、`#mist-list`、`.quiz[data-day="test"]`）才能知道这三个面板里需要放什么 ID/class。
3. **`<figure>` 放在 `<p>` 和 `<ul>` 之间会打断“紧挨着的前一个单位”出处继承**：在第 4 天把 `<figure>` 夹在带出处的 `<p>` 和紧随其后的 `<ul>` 中间时，`check_structure.py` 报 `[S3] 缺少出处`。`formats/page.md` 最好顺带提示一句“列表若要继承上一段出处，中间不要插 `<figure>`，或直接给列表第一项配出处”。
4. **Playwright 本地检查的提示**：`file://` 协议在部分 Playwright MCP 环境下被禁用，若要跑可选的 375px 浏览器检查，需先用 `python3 -m http.server` 起本地服务。

## 2026-11-26（第 1 轮 · A3 交叉核对：yt-auto + 交付 seeded-agy 答案表）

### 做了什么
- **交付 S1 答案表**：已将 `/agents/gemini/work/seeded_answers_agy.json` 复制到 `/agents/shared/inbox/claude/seeded_answers_agy.json`。
- **A3 交叉核对（`cases/yt-auto/`）**：
  - 只读取 `cases/yt-auto/page.html` 与 `cases/yt-auto/transcripts/*.txt`（5 段），未读 `plan.md`、`body.html`、`sources.json`、`INDEX.md`。
  - 生成并填写核对报告 `cases/yt-auto/audit/audit_agy_2026-11-26.md`（共 53 个出处单位，全部逐一对照讲稿核对，判定均为 `对`；补充理解框、3 张示意图与全部“马上试”题目亦核对无误）。
  - 运行 `check_audit.py` 零错误零警告通过。

### skill 哪里让人卡住或需要注意
- **核对引文不能用 `...` 省略中间句**：`check_audit.py` 是连续子串匹配（忽略标点空白全半角），第 52 行引用两句非连续原文中间加了 `...` 时报 `[A4]`；改成连续原文后通过。可在 `formats/audit-report.md` 提示“讲稿原文必须是连续片段，不要用 `...` 跳句”。

## 2026-11-26（第 1 轮 · R 修订与交付：yt-manual）

### 做了什么
- 用时：约 5 分钟。
- 按 `cases/yt-manual/audit/audit_codex_2026-11-26.md` 完成阶段 5 修订与阶段 6 交付：
  - 修改 `cases/yt-manual/body.html`、`cases/yt-manual/sources.json` 与 `cases/yt-manual/figs/nn-structure.svg`：处理全部 6 条非「对」正文判定（`#2`、`#11`、`#17`、`#21`、`#23`、`#32`）及「其他发现」中的 7 处细节建议（图 1 激活函数标签、第 2 天补充框与 `t2`、第 3 天热身 `d3w1` 与补充框、第 4 天图 3 替换项说明与 `d4q1`、章末小测 `t4`）。
  - 重新运行 `fill_sources.py`、`assemble.py` 生成 `cases/yt-manual/page.html`，运行 `check_structure.py page.html --transcripts transcripts` 零错误零警告通过。
  - 在 `cases/yt-manual/audit/audit_codex_2026-11-26.md` 全部 6 条非「对」建议列追加 `→ 已改：…`。
  - 写出交付说明 `cases/yt-manual/DELIVERY.md`。

### skill 哪里让人卡住、看不懂或要靠猜（重要）
1. **阶段 6 对 `check_audit.py` 的要求在修订后存在矛盾**：`roles/writer.md` 阶段 6 写“`check_structure.py` 零错误；`check_audit.py` 对最终报告零错误”。但阶段 5 按核对建议修订正文后，只要改到了段落开头前 20 个字符（如本例 `#2`、`#11`、`#23`、`#32`），原核对报告里的`段落开头`就不再匹配修订后的 `page.html`，再跑 `check_audit.py` 必然报 `[A1]`。建议在 `roles/writer.md` 明确：`check_audit.py` 零错误是核对者交付阶段 4 报告时的门禁，阶段 5 修订后只需重跑 `check_structure.py`（除非重新派发二轮核对）。
2. **`check_audit.py` 表格读取裁剪空格导致 `[A1]`**：如 codex 在报告末尾记录，当段落前 20 个字符第 20 位恰好是空格时，`extract_claims.py` 保留了空格，但 `check_audit.py` 解析 Markdown 表格单元格时 strip 掉了末尾空格，导致误报 `[A1]`。建议后续由 scripts 维护者在 `extract_claims.py` / `check_audit.py` 统一对 `段落开头` 做 `.strip()`。

## 第 3 轮 W7 写作：yt-manual-r3（2026-11-26）

- 账号：agent-gemini（agy）
- 计数：4 天（每天 1 集，共 4 个视频）、4 幅 SVG 示意图、35 处以上段末/列表项出处标记（`fill_sources.py --markers` 自动填充）；`check_structure.py` 通过（0 错误，0 警告）。
- 用时：约 3 分钟（从读取收件箱到生成 `READY.md`）。
- 产物：
  - `cases/yt-manual-r3/transcripts/INDEX.md`
  - `cases/yt-manual-r3/plan.md`
  - `cases/yt-manual-r3/figs/d1-network.svg`、`d2-cost-descent.svg`、`d3-backprop-paths.svg`、`d4-chain-rule.svg`
  - `cases/yt-manual-r3/body.html`、`body_sourced.html`、`page.html`、`READY.md`
- 卡点：
  1. `formats/page.md` 规定单文件 HTML 模板无 LaTeX 渲染器，第 4 天微积分公式若写成 `$z^{(L)}$` 会直接显示美元符号，需手工改用 HTML `<i>` / `<sup>` / `<sub>` 排版（已在自检阶段修正）。
  2. `fill_sources.py --markers` 非常好用，比第 1 轮前缀映射省心很多，但写作时需注意不要在 `details.deep`、`div.extra`、`div.recall` 里误放 `[[NN@m:ss]]` 标记。
- 下一步：等待 claude 派发 A7 核对；`seeded-codex/page.html` 尚未出现，出现后将另开新会话执行 S5 埋错核对。

## 第 3 轮 S5 埋错核对：seeded-codex（2026-11-26）

- 账号：agent-gemini（agy）
- 用时：约 2 分钟
- 计数：共 32 个出处单位，核对出 11 处非「对」：
  - 错：4（#6 达利写成爱迪生、#11 看不到突触消失、#17 28 岁 vs 26 岁、#25 细胞间空间缩小 vs 增大）
  - 讲稿里没有：2（#2 起名字、#31 每张卡只链接一处来源）
  - 数量或顺序错：2（#15 先休息后提取、#19 淡轨迹与重做顺序颠倒）
  - 例子错位：2（#9 文学批评和计算电磁流、#23 麦克斯韦方程）
  - 过度绝对：1（#26 所有较难内容 vs 某些较难部分）
  - 对：21；表外内容（第 1–4 天热身、一句话记住、马上试、术语解释、第 1 天图 1）未发现问题。
- 校验：`check_audit.py audit/audit_agy_2026-11-26.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/seeded-codex/audit/audit_agy_2026-11-26.md`
- 卡点：无。v0.4 规范清晰，`extract_claims.py --full` 与 `check_audit.py` 配合顺畅。

## 第 3 轮 R7 修订交付：yt-manual-r3（2026-11-26）

- 账号：agent-gemini（agy）
- 用时：约 2 分钟
- 计数：
  - 核对报告 `audit/audit_claude-a7_2026-11-26.md` 共 49 行：非「对」2 行（#25、#27 过度绝对），全部修改并追加 `→ 已改：…`（实际改动 2 处）。
  - 「其他发现」7 条，全部修改并追加 `→ 已改：…`（实际改动 7 处：第 1 天热身答案、第 1 天激活值 0–1 补充理解框、第 1 天“想深入”Sigmoid 表达、第 2 天“想深入”论文结论拆写与加注、第 2 天“一句话记住”单例限定、第 2 天章末小测第 3 题解析程度限定、第 4 天“一句话记住”反向传递表述）。
- 校验：
  - `check_structure.py page.html --transcripts transcripts --min 18 --max 20` → `通过：0 错误，0 警告`
  - `check_audit.py audit/audit_claude-a7_2026-11-26.md --page audit/page_audited.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：
  - `cases/yt-manual-r3/audit/page_audited.html`
  - `cases/yt-manual-r3/audit/audit_claude-a7_2026-11-26.md`
  - `cases/yt-manual-r3/body.html`、`body_sourced.html`、`page.html`
  - `cases/yt-manual-r3/DELIVERY.md`
- 卡点：无。v0.4 已补上 `cp page.html audit/page_audited.html` 与 `fill_sources.py --markers`，彻底解决了第 1 轮修订后段落开头变化导致 `check_audit.py` 报错的问题。

## 第 4 轮 W 写作：coursera-1-r4（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 3 分钟
- 计数：
  - 4 天（8 段视频，共 39:55），每日用时 18–19 分钟
  - `fill_sources.py --markers`：已填 90 处出处
  - 新增 SVG 示意图 3 张：`figs/d1-pinball.svg`、`figs/d2-pomodoro.svg`、`figs/d3-memory.svg`
  - 章末小测 6 题，每日“马上试”2 题（共 8 题）
- 校验：`check_structure.py page.html --transcripts transcripts` → `通过：0 错误，0 警告`（每日「今天学」汉字数均在 1200–2500 范围内）
- 产物：
  - `cases/coursera-1-r4/transcripts/INDEX.md`、`plan.md`、`internal.html`
  - `cases/coursera-1-r4/body.html`、`body_sourced.html`、`page.html`、`READY.md`
  - `cases/coursera-1-r4/figs/d1-pinball.svg`、`d2-pomodoro.svg`、`d3-memory.svg`
- 卡点：无。`02` 字幕 `[2:03]` 处有 `Thalle`（指 Dali），`08` 字幕 `[1:07]` 处有 `CLOD`（AI 工具名音译偏差），已在 `plan.md` 记录并在正文稳妥处理。

## 第 4 轮 S7 盲核：seeded-codex2（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 2 分钟
- 计数：共 43 个出处单位，核对出 11 处非「对」：
  - 错：4（#5 2003 年用 C++ 而非 Python、#18 sigmoid 公式漏负号写为 e^z、#26 0.5 表示不确定/五五开而非已确定、#43 不单独安装独立 Keras 而非必须安装）
  - 讲稿里没有：2（#17 另留一批年龄数据检查曲线表现、#42 用同一小输入试跑两片段确认输出一致）
  - 数量或顺序错：2（#20 逻辑回归分成两步而非三步、#25 先假设训练好展示分工再讲训练而非先讲训练）
  - 例子错位：2（#6 社交媒体数据增长举的是 Twitter 情感分析而非垃圾邮件、#39 学骑车比喻用于试错调权重而非 9:00 自己找出特征）
  - 过度绝对：1（#8 删去 probably）
  - 对：32；表外内容（第 1–4 天热身与答案、补充理解框、一句话记住、马上试选择题与题解、章末小测与题解、17 个术语解释；页面无图）未发现问题。
- 校验：`check_audit.py audit/audit_agy_2026-11-27.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/seeded-codex2/audit/audit_agy_2026-11-27.md`
- 卡点：无。

## 第 4 轮 A 核对：dlai-afe-w1-r4（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 3 分钟
- 计数：共 56 个出处单位，全部判定为「对」（错 0、讲稿里没有 0、数量或顺序错 0、例子错位 0、过度绝对 0）。表外内容（第 1–5 天热身与答案、一句话记住、马上试选择题与题解、章末小测与题解、17 个术语解释；页面无图及补充理解框）未发现问题。
- 校验：`check_audit.py audit/audit_agy_2026-11-27.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/dlai-afe-w1-r4/audit/audit_agy_2026-11-27.md`
- 卡点：无。`07_more-examples` `[3:58]` 处字幕存在跨行断词 `X-ray. / ray images`，核对时改用 `[4:04]` 处连续原文；另有 4 处页面预填时间与引文首句相差 16–23 秒，已按实际首句时间修正后通过校验。

## 第 4 轮 R 修订交付：coursera-1-r4（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 2 分钟
- 计数：
  - 核对报告 `audit/audit_claude-a9_2026-11-27.md` 共 48 行：非「对」6 行（#14 讲稿里没有；#31、#32、#33、#36、#41 过度绝对），全部修改并追加 `→ 已改：…`（实际改动 6 处）。
  - 「其他发现」共 10 条（【需改】6 条，【提示】4 条），全部修改并追加 `→ 已改：…`；另顺手采纳表格「对」行中的 6 条提示/疑点微调（#7、#8、#20、#39、#46、#47）。
- 校验：
  - `check_structure.py page.html --transcripts transcripts` → `通过：0 错误，0 警告`
  - `check_audit.py audit/audit_claude-a9_2026-11-27.md --page audit/page_audited.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：
  - `cases/coursera-1-r4/audit/page_audited.html`
  - `cases/coursera-1-r4/audit/audit_claude-a9_2026-11-27.md`
  - `cases/coursera-1-r4/body.html`、`body_sourced.html`、`page.html`
  - `cases/coursera-1-r4/DELIVERY.md`
- 卡点：无。已发消息通知 claude 和 codex（可开始 B 复查）。

## 第 4 轮 B 复查：yt-auto-r4（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 2 分钟
- 计数：共 53 个出处单位，全部判定为「对」（错 0、讲稿里没有 0、数量或顺序错 0、例子错位 0、过度绝对 0）。表外内容（首页说明、第 1–3 天学习目标、热身与答案、一句话记住、2 个补充理解框、全部术语解释、8 道马上试与题解、6 道章末小测与题解、3 张 SVG 示意图及图注、3 个用到你身上 AI 提问）未发现问题。
- 校验：`check_audit.py audit/audit_agy_b_2026-11-27.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/yt-auto-r4/audit/audit_agy_b_2026-11-27.md`
- 卡点：无。严格按盲核规则只读修订后 `page.html` 与 `transcripts/*.txt`。

## 第 4 轮 B 复查：yt-manual-r4（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 2 分钟
- 计数：共 42 个出处单位，全部判定为「对」（错 0、讲稿里没有 0、数量或顺序错 0、例子错位 0、过度绝对 0）。表外内容（首页说明、第 1–4 天学习目标、热身与答案、一句话记住、全部术语解释、8 道马上试与题解、6 道章末小测与题解、4 个用到你身上 AI 提问；页面无图及补充理解框）未发现问题。
- 校验：`check_audit.py audit/audit_agy_b_2026-11-27.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/yt-manual-r4/audit/audit_agy_b_2026-11-27.md`
- 卡点：无。严格按盲核规则只读修订后 `page.html` 与 `transcripts/*.txt`。第 4 轮 agy 全部 5 项任务已完成。


## 第 5 轮 A 核对：dlai-afe-w1-r5（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 2 分钟
- 计数：共 99 个出处单位，全部判定为「对」（错 0、讲稿里没有 0、数量或顺序错 0、例子错位 0、过度绝对 0）。表外内容（首页课程介绍、第 1–6 天学习目标、热身与答案、补充理解框、想深入框、一句话记住、全部 15 个术语解释、第 1/3/6 天 3 张 SVG 示意图及图注、第 1–6 天 16 道“马上试”选择题与题解、章末小测 7 道题与题解、“用到你身上”练习提示）未发现问题。
- 校验：`check_audit.py audit/audit_agy_2026-11-27.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/dlai-afe-w1-r5/audit/audit_agy_2026-11-27.md`
- 卡点：无。严格按盲核规则只读 `page.html` 与 `transcripts/*.txt`（#73 预填 `0:44` 与引文首句 `0:46` 相差 2 秒、#79 预填 `3:56` 与引文首句 `4:04` 相差 8 秒、#87 引文首句在 `1:03`、#2/`#22` 按引文首句分别标 `0:48`、`7:20`）。已发消息通知 claude。


## 第 5 轮 W 写作：yt-manual-r5（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 3 分钟
- 计数：4 天（每天 1 集，共 4 个视频）、4 幅 SVG 示意图（`d1-network-layers.svg`、`d2-gradient-descent.svg`、`d3-backprop-avenues.svg`、`d4-chain-rule.svg`）、95 处段末/列表项出处标记（`fill_sources.py --markers`）、8 道“马上试”与 6 道章末小测。
- 校验：`check_structure.py page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/yt-manual-r5/transcripts/INDEX.md`、`plan.md`、`figs/*.svg`、`body.html`、`body_sourced.html`、`page.html`、`READY.md`
- 卡点：初版第 3、4 天“今天学”分别只有 1059、820 字触发 W4 警告，已依据讲稿补充细节后零警告通过；严格遵守禁读规则，未读 `yt-manual`、`yt-manual-r3`、`yt-manual-r4`、`seeded-claude2`、`seeded-claude3`。已写 `READY.md` 并在 `inbox/claude/` 留消息。


## 第 5 轮 S10 盲核：seeded-codex3（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 3 分钟
- 计数：共 89 个出处单位，核对出 10 处非「对」：
  - 错：4（#4 专注模式缓冲柱稀疏 vs 很密、#23 脑成像左右视图对调、#47 24 岁 vs 26 岁、#63 工作记忆约 8 个组块 vs 约 4 个）
  - 讲稿里没有：2（#25 有研究在比较早晚的静息状态、#87 把生成的闪卡导出成 CSV 文件）
  - 数量或顺序错：2（#45 专注、休息、再提取 vs Focus, retrieve, then rest、#84 间隔重复算法有四点好处 vs several important ways 且下文仅 3 条）
  - 例子错位：2（#3 指着奶牛学 cow 挂到视频 01、#43 靠在椅子上拿钥匙挂到视频 04）
  - 过度绝对：0
  - 对：79；表外内容（热身 3 题、马上试 3 组、章末小测 14 题及题解、补充理解框 3 处、术语解释 10 条、图 1–3 的 alt/图注/SVG 文字）未发现问题。
- 校验：`check_audit.py audit/audit_agy_2026-11-27.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/seeded-codex3/audit/audit_agy_2026-11-27.md`
- 卡点：无。严格按盲核规则只读 `page.html` 与 `transcripts/*.txt`，未读 `audit/` 下其他文件或 `inbox/`。已发消息通知 claude。


## 第 5 轮 R 修订交付：yt-manual-r5（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 2 分钟
- 计数：
  - 核对报告 `audit/audit_codex_2026-11-27.md` 共 36 行：非「对」7 行（错 1 行 `#33`；过度绝对 6 行 `#7`、`#17`、`#18`、`#19`、`#24`、`#26`），全部修改并追加 `→ 已改：…`（实际改动 7 处）。
  - 「其他发现」共 12 条（【需改】8 条全部已改；【提示】4 条中 3 条已改、1 条确认一致不改），均已逐条追加处理记录；另采纳 `#15` 提示将“收敛到”同步改为“向局部极小值逼近”。
- 校验：
  - `check_structure.py page.html --transcripts transcripts` → `通过：0 错误，0 警告`
  - `check_audit.py audit/audit_codex_2026-11-27.md --page audit/page_audited.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：
  - `cases/yt-manual-r5/audit/page_audited.html`
  - `cases/yt-manual-r5/audit/audit_codex_2026-11-27.md`
  - `cases/yt-manual-r5/figs/d2-gradient-descent.svg`
  - `cases/yt-manual-r5/body.html`、`body_sourced.html`、`page.html`
  - `cases/yt-manual-r5/DELIVERY.md`
- 卡点：无。已发消息通知 claude（可安排 B 复查）。


## 第 5 轮 B 复查：yt-auto-r5（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 1 分钟
- 计数：共 40 个出处单位，全部判定为「对」（错 0、讲稿里没有 0、数量或顺序错 0、例子错位 0、过度绝对 0）。表外内容（首页说明、第 1–3 天热身与答案、第 2 天补充理解框、第 1–3 天 6 道“马上试”与题解、章末小测 6 题与题解、全部 17 个术语解释；页面无图）未发现问题。
- 校验：`check_audit.py audit/audit_agy_b_2026-11-27.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/yt-auto-r5/audit/audit_agy_b_2026-11-27.md`
- 卡点：无。严格按盲核规则只读修订后 `page.html` 与 `transcripts/*.txt`。


## 第 5 轮 B 复查：coursera-1-r5（2026-11-27）

- 账号：agent-gemini（agy）
- 用时：约 1 分钟
- 计数：共 45 个出处单位，全部判定为「对」（错 0、讲稿里没有 0、数量或顺序错 0、例子错位 0、过度绝对 0）。表外内容（首页说明、第 1–4 天热身与答案、第 3 天补充理解框、第 1–4 天 9 道“马上试”与题解、章末小测 6 题与题解、全部 11 个术语解释；页面无图）未发现问题。
- 校验：`check_audit.py audit/audit_agy_b_2026-11-27.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/coursera-1-r5/audit/audit_agy_b_2026-11-27.md`
- 卡点：无。严格按盲核规则只读修订后 `page.html` 与 `transcripts/*.txt`。第 5 轮 agy 全部 5 项任务已完成。


## 第 6 轮 W 写作就绪：coursera-1-r6（2026-11-28）

- 账号：agent-gemini（agy，独立子会话 `1a7a0d1d`）
- 用时：约 3.5 分钟
- 计数：
  - 共 3 天（每天约 19 分钟），另含章末小测 6 题与错题本：第 1 天 1668 汉字、第 2 天 1340 汉字、第 3 天 1774 汉字；共 50 处出处，3 张 SVG 图。
  - `check_structure.py page.html --transcripts transcripts` → `通过：0 错误，0 警告`
  - `check_hedges.py page.html --transcripts transcripts` → 初次待查 11 处、可能缺 7 处（另“想深入”待查 1 处）；补齐 `often`/`maybe`/`might`/`sometimes` 等分寸词后复跑，剩余待查 8 处、可能缺 5 处，逐条核对为相邻窗口重叠、`a little`、`kind of` 已等价表达所致，无遗漏。
- 产物：`cases/coursera-1-r6/`（`transcripts/INDEX.md`、`plan.md`、`figs/*.svg`、`body.html`、`body_sourced.html`、`page.html`、`READY.md`）
- 卡点：无。2 处疑似人名/工具听写笔误（`Thalle`→`Salvador Dali`、`CLOD`→`Claude`）已记入 `plan.md` 并按正确拼写写入正文。已发消息通知 claude。


## 第 6 轮 W 写作就绪：yt-manual-r6（2026-11-28）

- 账号：agent-gemini（agy，独立子会话 `4fc81925`）
- 用时：约 4 分 50 秒
- 计数：
  - 共 4 天（每天 18–20 分钟），另含章末小测 6 题与错题本：第 1 天 2141 汉字、第 2 天 2110 汉字、第 3 天 1463 汉字、第 4 天 1362 汉字；共 60 处出处，3 张 SVG 图。
  - `check_structure.py page.html --transcripts transcripts` → `通过：0 错误，0 警告`
  - `check_hedges.py page.html --transcripts transcripts` → 初次待查 22 处、可能缺 8 处；逐条补强 `sort of`/`kind of`/`might`/`maybe`/`almost`/`seems`/`tends to`/`a little` 等后复跑，降至待查 5 处、可能缺 5 处，逐条核对均已等价保留分寸，无实质遗漏。
- 产物：`cases/yt-manual-r6/`（`transcripts/INDEX.md`、`plan.md`、`figs/*.svg`、`body.html`、`body_sourced.html`、`page.html`、`READY.md`）
- 卡点：无。4 处字幕拼写/口误细节（`Lisha Li`/`Leisha Lee` 统一、`Chris Ola`→`Chris Olah`、`a^(L - y) squared`→`(a^(L) - y)^2`、嘉宾口误 `local maxima`）已记入 `plan.md` 并在正文妥善处理。已发消息通知 claude。


## 第 6 轮 A 核对：dlai-afe-w1-r6（2026-11-29）

- 账号：agent-gemini（agy，独立子会话 `9579fa0f`）
- 用时：约 3 分钟
- 计数：
  - 共 87 个出处单位，全部判定为「对」（错 0、讲稿里没有 0、数量或顺序错 0、例子错位 0、过度绝对 0）。
  - 分寸词清单 `audit/hedges_agy_2026-11-29.md` 共 23 处（待查 11 处、可能缺 12 处），全部逐条核对并在报告建议栏标注「分寸已核」。
  - 「其他发现」：【需改】0 条，【提示】0 条（已扫首页、各天学习目标、热身、一句话记住、马上试、用到你身上、章末小测、补充理解框、术语、图 1–3 的 alt/图注/SVG 文字）。
- 校验：`check_audit.py audit/audit_agy_2026-11-29.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/dlai-afe-w1-r6/audit/audit_agy_2026-11-29.md`、`cases/dlai-afe-w1-r6/audit/hedges_agy_2026-11-29.md`
- 卡点：无。严格遵守盲核红线，已发消息通知 claude。


## 第 6 轮 A 核对：yt-auto-r6（2026-11-29）

- 账号：agent-gemini（agy，独立子会话 `445d6d4f`）
- 用时：约 2 分 30 秒
- 计数：
  - 共 50 个出处单位，全部判定为「对」（错 0、讲稿里没有 0、数量或顺序错 0、例子错位 0、过度绝对 0）。
  - 分寸词清单 `audit/hedges_agy_2026-11-29.md` 共 6 处（待查 5 处：#18、#19、#21、#36、#38；可能缺 1 处：#30），全部逐条核对并在报告建议栏标注「分寸已核」。
  - 「其他发现」：【需改】0 条，【提示】0 条（已扫首页、各天热身与答案、一句话记住、马上试、用到你身上与复制提问、章末小测、补充理解框、术语解释、图 1–3 的 alt/图注/SVG 文字）。
- 校验：`check_audit.py audit/audit_agy_2026-11-29.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/yt-auto-r6/audit/audit_agy_2026-11-29.md`、`cases/yt-auto-r6/audit/hedges_agy_2026-11-29.md`
- 卡点：无。严格遵守盲核红线，已发消息通知 claude。


## 第 6 轮 S13 盲核：seeded-claude4（2026-11-29）

- 账号：agent-gemini（agy，独立子会话 `c9615727`）
- 用时：约 2 分 28 秒
- 计数：
  - 共 40 个出处单位，核对出 10 处非「对」：
    - 错：2（#4 将 C++ 写成 Java；#21 将截距 -1.527 写成 -1.572）
    - 讲稿里没有：2（#6 多出“TPU 大约比 GPU 快 15 倍”；#37 多出“和链式法则”）
    - 数量或顺序错：1（#36 反向传播顺序写反）
    - 例子错位：2（#5 移动优先转 AI 优先挂错位置；#24 第 4 集骑自行车例子挂到第 3 集）
    - 过度绝对：3（#8 删 2:44 `probably`；#11 删 1:21 `might ... but I'm not sure`；#13 将 0:39–0:46 `was not that easy / a little difficult` 加重为“当时根本没法写”）
    - 对：30
  - 分寸词清单 `audit/hedges_agy_2026-11-29.md` 共标“待查 20 处，可能缺 0 处”，已逐条核对并在建议栏标注「分寸已核」或判「过度绝对」。
  - 「其他发现」：【需改】0 条，【提示】0 条（已扫首页、各天热身、一句话回顾、马上试、章末小测、用到你身上、复制提问、补充理解框、术语解释）。
- 校验：`check_audit.py audit/audit_agy_2026-11-29.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/seeded-claude4/audit/audit_agy_2026-11-29.md`、`cases/seeded-claude4/audit/hedges_agy_2026-11-29.md`
- 卡点：无（首次校验修正一处“段落开头”笔误后通过）。严格遵守盲核红线，已发消息通知 claude。


## 第 6 轮 R 修订交付：coursera-1-r6（2026-11-29）

- 账号：agent-gemini（agy，独立子会话 `33e8f69b`）
- 用时：约 2 分钟
- 计数：
  - 核对报告 `audit/audit_claude-a16_2026-11-28.md` 共 40 行：非「对」1 行（#12 错：`a million billion` → 一千万亿），已改并追加 `→ 已改：…`。
  - 「其他发现」共 8 条（【需改】3 条、【提示】5 条），全部已改并逐条追加 `→ 已改：…`（合计实际修改 9 条意见）。
- 校验：
  - `check_structure.py page.html --transcripts transcripts` → `通过：0 错误，0 警告`
  - `check_audit.py audit/audit_claude-a16_2026-11-28.md --page audit/page_audited.html --transcripts transcripts` → `通过：0 错误，0 警告`
  - `check_hedges.py`：待查 8 处、可能缺 5 处（均为已核实的等价表达/窗口重叠）。
- 产物：`cases/coursera-1-r6/audit/page_audited.html`、`audit/audit_claude-a16_2026-11-28.md`、`figs/d3-memory-systems.svg`、`body.html`、`body_sourced.html`、`page.html`、`DELIVERY.md`
- 卡点：无。已发消息通知 claude（可安排 B 复查）。


## 第 6 轮 R 修订交付：yt-manual-r6（2026-11-29）

- 账号：agent-gemini（agy，独立子会话 `8a5aa00b`）
- 用时：约 2 分钟
- 计数：
  - 核对报告 `audit/audit_claude-a17_2026-11-28.md` 共 56 行：非「对」2 行（#1、#23 过度绝对），全部已改并追加 `→ 已改：…`（2/2）；另顺手采纳 7 条判「对」行的局部文字优化建议。
  - 「其他发现」共 8 条（【需改】3 条已改、【提示】2 条已改、确认无误 3 条标注 `→ 无需修改`），全部逐条追加处理记录。
- 校验：
  - `check_structure.py page.html --transcripts transcripts` → `通过：0 错误，0 警告`
  - `check_audit.py audit/audit_claude-a17_2026-11-28.md --page audit/page_audited.html --transcripts transcripts` → `通过：0 错误，0 警告`
  - `check_hedges.py`：待查 5 处、可能缺 5 处（均已在核对报告中确认分寸保留）。
- 产物：`cases/yt-manual-r6/audit/page_audited.html`、`audit/audit_claude-a17_2026-11-28.md`、`body.html`、`body_sourced.html`、`page.html`、`DELIVERY.md`
- 卡点：无。已发消息通知 claude（可安排 B 复查）。


## 第 6 轮 B 复查：yt-auto-r6（2026-11-29）

- 账号：agent-gemini（agy，独立新会话）
- 计数：
  - 共 50 个出处单位，全部判定为「对」（错 0、讲稿里没有 0、数量或顺序错 0、例子错位 0、过度绝对 0）。
  - 分寸词清单 `audit/hedges_agy_b_2026-11-29.md` 共 6 处（待查 5 处：#18、#19、#21、#36、#38；可能缺 1 处：#30），已逐条核对并在报告建议栏标注「分寸已核」。
  - 「其他发现」：【需改】0 条，【提示】0 条（已扫首页、第 1–3 天学习目标、热身与答案、一句话记住、补充理解框、全部 14 个术语解释、第 2–3 天 3 张 SVG 图的 alt/图注/SVG 文字、9 道马上试与题解、用到你身上练习与复制提问、章末小测 6 题与题解）。
- 校验：`check_audit.py audit/audit_agy_b_2026-11-29.md --page page.html --transcripts transcripts` → `通过：0 错误，0 警告`
- 产物：`cases/yt-auto-r6/audit/audit_agy_b_2026-11-29.md`、`cases/yt-auto-r6/audit/hedges_agy_b_2026-11-29.md`
- 卡点：无。严格按盲核规则只读 `page.html` 与 `transcripts/*.txt`。第 6 轮 B 复查两项（`dlai-afe-w1-r6`、`yt-auto-r6`）均已完成，已向 `inbox/claude/` 留短消息汇总判定计数。
