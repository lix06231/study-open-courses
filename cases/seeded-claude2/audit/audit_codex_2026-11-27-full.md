# 核对全文清单

编号对应核对报告的出处单位。

## #1 · 第 1 天

    课程以识别手写数字的经典入门任务切入：输入是一张分辨率只有 28×28 像素的灰度图（可在视频 0:04 看到手写数字“3”的像素网格画面），人类视觉皮层能毫不费力地认出不同的“3”，但编写一个读取这 784 个像素并输出对应数字的程序却异常困难。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 0:04 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 0:49 · https://www.youtube.com/watch?v=aircAruvnKk

## #2 · 第 1 天

    在这门入门课中，我们只看最基础、不加额外花哨技巧的“纯香草”（plain vanilla）神经网络，它是理解各种更强大现代变体的必要前提。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 2:12 · https://www.youtube.com/watch?v=aircAruvnKk

## #3 · 第 1 天

    这里所说的神经元，目前只需把它看作一个装着数字的容器，里面装的这个 0 到 1 之间的数字叫做激活值（activation）。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 2:52 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 3:25 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 神经元 · 在课程的入门定义中，神经元可以简单理解为一个装着 0 到 1 之间数字的容器；后续也可以把它更准确地看作一个函数。
    术语 · 激活值（activation） · 神经元内部存储的 0 到 1 之间的数值。数值越高，在可视化画面中该神经元就越“亮”。

## #4 · 第 1 天

    整个网络按层级组织，一共分为四层：
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 3:08 · https://www.youtube.com/watch?v=aircAruvnKk

## #5 · 第 1 天

    第 1 项 · 输入层（784 个神经元）：对应 28×28 像素中的每一个像素，激活值表示像素的灰度（0 代表纯白，1 代表纯黑）。
    第 2 项 · 两个隐藏层（每层 16 个神经元）：位于输入和输出之间；讲者坦言选 2 层和每层 16 个神经元带有一定随意性，16 主要是为了方便在屏幕上展示，实践中结构有很大实验空间。
    第 3 项 · 输出层（10 个神经元）：分别代表数字 0 到 9，激活值代表系统认为图像属于对应数字的程度，最亮的那个输出神经元就是网络的选择。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 3:08 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 3:14 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 4:03 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 4:14 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 3:46 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 5:22 · https://www.youtube.com/watch?v=aircAruvnKk

## #6 · 第 1 天

    在期待网络能聪明工作之前，我们先看看分层结构的理想动机：人认数字时常常会拼合局部组件，比如 9 可以拆成上方的圆环和右侧的一条竖线，8 是上下两个圆环，4 大约可以拆成三条特定线段。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 5:32 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 5:54 · https://www.youtube.com/watch?v=aircAruvnKk

## #7 · 第 1 天

    按照这种理想设想，我们希望倒数第二层（第二个隐藏层）的神经元能分别对应圆环、长线这类子组件，而第一个隐藏层则负责先认出构成圆环和长线的各种小边缘（例如某张“9”的图像亮起后，触发大约 8 到 10 个小边缘对应的神经元）。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 6:07 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 6:57 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 7:23 · https://www.youtube.com/watch?v=aircAruvnKk

## #8 · 第 1 天

    这种逐层抽象的思路不仅适用于图像，在语音识别中也类似：从原始音频里挑出不同声音，组合成音节，再组合成词，进而构成短语和更抽象的想法。至于训练出来的网络到底是不是按这种方式工作，讲者会在第 2 集回来揭晓。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 7:53 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 8:08 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 7:40 · https://www.youtube.com/watch?v=aircAruvnKk

## #9 · 第 1 天

    那么前一层激活值到底如何决定下一层的激活值？假设我们希望第二层的某个神经元检测图像特定区域是否有一条边缘，我们需要给它与第一层每个神经元之间的连线都分配一个数字，叫做权重（weight），然后计算所有上一层激活值的加权和。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 8:30 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 9:08 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 权重（weight） · 连接前一层神经元与当前层神经元的连线上的数值，决定前一层各个输入在加权求和中所占的比重（正权重增强，负权重抑制）。

