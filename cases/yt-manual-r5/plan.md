# 拆天计划：3Blue1Brown《Neural Networks》第 1–4 章

- 课程：3Blue1Brown - Neural Networks（YouTube，4 段人工英文字幕）
- 目标：4 天学完，每天总用时 19–20 分钟，其中「今天学」8–9 分钟（1200–2500 汉字）。

| 天 | 视频 | 时长 / 英文词数 | 主题 | 最易混淆点（马上试考点） |
| --- | --- | --- | --- | --- |
| 第 1 天 | `01_but-what-is-a-neural-network-deep-learning-chapter` | 18:25 / 3303 词 | 神经元、网络结构、权重与偏置、Sigmoid 与 ReLU | 激活值是 0 到 1 的数；13,000 是总参数（权重+偏置）；现代网络常用 ReLU 而非 Sigmoid |
| 第 2 天 | `02_gradient-descent-how-neural-networks-learn-deep-le` | 20:07 / 3569 词 | 代价函数、梯度下降、局部极小值与隐藏层真相 | 梯度指向“最陡上坡”，负梯度才是下山方向；隐藏层实际并未学出整齐的边缘和圆环 |
| 第 3 天 | `03_backpropagation-intuitively-deep-learning-chapter-` | 12:15 / 2199 词 | 反向传播的直觉、三条调整路径与随机梯度下降 | 不能直接改激活值，只能调权重和偏置；小批量（mini-batch）不是精确梯度但更快 |
| 第 4 天 | `04_backpropagation-calculus-deep-learning-chapter-4` | 9:34 / 1656 词 | 链式法则求偏导与多层多神经元下标推广 | 上标 `(L)` 是层号不是次方；对上一层激活值求导要把多条路径相加 |

## 字幕核对与听写说明
- 四份字幕均标为 `source: manual`。
- `02` `[19:20]` 处嘉宾口误/字幕作 `local maxima`（上下文指代优化谷底/局部极小值），正文不依赖该处字面词。
- `04` `[1:32]` 处字幕作 `a^(L - y) squared`（语音转写括号位置偏差，后文 `[4:07]` 导数明确给出 `2(a(L)-y)`），正文按 `(a^(L) - y)^2` 书写。
