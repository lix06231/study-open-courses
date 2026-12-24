# DeepLearning.AI（learn.deeplearning.ai）

状态：2026-11-25 在 AI for Everyone 第一周实测。

## 拿字幕

- 讲稿在课程页视频下方的 Transcript 面板里（按钮“Show transcript panel”），**要登录**，免费账号即可。面板右上角可切换语言，默认英文。
- 每行是一个“Jump to m:ss”按钮加一段文字。
- 视频时长显示在播放器上；侧边栏的“8m”是四舍五入，不能当时长用。

**方法 A：用户手动复制**。请用户在浏览器里打开面板，全选复制到文本文件，存成每行 `m:ss 文本` 的格式，然后交给 `normalize_transcript.py`（纯文本格式）。

**方法 B：云电脑浏览器（有 claude-box 时）**。用户在云电脑的 Chrome 里登录一次。之后可以通过 Chrome 的调试端口逐页打开课程页，点开面板，抽出每行的时间和文字。参考脚本的思路：
- 打开新标签页加载课程页 URL，等按钮 `button[aria-label="Show transcript panel"]` 出现后点击；
- 收集所有 `button[aria-label^="Jump to"]`，时间取自 aria-label，文字取自按钮后面的兄弟元素；
- 每段视频存一个文件，头两行写 `# 视频名 · 时长` 和 `# URL`。

不要索要或保存用户的密码、cookies。

## 出处链接

- 课程页 URL 格式：`https://learn.deeplearning.ai/courses/<课程>/lesson/<id>/<slug>`。
- **不支持**带时间跳转（实测加参数无效）。`href` 只放课程页 URL，显示时间，模板会加悬停提示“打开后拖到 X:XX”。

## 注意

- 课程内容版权属于 DeepLearning.AI，产物仅供内部使用。
- 讲稿是平台提供的人工字幕，`source: manual`。偶有听写小错（如“neuronet”），核对时以意思为准，不要当成写作者的错。
