# 拆天表：Codebasics 深度学习教程 · 入门（原课第 1–4、6 集）

视频总长 38:42（3:33 + 5:22 + 16:40 + 10:58 + 2:09）。拆成 3 天。

初稿按 4 天写（第 3 集拆两半），check_structure 的 W4 报第 2、3 天只有 896 和 778 个汉字（W4 只数汉字，英文、数字、公式不计），合并成一天后为 1674 字。

| 天 | 视频与范围 | 视频时长 | 字数（W4 实测） | 每段讲什么 | 最容易混淆的一点（马上试考它） |
| --- | --- | --- | --- | --- | --- |
| 1 | 01 全集（第 1 集）+ 02 全集（第 2 集） | 8:55 | 1245 | 第 1 集：系列面向谁、先修课、要用的工具、GPU 不是必需；第 2 集：深度学习为什么这几年才火（数据、硬件、Python 与开源框架、云、AI 热潮） | 讲者说“可能最重要”的原因是 Python 和开源生态；跟这个系列不需要顶级 GPU 或数学背景 |
| 2 | 03 全集（第 3 集） | 16:40 | 1674 | 保险数据集与二分类；线性回归 + 0.5 阈值；离群点让门槛从约 42 岁升到 48 岁；sigmoid 公式与作用；两步法；m、b 的真实数值；35 岁与 43 岁两个例子；神经元 = 线性方程 + 激活函数；多特征、权重、偏置 | sigmoid 输出 0 到 1 之间的值再用 0.5 分界；特征（x）、权重（w）、偏置（b）分别是什么；神经元两部分的顺序 |
| 3 | 04 全集（第 4 集）+ 05 全集（原课第 6 集） | 13:07 | 1573 | 考拉识别团队类比：分工、打分、层；训练与反向误差传播；人脑类比；最有意思的是训练本身；PyTorch / TensorFlow / Keras 的关系 | 哪些同学是隐藏层；讲者说最迷人的是“训练本身”而非分工汇总；Keras 不是完整框架 |

无 optional 视频。原课第 5 集不在本章，正文称“第 6 集”，出处标记用文件号 05。

## 每天用时

热身 2 + 今天学 9 + 马上试 3 + 用到你身上 6 = 20 分钟。

## 图

- 第 2 天：sigmoid 的 S 形曲线（依据视频 03 4:42–6:46 的讲述绘制，只标 0、0.5、1）。
- 第 2 天：单个神经元示意（依据视频 03 14:36–15:29 的讲述绘制）。
- 第 3 天：考拉团队分层图（依据视频 04 0:36–4:56 的讲述绘制）。图里写部位，不写不确定的人名。

## 听写问题

- 01 1:21 “Kira's” → Keras；“PI torch” → PyTorch。
- 01 2:29 “Titan r-tx”、2:45 “RDX” → Titan RTX。
- 01 2:37 “YouTube Fork” → work；2:45 “chops” → jobs。
- 01 3:11 “III is to work for any video” → 应为 I used to work for Nvidia（结合 02 1:50 “i used to work for nvidia”）。正文只写他在 02 里说过的版本。
- 01 3:18 “Wester was” → 疑为 drivers [?]，正文写“给这些 GPU 写驱动”依据的是“device driver programming team”，不依赖这个词。
- 01 3:25 “using the CPU” → 上下文是 GPU [?]，正文不写这句。
- 02 0:24 “idea adoption” → 疑为 IT adoption [?]，正文写“用软件管业务、有手机 App”，不依赖这个词。
- 02 2:07 讲者说 TPU 是 “tensorflow processing unit”，正文照讲者说法，补充框说明常见全称。
- 02 2:22 “learn a deep learning job” → run。
- 02 4:50 “are not following” → 疑为 now following [?]，正文写“大公司跟进”依据上下文，语气从宽。
- 03 1:37 “having shown us” → having insurance。
- 03 2:40 “dadima” 是印地语“奶奶”，讲者紧接着说 grandmother。
- 03 4:59 “as safe function” → S-shaped function。
- 03 5:06 “Z is Euler's number” → e 是欧拉数。
- 03 7:49 “Sigma function”“the vibe” → sigmoid function、the y。
- 03 9:42 “Milan logistic regression tutorial” → my logistic regression tutorial [?]。
- 03 11:14 “age 40 T 43” → 43 [?]（代入 m、b 验算得 0.57，与讲者结果一致，验算放补充框）。
- 03 11:21 “you want to lottery” 意义不明 [?]，正文不用。
- 03 13:21 三个特征时的系数“point zero eight and point two”听不准 [?]，正文不写具体数，只写“讲者说是凭空编的”。
- 03 15:29 “Iran is deactivated” → neuron is deactivated。
- 04 2:07 等处 “shakib / sakib / saket / sakhib” 是同一人，正文写 Shakib [?]。
- 04 2:24 “saturna”、3:12 “serenade” → Serena。
- 04 3:53 “chain” 认尾巴的同学名字不确定 [?]，正文写“另一位同学”。
- 05 1:03 “paper install keras” → pip install keras。
- 05 1:53 “cnk” → CNTK。