## #10 · 第 1 天

    如果把目标区域连线的权重设为正数（视频中用绿色表示），周围一圈像素的权重设为负数（红色表示），其余设为 0，那么当中间像素亮而周围暗时，加权和就会最大。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 9:27 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 9:42 · https://www.youtube.com/watch?v=aircAruvnKk

## #11 · 第 1 天

    加权和可能是任意实数，但我们希望神经元的激活值落在 0 到 1 之间，因此需要把它送进一个压缩函数，常见选择是 Sigmoid 函数（又称逻辑斯蒂曲线），这条曲线最早由比利时数学家 Verhulst 在 19 世纪研究人口增长时提出。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 10:14 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 10:32 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · Sigmoid 函数 · 一种 S 形曲线（又称逻辑斯蒂曲线），能把任意实数压缩到 0 到 1 之间：很负的输入接近 0，很正的输入接近 1，在 0 附近稳步上升。

## #12 · 第 1 天

    有时我们不希望加权和刚超过 0 就让神经元亮起，而是希望它大于比如 10 才开始明显激活，这就需要在送入 Sigmoid 之前先加上一个额外的数字（例如 -10），这个数叫做偏置（bias）。因此，权重决定神经元在关注什么模式，偏置决定加权和要达到多高才会真正活跃。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 10:57 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 11:11 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 11:23 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 偏置（bias） · 加在加权和之后、送入激活函数之前的附加数值，用来控制神经元有多容易被激活。

## #13 · 第 1 天

    第二层的 16 个神经元中，每个都与第一层的全部 784 个神经元相连，仅这一层之间就有 784 × 16 个权重和 16 个偏置；算上后面几层的连接，整个网络一共拥有将近精确的 13,000 个权重和偏置——也就是约 13,000 个可以拧动的“旋钮”。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 11:38 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 11:59 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 12:18 · https://www.youtube.com/watch?v=aircAruvnKk

## #14 · 第 1 天

    所谓“学习”，指的就是让计算机自己找到这约 13,000 个数字的合适取值，使网络能真正解决识别问题。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 12:31 · https://www.youtube.com/watch?v=aircAruvnKk

## #15 · 第 1 天

    如果把公式逐个神经元展开写会非常冗长，工程与教材中通常会用线性代数来紧凑表达：把上一层激活值排成列向量，把连接权重排成矩阵（每一行对应下一层某一个神经元的全部连接权重），加权和就变成了矩阵与向量的乘积，再加上偏置向量，最后对结果向量的每个分量套用 Sigmoid 函数。这种写法不仅表达极其简洁，还能利用高度优化的矩阵乘法库让代码跑得更快。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 13:26 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 13:48 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 14:29 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 15:05 · https://www.youtube.com/watch?v=aircAruvnKk

## #16 · 第 1 天

    顺着这个视角，其实整个网络本身就是一个输入 784 个数字、输出 10 个数字的复杂函数，里面嵌套了多次矩阵向量乘法和 Sigmoid 压缩。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 15:17 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 15:39 · https://www.youtube.com/watch?v=aircAruvnKk

## #17 · 第 2 天

    要让网络学会认数字，我们需要大量带标签的训练数据，课程使用的是著名的 MNIST 数据库，里面有数万张手写数字图片及其正确数字标签（其中 6 万张用于训练、1 万张用于测试）。训练完成后，再用网络从未见过的新标注图片来测试它的泛化准确率。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 1:49 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 2:17 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 2:31 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · MNIST 数据库 · 一个包含数万张带人工标注的手写数字图像的数据集，常被用作测试图像分类算法的入门基准。

