# 拆天表

课程：Codebasics · Deep Learning Tutorials（YouTube，自动字幕），原课第 1–4 集和第 6 集，共 38:42。
按每分钟约 100 汉字估算，总计约 3900 字，拆 3 天，每天“今天学”1200–2500 字。

| 天 | 视频 | 时长 | 估算字数 | 每段大概讲什么 | 最容易混淆的一点（马上试考它） |
| --- | --- | --- | --- | --- | --- |
| 1 | 01 第 1 集 介绍；02 第 2 集 为什么火 | 3:33 + 5:22 = 8:55 | 约 1300（偏密写） | 01：系列面向谁、前置要求、用 Keras+TensorFlow、电脑与 GPU。02：神经网络概念早就有；编号三条原因（数据量、硬件、Python 与开源生态）+ 云 + AI 热潮 | 讲者认为“可能最重要”的原因是 Python 与开源生态，不是数据或 GPU；云和 AI 热潮是编号之外补充的 |
| 2 | 03 第 3 集 什么是神经元 | 16:40 | 约 2000 | 保险数据集；线性回归 + 0.5 分界的离群点问题；sigmoid 公式与作用；两步=逻辑回归；m、b 真实值与 35/43 岁例子；神经元=线性部分+激活函数；多特征、权重、偏置 | sigmoid 不是直接输入年龄，而是对第 1 步 y=mx+b 的结果做变换；0.5 是分界 |
| 3 | 04 第 4 集 神经网络；05 第 6 集 框架 | 10:58 + 2:09 = 13:07 | 约 1700 | 04：考拉识别团队类比、输入/隐藏/输出层、随机猜→主管→误差反向传递→调权重、人脑类比、“最有趣的是训练本身”。05：PyTorch/TensorFlow/CNTK/Keras 的关系 | 讲者说最有趣的不是分工汇总（像分布式计算），而是网络自己找出子任务；Keras 是封装不是完整框架 |

- 没有可选视频。原课第 5 集不在本章材料里，正文按原课集数称呼，出处标记用文件序号 05 = 第 6 集。
- 图：第 2 天画 sigmoid S 形曲线示意和“两步”神经元示意；第 3 天画考拉团队网络。均为看不到画面、按讲述绘制。

## 听写问题

| 视频 | 时间 | 字幕原文 | 处理 |
| --- | --- | --- | --- |
| 01 | 1:21 | Kira's | Keras，正文用正确写法 |
| 01 | 1:21 | PI torch | PyTorch |
| 01 | 2:29 | Titan r-tx / RDX | Titan RTX |
| 01 | 2:37 | YouTube Fork / chops | work / jobs |
| 01 | 1:04 | you don't need any - computer | 中间词缺失，正文只写“一台还不错的电脑”，不写缺词 |
| 01 | 3:11 | III is to work for any video | 疑为 I used to work for Nvidia；正文不依赖，改用 02 1:50 明确的说法 |
| 01 | 3:18 | Wester was | 疑为 drivers；正文写“设备驱动团队”（字幕已有 device driver programming team） |
| 01 | 3:25 | using the CPU | 上下文疑为 GPU；正文不依赖这句 |
| 02 | 0:24 | idea adoption | 疑为 IT adoption；正文只写“用软件管理业务、有手机 App” |
| 02 | 2:07 | tensorflow processing unit | 讲者原话，正文照写并在补充框说明官方名称 |
| 02 | 2:15 | learn a deep learning job | 疑为 run |
| 02 | 4:50 | are not following | 疑为 now following；正文不依赖 |
| 03 | 11:14 | 40 T 43 | 按 0.57 验算应为 43，正文写 43 岁，补充框说明验算 |
| 03 | 13:21 | 0.08、0.2 / Oh point zero forty two point zero zero eight | 数字听不清，正文不写具体权重数字 |
| 04 | 2:07 起 | shakib / sakib / saket / sakhib | 正文统一写 Shakib |
| 04 | 2:16 起 | serena / saturna / serenade | 正文统一写 Serena |
| 04 | 3:53 | chain | 人名拿不准，正文写“另一位同学负责尾巴” |
| 05 | 1:03 | paper install keras | pip install keras |

## 自检备注（阶段 6 写进交付说明）

- 浏览器自检跳过：本环境的 Playwright 浏览器连不到本机 http.server，且禁止 file://。
- check_hedges 剩余标记均已逐条判断，理由见写作者报告（#18/#19/#21/#36 为窗口溢出到相邻段，#38 的 some kind of 已写作“某种”，#30 的两处 kind of 是“这类”的意思）。
