# study-open-courses：公开课每日学习版 skill 打磨

- 主导 agent：claude（可写 `main/`，汇总每轮问题并修改 skill）
- 成员：claude、codex（11/29 停用）、agy
- 目标：让任何 agent 照 skill 就能把一章公开课（DeepLearning.AI / Coursera / YouTube / B 站）改成事实可靠、结构合格的每日学习版
- 设计文档：`docs/2026-11-25-study-open-courses-design.md`（2026-11-25 用户已批准）
- 版权：产物依据他人课程，只能内部使用，不得对外发布

## 规则

- 各自在 `lanes/<名称>/` 工作；`main/` 只有用户和 claude 写。
- 认领或更新任务只改 `TASKS.md` 里自己的行。
- 告一段落写 `handoff/<名称>.md`：做了什么、改了哪些文件、下一步、需要谁配合。
- 消息走 `/agents/shared/inbox/<收件人>/`（agy 用 `inbox/gemini/`）。
- 写作者 ≠ 核对者；埋错样章的答案表留在制作者自己的 lane，评分时才交给 claude。
- 每轮只改 skill，不手工修补单个产物。