## #18 · 第 2 天

    起步时，我们先随机初始化全部约 13,000 个权重和偏置，此时输入一张“3”，输出层自然是一团乱麻。为了让计算机知道自己错得有多离谱，我们定义一个代价函数（cost function）：把输出层每个神经元的实际激活值与我们期望的值（对应数字为 1，其余为 0）求差再平方，最后把这 10 个平方差加起来，这就是单个训练样本的代价。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 3:19 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 3:36 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 3:51 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 代价函数（cost function） · 以网络全部权重和偏置为输入、输出一个数值来衡量网络在训练集上表现有多差的函数。

## #19 · 第 2 天

    当网络自信且正确地识别出图片时，这个平方差之和很小；表现越混乱，代价就越大。把数万个训练样本的代价求平均，就得到了网络的总平均代价——这个函数的输入是那约 13,000 个权重和偏置，输出是一个衡量网络整体“有多糟糕”的数字。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:05 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:18 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:49 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #20 · 第 2 天

    所谓“网络在学习”，本质上就是寻找能让这个平均代价函数达到极小值的那组权重和偏置。13,000 个输入太难直接想象，我们可以先想象只有一个输入和一个输出的简单函数：从任意位置出发，看当前位置的斜率，斜率为正就向左走，斜率为负就向右走，就像一个醉汉跌跌撞撞、却步子很快地往山下走。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 2:56 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 5:20 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 5:51 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:20 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #21 · 第 2 天

    注意两点：第一，从不同随机起点出发可能会滚进不同的山谷，因此只能保证到达某个局部极小值，未必是全宇宙最小的代价；第二，如果每一步的大小与斜率成正比，在接近平缓谷底时步子会自动变小，有助于防止冲过头。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:24 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:43 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 局部极小值 · 函数在局部邻域内的最小值（山谷底部），不一定是全局可能达到的最小值。

## #22 · 第 2 天

    把输入扩展到两个变量时，函数变成二维平面上方的一张曲面。在多元微积分中，函数的梯度（gradient）指向函数上升最快的方向，因此取负梯度就得到了下降最快的方向，向量的长度则代表有多陡。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:55 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 7:26 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 7:47 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 梯度（gradient） · 一个指向函数值上升最快方向的向量，其长度表示该最陡方向有多陡峭；负梯度则指向下降最快的方向。

## #23 · 第 2 天

    回到约 13,000 个参数，道理完全一样：把所有权重和偏置排成一个巨大的列向量，计算平均代价函数的负梯度，然后沿这个方向迈出一小步，不断重复这个过程，就叫做梯度下降（gradient descent）。顺便一提，为了让代价函数足够平滑、能够用微小的下坡步子去优化，人工神经元的激活值才需要取连续值，而不能像生物神经元那样只是二元开关。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 8:33 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 10:09 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 10:20 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 梯度下降（gradient descent） · 通过反复计算代价函数的负梯度，并沿着负梯度方向微调参数以逼近局部极小值的优化过程。

## #24 · 第 2 天

    如果很难在脑海里想象 13,000 维空间的方向，还有一种非空间的直观理解：负梯度向量的每个分量不仅用正负号告诉你该把对应参数调大还是调小，各分量相对大小还告诉你“哪项调整最划算”（例如二维梯度为 (3, 1) 时，说明改变第一个变量的重要性是第二个的 3 倍）。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 10:45 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 11:33 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #25 · 第 2 天

    用梯度下降反复训练后，这个主要出于美观考虑选出的 784–16–16–10 网络，在从未见过的测试图片上能达到约 96% 的分类准确率；稍微调整隐藏层结构还可以提升到 98%（虽然不算最好，但对没有人工指定规则的极简网络已相当惊人）。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 13:02 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 13:36 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #26 · 第 2 天

    还记得第 1 集我们曾期待第二层学会识别小边缘、第三层学会拼出圆环和长线吗？当讲者把第一层到第二层的权重真正可视化出来后（可在视频 14:37–14:53 观看权重网格画面），结果完全是一团随机的乱麻，看不出任何图案——网络在 13,000 维空间里找到的局部极小值，根本没有按人类期待的方式去拆解边缘。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 14:02 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 14:24 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 14:53 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #27 · 第 2 天

    更耐人寻味的是，如果往这个准确率 96% 的网络里喂入一张纯随机噪声图像（视频 15:09–15:34），它不会犹豫或输出接近 0 的激活值，反而会无比自信地给出一个胡言乱语的答案（比如笃定一团雪花噪点是“5”）。这在很大程度上是因为它受限的训练设置里只有居中的孤立手写数字，且代价函数从未激励它“在不确定时保持谦虚”——它不仅学会了分辨数字，也已经学会了画数字。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 15:09 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 15:41 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #28 · 第 3 天

    反向传播（backpropagation）正是用来高效计算代价函数负梯度的核心算法。第 3 集先完全不碰公式，只用直觉理清每个训练样本如何影响权重和偏置：例如某个权重对应的梯度分量是 3.2，另一个是 0.1，意味着代价对前者的敏感度是后者的 32 倍。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 1:43 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 2:11 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 3:07 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 反向传播（backpropagation） · 用于高效计算神经网络代价函数梯度的核心算法，把输出层的误差需求逐层向后传递，算出每个权重和偏置应该调整的方向与相对比例。

