# DELIVERY：yt-manual-r3

- **课程与章节**：3Blue1Brown - Neural Networks（第 1–4 集：But what is a neural network? / Gradient descent, how neural networks learn / Backpropagation, intuitively / Backpropagation calculus）
- **天数与每天用时**：共 4 天
  - 第 1 天：约 20 分钟（今天学 8 分钟）
  - 第 2 天：约 20 分钟（今天学 9 分钟）
  - 第 3 天：约 18 分钟（今天学 7 分钟）
  - 第 4 天：约 19 分钟（今天学 8 分钟）
- **字幕来源与类型**：YouTube 人工字幕（`source: manual`），已转为统一格式 `transcripts/01–04_*.txt`
- **核对者与核对结果**：
  - 核对者：`claude-a7`（核对报告：`audit/audit_claude-a7_2026-11-26.md`）
  - 核对清单共 49 行：判定为「对」47 行，非「对」2 行（#25、#27 均判为「过度绝对」），实际改动 2 处。
  - 「其他发现」共 7 条，实际改动 7 处（第 1 天热身答案、第 1 天激活值 0–1 补充理解框、第 1 天“想深入”Sigmoid 表达、第 2 天“想深入”论文结论拆写与加注、第 2 天“一句话记住”单例限定、第 2 天章末小测第 3 题解析程度限定、第 4 天“一句话记住”反向传递表述）。
- **验证结果**：
  - `check_structure.py page.html --transcripts transcripts --min 18 --max 20`：`通过：0 错误，0 警告`
  - `check_audit.py audit/audit_claude-a7_2026-11-26.md --page audit/page_audited.html --transcripts transcripts`：`通过：0 错误，0 警告`
- **已知遗留问题**：无。
- **使用声明**：本每日学习版页面依据 3Blue1Brown 公开课视频及字幕内容整理改写，仅供内部学习与评测使用。
