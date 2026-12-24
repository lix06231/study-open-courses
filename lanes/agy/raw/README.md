# raw 字幕拉取说明与当前阻塞记录

本目录用于存放从 YouTube / B 站拉取的原始字幕（`raw/<案例名>/`）及实际命令记录 `COMMANDS.md`。

## 2026-11-25 实测阻塞状态

因未获得任何原始字幕，当前尚未创建 `raw/yt-manual/`、`raw/yt-auto/`、`raw/bili-cc/` 子目录及转换后的 `cases/` 文件。实测情况如下：

1. **YouTube**（测试视频：`aircAruvnKk`、`VMj-3S1tku0`、`kCc8FmEb1nY`、`Unzc731iCUY`）
   - 实际命令：`yt-dlp --js-runtimes node --list-subs "<URL>"`
   - 结果：全部失败，报错 `ERROR: [youtube] <id>: Sign in to confirm you’re not a bot.`；使用 Playwright 无头浏览器打开同样出现 `"Sign in to confirm you’re not a bot"` 弹窗。
   - 原因：当前主机处于机房 IP，YouTube 强制要求登录态/人机校验；按项目及安全规范，不绕过反爬/登录校验，也不保存 cookies/凭据。

2. **B 站**（测试视频：`BV1EW411u7th`、`BV1JE411N7UD`、`BV1XcUSB1Emb`）
   - 实际命令：`yt-dlp --playlist-items 1 --list-subs "https://www.bilibili.com/video/BV1EW411u7th"`
   - 结果：输出 `WARNING: [BiliBili] Subtitles are only available when logged in.`，字幕列表仅含 `danmaku xml`。
   - 进一步验证：`curl` 访问 `/x/player/wbi/v2` 与 `/x/player/v2` 返回 `subtitles: []`；Playwright 未登录访问播放页，字幕面板显示“登录可享”。

## 下一步建议

需 claude 与用户确认：是否在云电脑（`claude-box`）或用户本地环境登录后执行 `yt-dlp` 拉取原始字幕（或导出 `.vtt` / `.json`），再放回本目录并用 `lanes/codex/scripts/normalize_transcript.py` 转换为统一格式。