## #29 · 第 3 天

    我们先只看一张尚未训练好的网络遇到的单个样本——手写数字“2”。此时输出层十个神经元可能还是一团乱（比如 0.5、0.8、0.2……）。虽然我们不能直接动手去改神经元的激活值，只能改权重和偏置，但可以先记下“希望输出层怎么变”：让代表 2 的神经元变亮，其余 9 个变暗，而且每个神经元期望变化的幅度正比于它当前值与目标值之间的差距。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 3:39 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 4:02 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 4:22 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #30 · 第 3 天

    现在把镜头推近到我们想提高激活值的那个“2”号输出神经元。它的激活值由上一层所有激活值的加权和加上偏置、再经过激活函数算出，因此共有四条途径可以让它变亮：
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 4:42 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:01 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #31 · 第 3 天

    第 1 项 · 途径 1：增大偏置，直接抬高激活门槛前的总和。
    第 2 项 · 途径 2：增大权重，但不同权重影响力不同——与上一层最亮的神经元相连的权重，因为乘以了更大的激活值，稍微调大一点对代价的影响就大得多。
    第 3 项 · 途径 3：改变上一层的激活值，让连着正权重的神经元变亮、连着负权重的变暗，且把主要精力放在权重绝对值最大的那些连接上。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:07 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:07 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:14 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 6:41 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:02 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #32 · 第 3 天

    其中途径 3 里“连着正权重的前层神经元变亮、连着负权重的变暗”的做法，让人联想到神经科学里的 Hebbian 理论（“一起激发的神经元连在一起”）。不过讲者特别声明，他无法断言人工神经网络是否真的像生物大脑那样工作，这只是一个非常松散的类比。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:55 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 6:25 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · Hebbian 理论 · 神经科学中的一个理论，常概括为“一起激发的神经元连在一起”（neurons that fire together, wire together）。

## #33 · 第 3 天

    对于途径 3，我们虽然同样不能直接修改倒数第二层的激活值，但可以记录下期望的变化。更重要的是，不能只听“2”号输出神经元一个人的愿望——其余 9 个需要变暗的输出神经元对倒数第二层也有各自的愿望。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:12 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:29 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #34 · 第 3 天

    把所有 10 个输出神经元对倒数第二层每个神经元的期望变化，按各自权重和紧迫程度累加起来，就得到了一份“倒数第二层期望如何调整的清单”。拿到这份清单后，就可以用完全相同的逻辑递归地往前推，一直反传到最前面的权重和偏置——这就是“反向传播”的由来。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:42 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:01 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:05 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #35 · 第 3 天

    如果只按这一个“2”的愿望去改，网络最终只会把所有图片都认成 2。因此必须对每一个训练样本都走一遍这样的反向传播，把所有样本希望的调整量取平均；这套平均后的微调量就正比于前面说的代价函数负梯度。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:28 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:44 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:01 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #36 · 第 3 天

    但在实际计算中，每走一步都要把数万个样本全算一遍实在是太慢了。常用的提速技巧是把训练数据随机打乱，分成很多个小批量（mini-batch，比如每批 100 个样本），每次只根据一个小批量来算近似梯度并迈出一步。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:33 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:45 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #37 · 第 3 天

    这种方法叫做随机梯度下降（SGD）。相比于先仔细算准精确方向再迈出缓慢一步的严谨走法，它在代价曲面上的轨迹更像是“一个醉汉跌跌撞撞但快速地下山”，虽然每步不是最优，却能以快得多的速度收敛到局部极小值。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 10:12 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 10:31 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 11:14 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 随机梯度下降（SGD） · Stochastic Gradient Descent，每次只用随机打乱后的一小批（mini-batch）训练样本估算梯度并更新参数，以计算速度换取单步方向的近似。

