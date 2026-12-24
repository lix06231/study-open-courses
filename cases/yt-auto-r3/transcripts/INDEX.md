# 字幕时间索引

## 01 Introduction | Deep Learning Tutorial 1 (Tensorflow Tutorial, Keras & Python)（3:33）
https://www.youtube.com/watch?v=Mubj_fqiAv8

- 0:00 Python 深度学习入门，先有一点 Python、pandas、机器学习基础。
- 0:16 Python 播放列表建议先看前 16 段，pandas 建议前约 9 段。
- 0:32 机器学习可挑 SVM、决策树、线性回归等，项目可先略过。
- 1:04 普通电脑可用于入门。
- 1:21 计划使用 Keras、TensorFlow，是否用 PyTorch 尚未决定。字幕为 Kira's、PI torch [?]。
- 1:36 数学与统计概念会在课程需要时逐步补上。
- 2:07 用简单数据集，练习取决于讲者可用时间。
- 2:23 讲者感谢 NVIDIA 的 GPU 支持，并提到较重的任务。
- 3:04 笔记本也能跑入门内容。

## 02 Why deep learning is becoming so popular? | Deep Learning Tutorial 2 (Tensorflow2.0, Keras & Python)（5:22）
https://www.youtube.com/watch?v=yfsTZbwgMSE

- 0:00 讲者回忆 2003 年用 C++ 实现反向传播作为毕业年项目。
- 0:24 企业软件与移动应用积累业务交易数据。
- 0:48 社交媒体积累照片、喜好等数据，Twitter 情感分析是讲者的例子。
- 1:27 讲者比较自己的旧电脑和录课时的电脑，从数小时到几秒。
- 1:43 硬件进步与专用硬件，GPU 适合并行。2:15 对 TPU 全称的字幕说法 [?]。
- 2:36 Python 与开源生态，讲者视为可能最重要的原因。
- 3:33 PyTorch 和 TensorFlow 是讲者举的开源工具。
- 3:57 可租云服务器，入门不必先购置 GPU 或 TPU。
- 4:36 录课时的 AI 投资热潮及讲者对增长的看法。

## 03 What is a neuron? | Deep Learning Tutorial 3 (Tensorflow Tutorial, Keras & Python)（16:40）
https://www.youtube.com/watch?v=VhRtaziEWd4

- 0:00 以年龄预测是否买保险，介绍二分类。
- 0:51 建议复习逻辑回归，视频中也会讲原理。
- 1:27 横轴年龄、纵轴 0/1；以线性回归拟合直线。
- 2:33 用 85 岁举例，直线分数超过 1；用 0.5 分出两类。
- 3:10 第一张演示约 42 岁对应分界。
- 3:26 加入高龄且有保险的点，拟合线变化，有些数据被分错。
- 3:56 改动后的演示分界约 48 岁。
- 4:11 换 S 形曲线来减少示例中的部分错分，仍可能错分。
- 4:42 sigmoid 的形状。字幕把 sigmoid 与 logit 并提 [?]。
- 5:06 公式 1/(1+e 的负输入次方)，e 约为 2.71。
- 5:40 大正输入得到接近 1 的值，大负输入接近 0；讲者以 200 举例。
- 7:00 两步示意：线性式 y=mx+b，再把 y 送入 sigmoid。
- 8:14 对照二分类的 0/1 和房价回归的连续值。
- 8:55 示例以 0.5 区分两类。
- 9:18 系数约 0.042，截距约 −1.53；讲者说来自保险数据示例。
- 10:35 35 岁与 43 岁的预测，讲者给 0.48 和 0.57；0.48 归属哪一步的字幕含糊 [?]。
- 11:28 单个神经元的两部分：线性式与激活函数。
- 11:51 讲者借灯的开关解释分类决定。
- 12:25 年龄是输入特征，可加入收入和教育程度。
- 13:21 两个新增系数是讲者临时举例。
- 13:39 权重乘对应特征，再累加并加偏置。
- 14:36 三项输入可进入同一个神经元。
- 15:13 sigmoid 输出与 0.5 比较，讲者说明边界值归入正类。
- 15:51 讲完单神经元概念，预告 TensorFlow 实作。

## 04 Neural Network Simply Explained | Deep Learning Tutorial 4 (Tensorflow2.0, Keras & Python)（10:58）
https://www.youtube.com/watch?v=ER2It2mIagI

- 0:08 学生合作识别图像中的考拉，先假设已训练。
- 0:36 分工看眼睛、鼻子，以 0 到 1 给分。
- 1:28 给狮子图片时，负责眼睛的同学给 0.03。
- 2:07 加入耳朵，眼、鼻、耳分数交给负责脸的学生。
- 2:41 鼻子显眼，示意公式给鼻子更大权重。
- 3:12 考拉例的脸分 0.79，狮子例 0.15。
- 3:44 腿和尾巴的分数交给负责辨认身体的学生。
- 4:00 脸和身体交给最后一位，示意公式给脸更大权重。
- 4:31 对应神经元、第一层、隐藏层、最后一层。
- 5:04 回到训练前，组内还不会做判断，开始猜测。
- 5:42 知道正确答案的监督者指出最后预测错了。
- 6:08 反馈从最终判断者传回脸和身体，再传给前面的同学。
- 6:38 讲者称其为反向误差传播，组员据反馈调整权重。
- 6:52 以很多图片反复练习，小组逐渐改善。
- 7:47 提到导数，推荐另一个视频补数学。
- 8:03 用学骑车比喻反复试错。
- 9:00 先回看明确分工的协作，再设想任务没有预先分配。
- 9:57 讲者借复杂数据说明让网络学习特征的动机。
- 10:35 预告之后的网络与 TensorFlow 代码。

## 05 Pytorch vs Tensorflow vs Keras | Deep Learning Tutorial 6 (Tensorflow Tutorial, Keras & Python)（2:09）
https://www.youtube.com/watch?v=z-ZR_8BZ1wQ

- 0:00 录课时讲者对比 PyTorch、TensorFlow，并提及 CNTK。
- 0:23 当时以封装说明 Keras，列 TensorFlow、CNTK、Theano。
- 1:03 以单独使用 Keras 的片段为例。安装字幕 paper install [?]，正文不转写命令。
- 1:12 介绍 TensorFlow 2.0 内的 Keras。
- 1:29 本系列从 TensorFlow 用 Keras，无须另装独立 Keras。
- 1:44 此前独立 Keras 示例的后端可换，课程不展开。
- 2:01 重申本系列使用 TensorFlow 内的 Keras。
