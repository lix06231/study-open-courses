# bili-cc（暂缓）

- 课程：Crash Course Computer Science 计算机科学速成课（BV1EW411u7th）第 1–5 集。
- 2026-11-26 结论：
  - 这 5 集只有 B 站 **AI 字幕**（ai-zh），没有人工 CC 字幕；不登录查不到任何字幕。
  - 旧接口 `/x/player/v2` 会返回**别的视频**的 AI 字幕（第 2、4、5 集串台，见 `rejected/`），第 1 集无地址。必须用带 WBI 签名的 `/x/player/wbi/v2`（脚本：云电脑 `/workspace/dlai/bili_wbi.js`）。
  - 拿到字幕后必须校验：最后一条时间 ≤ 视频时长，开头内容与视频相符。
- `raw/03_boolean-logic.ai-zh.json`：第 3 集，已人工核对内容相符（“大家好，我是凯莉·安妮……”），可作 B 站 JSON 格式的转换样本。
- 用户决定暂不登录，B 站案例不进第 1 轮。需要时请用户在云电脑登录 B 站后重抓。
- 版权：仅供本项目内部测试。