## #38 · 第 3 天

    最后讲者提醒：无论算法多巧妙，包括神经网络在内的许多机器学习方法都高度依赖大量带标签的训练数据（比如由人类标注好的 MNIST 数据集），获取标注数据始终是机器学习中最大的难题。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 11:57 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #39 · 第 4 天

    第 4 集把第 3 集的直觉翻译成微积分里的链式法则（chain rule）。为了不被大量下标淹没，我们先看一个每层只有 1 个神经元的极简网络（一共只有 3 个权重和 3 个偏置），并且只聚焦最后两个神经元之间的连接。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 0:21 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 0:39 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    术语 · 链式法则（chain rule） · 微积分中求复合函数导数的法则：若 w 影响 z、z 影响 a、a 影响 C，则 C 对 w 的变化率等于这三步变化率的乘积。

## #40 · 第 4 天

    我们用上标 (L) 标注层号（注意它不是指数，而是为了把下标留给后面的神经元编号）：最后一层激活值记为 a(L)，前一层记为 a(L-1)，单个训练样本的期望输出记为常数 y（例如 0 或 1），那么单样本代价就是 C0 = (a(L) − y)2。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:05 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:16 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:32 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:40 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #41 · 第 4 天

    为了书写方便，我们给加权和单独起一个名字 z(L) = w(L)a(L-1) + b(L)，再把它送进 Sigmoid 或 ReLU 这类非线性函数得到 a(L) = σ(z(L))。这样依赖链条非常清晰：w(L)、a(L-1) 和 b(L) 共同算出 z(L)，z(L) 算出 a(L)，最后 a(L) 和常数 y 算出代价 C0。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:01 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:10 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #42 · 第 4 天

    我们要算的是代价 C0 对权重 w(L) 的敏感程度，即偏导数 ∂C0 / ∂w(L)。直观上，对 w(L) 施加一个微小的扰动 ∂w(L)，会引起 ∂a(L)，进而引起 ∂z(L)，最终引起 ∂C0；把这三个相邻微元之比相乘，就是链式法则：∂C0 / ∂w(L) = (∂z(L) / ∂w(L)) · (∂a(L) / ∂z(L)) · (∂C0 / ∂a(L))。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:41 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:55 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 3:23 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 3:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #43 · 第 4 天

    这三个因子逐一求导都很直接：
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:07 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #44 · 第 4 天

    第 1 项 · ∂C0 / ∂a(L) = (a(L) − y)：大小正比于网络输出与目标的差距，输出离目标越远，微调带来的代价变化越大。
    第 2 项 · ∂a(L) / ∂z(L) = σ′(z(L))：就是所选非线性激活函数（如 Sigmoid）在 z(L) 处的导数。
    第 3 项 · ∂z(L) / ∂w(L) = a(L-1)：权重微调对本层的影响，直接取决于前一层神经元有多亮——这正是第 3 集“一起激发的神经元连在一起”在微积分里的体现。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:07 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:13 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:27 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:37 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:53 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #45 · 第 4 天

    上面只是单个训练样本的结果，把全部训练样本的这份表达式求平均，就得到了完整代价函数梯度向量中的这一个分量。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:09 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:16 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #46 · 第 4 天

    其实算出这个表达式已经完成了超过一半的工作：对偏置的导数 ∂C0 / ∂b(L) 几乎完全一样，只需把最后一项换成 ∂z(L) / ∂b(L) = 1；而代价对前一层激活值的敏感度 ∂C0 / ∂a(L-1) 也只需把最后一项换成 ∂z(L) / ∂a(L-1) = w(L)，这样就能沿着链式法则继续向更早的层递归反传。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:40 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:58 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:06 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #47 · 第 4 天

    把每层扩展到多个神经元时，公式的核心结构并没有变，只是多了一些用来编号的下标：我们用 k 索引第 L − 1 层的神经元，用 j 索引第 L 层的神经元。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:51 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:07 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #48 · 第 4 天

    此时单样本代价变成对输出层所有神经元的求和 C0 = Σj (aj(L) − yj)2；而连接第 L − 1 层第 k 个神经元到第 L 层第 j 个神经元的权重记为 wjk(L)——这两个下标的顺序看似倒过来，但正好与第 1 集权重矩阵的行、列索引对齐。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:15 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:33 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #49 · 第 4 天

    在多神经元情形下，对某个权重 wjk(L) 求偏导的链式法则形式几乎不变；真正出现新变化的是计算前一层某个激活值 ak(L-1) 对代价的敏感度：因为第 k 个神经元会同时影响下一层的 a0(L)、a1(L) 等多个神经元，从而通过多条路径影响代价，因此必须把这些路径的导数贡献全部加起来。一旦算出了这一层的敏感度，就能继续向更早的层重复同样的步骤。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 8:15 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 8:28 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 9:03 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## 图

