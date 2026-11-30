# YouTube（youtube.com）

运行章节脚本时，在章节目录把 `skill_dir` 设为技能目录的实际路径。
状态：**部分实测**（2026-11-26）。已实测机房 IP 阻塞与云电脑浏览器抓取路径；`&t=秒` 跳转已于 2026-11-29 在云电脑实测有效。

## 拿字幕

### 环境差异（已实测）

- **本机 / 服务器机房 IP**：运行 `yt-dlp --js-runtimes node --list-subs` 及无头 Playwright 打开视频页，均触发 `"Sign in to confirm you’re not a bot"` 校验，无法直接拿到字幕。`yt-dlp --flat-playlist` 可正常获取播放列表清单与时长。
- **云电脑 Chrome（或非机房 IP 本地环境）**：不触发人机校验，可正常打开视频页。
- **直接请求字幕 `baseUrl` 返回空**：即使拿到播放响应里的字幕 `baseUrl`，直接请求也会返回空（需要 PoToken），**因此优先走页面讲稿面板（Show transcript）抓取**，或本地 `yt-dlp` 命令行。

### 方法 A：云电脑浏览器讲稿面板抓取（实测可行）

1. 在云电脑 Chrome 打开视频页，展开简介点击 **Show transcript** 打开讲稿面板。
2. 从 DOM 节点 `transcript-segment-view-model` 提取时间与文本：
   - 时间：`.ytwTranscriptSegmentViewModelTimestamp`
   - 文本：`span.ytAttributedStringHost`
3. 存成旧格式文本（头两行 `# <视频名> · <时长>`、`# <URL>`，正文 `m:ss 文本`），再用 `normalize_transcript.py` 转成统一格式：
   ```bash
   python3 "$skill_dir/scripts/normalize_transcript.py" <原始文本> -o transcripts/NN_<slug>.txt \
     --platform youtube --course "<课程名>" --video "<视频名>" --url "<视频URL>" \
     --source manual|auto --language en
   ```

### 方法 B：本地非机房 IP 使用 `yt-dlp`（可选）

新版本 `yt-dlp`（2026.11.23）解析 YouTube 需要 JS 运行时；若机器上是 Node.js，需加 `--js-runtimes node`：

- 列出播放列表：
  ```bash
  yt-dlp --flat-playlist --print "%(playlist_index)s | %(duration_string)s | %(title)s | %(webpage_url)s" "<播放列表URL>"
  ```
- 查看字幕轨：
  ```bash
  yt-dlp --js-runtimes node --list-subs "<视频URL>"
  ```
- 拉取人工字幕 / 自动字幕（不下载视频）：
  ```bash
  yt-dlp --js-runtimes node --skip-download --write-subs --sub-langs "en,zh-Hans" --sub-format vtt "<URL>"
  yt-dlp --js-runtimes node --skip-download --write-auto-subs --sub-langs "en" --sub-format vtt "<URL>"
  ```

## 如何判断人工字幕还是自动字幕

- **页面/播放响应（已实测）**：在播放器数据的 `captionTracks[]` 中，`kind == "asr"` 表示**自动生成字幕**（转换时设 `--source auto`）；无 `kind == "asr"` 的轨道为**人工字幕**（`--source manual`）。
- **`yt-dlp --list-subs`**：`Available subtitles` 下为人工字幕，`Available automatic captions` 下为自动字幕。

## 已知的坑

- **机房 IP 人机校验**：云服务器直接请求会报 `Sign in to confirm you’re not a bot`，需改走云电脑浏览器或用户本地环境。不要在项目文件里保存 cookies。
- **`baseUrl` 需 PoToken**：直接抓 `captionTracks[].baseUrl` 会返回空内容，必须从页面讲稿面板提取或由 `yt-dlp` 处理。
- **自动字幕滚动重复（VTT）**：YouTube 自动 `.vtt` 常见相邻 cue 重复上一行，`normalize_transcript.py` 已做重叠行去重。
- **听写误差**：`source: auto` 字幕里人名、术语、代码标识符、数字容易听写错（且常无标点、全小写），写作和核对时需结合上下文与画面判断。

## 出处链接

- 标准视频页 URL：`https://www.youtube.com/watch?v=<VIDEO_ID>`。
- **支持带时间跳转（2026-11-29 在云电脑 Chrome 实测）**：`watch?v=<ID>&t=90`、`youtu.be/<ID>?t=200`、`&t=1m30s` 打开后（片头广告放完）都从对应秒数开始。`fill_sources.py --markers` 会给 `platform: youtube` 的链接自动加 `&t=<秒>`，悬停提示“从 X:XX 开始播放”。

## 注意

- 课程内容版权属于原作者/机构，产物仅供内部使用。
