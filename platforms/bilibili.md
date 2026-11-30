# B 站（bilibili.com）

运行章节脚本时，在章节目录把 `skill_dir` 设为技能目录的实际路径。
状态：**已实测接口与限制，第 1 轮暂缓**（2026-11-26）。

## 拿字幕

1. **前置条件：CC / AI 字幕均需登录才能查到（已实测）**
   - 2026-11-26 实测确认：B 站对未登录游客隐藏了所有 CC 字幕与 AI 字幕。未登录状态下 `yt-dlp --list-subs` 仅见弹幕 `danmaku xml` 并报 `WARNING: [BiliBili] Subtitles are only available when logged in.`；Playwright 未登录播放页字幕菜单显示 **“登录可享”**。
   - **因此“不登录用 `yt-dlp` 拿 B 站 CC 字幕”不可行**。如需抓取，必须由用户在云电脑（`claude-box`）或本地浏览器登录 B 站账号后获取（**禁止在项目或仓库中写入 cookies、SESSDATA 或密码**）。

2. **接口选择与 WBI 签名（关键）**
   - **禁止使用旧接口 `/x/player/v2`**：实测发现旧接口会**串台**，返回别的视频的 AI 字幕（例如 `BV1EW411u7th` 第 2、4、5 集返回了其他视频字幕，第 1 集无字幕地址）。
   - **必须使用带 WBI 签名的 `/x/player/wbi/v2`**：签名思路参考云电脑 `/workspace/dlai/bili_wbi.js`（先调 nav 接口取 `img_key` + `sub_key` → 按固定混排表重排生成 `mixin_key` → 对查询参数加 `wts` 后拼接并计算 `md5` 得到 `w_rid`）。
   - 查看分集标题与各 P 时长可通过公开接口 `https://api.bilibili.com/x/web-interface/view?bvid=<BV号>`（需带常见 `User-Agent`）。

3. **拿到字幕后的硬性校验**
   - 无论通过接口还是 `yt-dlp` 拿到字幕 JSON 后，必须做两项校验，**不通过就丢弃**：
     1. **时长校验**：字幕最后一条的 `to` 时间 ≤ 该集视频总时长；
     2. **内容校验**：开头几句文本与该集视频实际内容相符（防止串台）。

4. **转为统一格式**
   转换脚本支持 B 站字幕 JSON（`{"body":[{"from":...,"to":...,"content":"..."}]}`）：
   ```bash
   python3 "$skill_dir/scripts/normalize_transcript.py" <原始字幕.json> -o transcripts/NN_<slug>.txt \
     --platform bilibili --course "<课程名>" --video "<视频名>" --url "<视频URL>" \
     --source auto --language zh
   ```

## 如何判断人工 CC 字幕还是 AI 字幕 / 硬字幕

- **AI 字幕**（如轨道 `ai-zh`）：由 B 站语音识别生成，转换时必须设 `--source auto`（注意听写误差与断句问题）。
- **UP 主上传的 CC 字幕**（如 `zh-CN`、`en-US`）：转换时设 `--source manual`。
- **硬字幕（压制在画面里）**：即便登录后也无软字幕轨道，无法通过字幕接口获取文字稿。

## 已知的坑

- **未登录拿不到任何 CC/AI 字幕**：不要尝试无登录抓取。
- **旧接口 `/x/player/v2` 串台**：必须走 `/x/player/wbi/v2` 并做“时长 + 开头内容”硬性校验。
- **不少公开课合集只有 AI 字幕、没有人工 CC 字幕**：例如 `BV1EW411u7th`（计算机科学速成课）前 5 集实测只有 `ai-zh` AI 字幕。
- **多 P 合集**：`yt-dlp` 默认会抓整套合集，只测单集时需加 `--no-playlist` 或 `--playlist-items`。

## 出处链接（已实测时间跳转）

- 单 P 视频：`https://www.bilibili.com/video/<BV号>?t=<整数秒>`
- 多 P 视频：`https://www.bilibili.com/video/<BV号>?p=<分集号>&t=<整数秒>`
- **实测结果**：2026-11-25 使用 Playwright 打开 `https://www.bilibili.com/video/BV1EW411u7th?p=2&t=120`，页面准确切到第 2 P 并从 `02:07`（`currentTime: 126.7s`）起播，**支持带纯秒数参数的精确时间跳转**（已有 `?p=N` 时用 `&t=秒` 拼接，不能用 `#t=`）。

## 注意

- 课程内容与字幕组译文版权归原作者/UP 主所有，产物仅供内部使用。