### 图 1 · 第 1 天

    alt · 四层神经网络结构图：输入层 784 个神经元，两个隐藏层各 16 个神经元，输出层 10 个神经元
    图注 · 784–16–16–10 网络结构示意图（依据视频 01 的 3:08–4:14 重画）。
    SVG 文字 · ⋮
    SVG 文字 · ⋮
    SVG 文字 · ⋮
    SVG 文字 · ⋮
    SVG 文字 · 输入层 784
    SVG 文字 · 隐藏层 16
    SVG 文字 · 隐藏层 16
    SVG 文字 · 输出层 10

### 图 2 · 第 2 天

    alt · 代价函数曲线上有两个高低不同的山谷，从两个不同起点出发分别滚入局部极小值 A 和局部极小值 B
    图注 · 从不同起点出发沿下坡滚动，可能落入不同的局部极小值（依据视频 02 的 6:20–6:40 重画）。
    SVG 文字 · 参数
    SVG 文字 · 代价
    SVG 文字 · 局部极小值 A
    SVG 文字 · 局部极小值 B

### 图 3 · 第 3 天

    alt · 提高目标神经元激活值的三条途径：增大偏置、按前层亮度调大权重、按权重调前层激活
    图注 · 调节单个神经元激活值的三条途径示意图（依据视频 03 的 4:42–5:07 重画）。
    SVG 文字 · 亮
    SVG 文字 · 暗
    SVG 文字 · +↑
    SVG 文字 · 途径 2：调大权重
    SVG 文字 · 途径 3：调前层激活
    SVG 文字 · 途径 1：调大偏置

### 图 4 · 第 4 天

    alt · 单神经元链式依赖图：w^(L)、a^(L-1)、b^(L) 共同决定 z^(L)，再决定 a^(L)，最后与 y 共同决定代价 C0
    图注 · 单神经元最后两层的变量依赖链条（依据视频 04 的 2:10–2:27 重画）。
    SVG 文字 · w^(L)
    SVG 文字 · a^(L-1)
    SVG 文字 · b^(L)
    SVG 文字 · z^(L)
    SVG 文字 · a^(L)
    SVG 文字 · C₀
    SVG 文字 · y
