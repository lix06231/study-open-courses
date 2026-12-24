# 测试章节候选（YouTube / B 站）

> 筛选条件：每章 3–8 段视频、合计 30–70 分钟、教学类内容、英文或中文。
> 更新日期：2026-11-26（已同步 claude 云电脑抓取结果与第 1 轮选课定案）。

---

## 案例 1：`yt-manual`（YouTube · 人工字幕，第 1 轮使用）

- **课程名**：3Blue1Brown — Neural Networks（深度学习系列）
- **播放列表**：`https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi`
- **选取章节**：第 1–4 集（共 4 段视频，合计 **62 分 18 秒**）
  1. `18:40` · But what is a neural network? | Deep learning chapter 1 · `https://www.youtube.com/watch?v=aircAruvnKk`
  2. `20:33` · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · `https://www.youtube.com/watch?v=IHZwWFHWa-w`
  3. `12:47` · Backpropagation, intuitively | Deep Learning Chapter 3 · `https://www.youtube.com/watch?v=Ilg3gGewQ5U`
  4. `10:18` · Backpropagation calculus | Deep Learning Chapter 4 · `https://www.youtube.com/watch?v=tIeHLnjs5U8`
- **选它理由**：结构完整（从网络结构、梯度下降到反向传播构成完整一章），教学节奏清晰，含人工英文字幕。
- **抓取与转换状态**：
  - 本机 IP 触发 `yt-dlp` 人机校验；已由 claude 经云电脑 Chrome 从页面讲稿面板抓取至 `fixtures/yt-manual/`；
  - 已由 agy 用 `normalize_transcript.py`（`--source manual`）转为统一格式，存放在 `lanes/agy/cases/yt-manual/transcripts/`。

---

## 案例 2：`yt-auto`（YouTube · 仅自动字幕，第 1 轮使用）

- **课程名**：Codebasics — Deep Learning Tutorials（TensorFlow 2.0, Keras & Python）
- **播放列表**：`https://www.youtube.com/playlist?list=PLeo1K3hjS3uu7CxAacxVndI4bE_o3BDtO`
- **选取章节**：第 1、2、3、4、6 集（共 5 段视频，合计约 **39 分钟**；跳过第 5 集安装教程）
  1. `3:39` · Introduction | Deep Learning Tutorial 1 · `https://www.youtube.com/watch?v=Mubj_fqiAv8`
  2. `5:25` · Why deep learning is becoming so popular? | Deep Learning Tutorial 2 · `https://www.youtube.com/watch?v=yfsTZbwgMSE`
  3. `16:49` · What is a neuron? | Deep Learning Tutorial 3 · `https://www.youtube.com/watch?v=VhRtaziEWd4`
  4. `11:01` · Neural Network Simply Explained | Deep Learning Tutorial 4 · `https://www.youtube.com/watch?v=ER2It2mIagI`
  5. `2:17` · Pytorch vs Tensorflow vs Keras | Deep Learning Tutorial 6 · `https://www.youtube.com/watch?v=z-ZR_8BZ1wQ`
- **选它理由**：原候选 Corey Schafer Python OOP 经云电脑核实含有人工英文字幕（`en:manual`），不符合 `yt-auto` 条件；改用本课程，实测仅有自动字幕（`asr`），包含术语与代码名词，适合检验 `source: auto` 下的写作与核对。
- **抓取与转换状态**：
  - 已由 claude 经云电脑 Chrome 从页面讲稿面板抓取至 `fixtures/yt-auto/`；
  - 已由 agy 用 `normalize_transcript.py`（`--source auto`）转为统一格式，存放在 `lanes/agy/cases/yt-auto/transcripts/`。

---

## 案例 3：`bili-cc`（B 站，**第 1 轮暂缓**）

- **课程名**：Crash Course Computer Science（计算机科学速成课）
- **视频合集**：`https://www.bilibili.com/video/BV1EW411u7th`（第 1–5 集，合计 54 分 38 秒）
- **实测结论**：
  - B 站 CC 与 AI 字幕均要求登录后才可查询；
  - 经云电脑核实，该合集前 5 集仅有 B 站 AI 字幕（`ai-zh`），无 UP 主上传的人工 CC 字幕；
  - 用户决定暂不登录 B 站，**本案例不进入第 1 轮评测**（见 `fixtures/bili-cc/README.md`）。
