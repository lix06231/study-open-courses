# 核对全文清单

编号对应核对报告的出处单位。

## #1 · 第 1 天

    课程从一张低分辨率的手写 3 开始。同样写成 3 的几张图，单个像素的亮度可能很不一样，人还是能把它们看成同一个数字。讲者请你想象把这一判断写成程序：程序收到的原料只是一格格像素值。本学习版沿着手写数字的例子，跟着课程看这种程序怎样由数学运算构成，第一集先定下结构，下一集再看怎样从数据中找到合适的参数。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 0:04 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 0:49 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 1:15 · https://www.youtube.com/watch?v=aircAruvnKk

## #2 · 第 1 天

    先把一个神经元理解成存放一个数的位置。输入图像有 28×28 个像素，于是输入层有 784 个神经元，每个神经元保存对应像素的灰度。这个例子中黑色是 0，白色是 1。神经元里保存的数叫激活值，数值越大，讲者在演示中就把这个神经元画得越亮。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 2:52 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 3:08 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 3:25 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 激活值 · 神经元当前的数值。课程用亮起来的程度来表示数值大小。

## #3 · 第 1 天

    输出层有十个神经元，各对应一个数字。两个隐藏层处在输入和输出之间，每个有 16 个神经元。讲者选两层是为了说明分层如何工作，选 16 则方便放进画面，实际设计时还有调整的余地。在已经训练过的演示网络里，输入灰度确定第一层的激活，激活依次传到后面的层。最后哪一个输出最亮，网络便选择它对应的数字。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 3:46 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 4:03 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 4:58 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 5:22 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 隐藏层 · 夹在输入层与输出层之间的层。

## #4 · 第 1 天

    讲者用笔画提出一种可能的分工。手写 9 可以看成上方的环和右边的一条线，8 的上方也有环，下方配的是另一个环。若靠近输出的隐藏层里有一个神经元能对“上方有环”产生强反应，不同写法的 8 和 9 都可能点亮它。输出层再结合哪些局部形状一起出现，判断它们对应哪个数字。这里说的是希望网络学到的能力。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 5:44 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 6:07 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 6:24 · https://www.youtube.com/watch?v=aircAruvnKk

## #5 · 第 1 天

    要让这套分工成立，识别环本身也可以继续拆，先找组成环的短边缘，较长的线也可以看成几个短边缘排在一起。讲者由此设想：第一个隐藏层的部分神经元响应小边缘，第二个隐藏层把这些信号合成上环、长竖线等形状，最后让代表 9 的输出变亮。这个例子给出了分层结构的设计理由。训练后的网络实际会学到什么，留待下一集检验。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 6:48 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 7:15 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 7:40 · https://www.youtube.com/watch?v=aircAruvnKk

## #6 · 第 1 天

    为了让首个隐藏层里的某个神经元有机会找出局部边缘，讲者给它与每个输入神经元之间的连接都设一个权重。把每个像素的激活值乘上对应权重，再把积全部加起来，就得到加权和。可以把这些权重按原来的像素位置排成网格，讲者用绿色表示正权重，用红色表示负权重。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 8:39 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 9:08 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 9:27 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 权重 · 连接上的数。它乘在来源神经元的激活值上，再进入接收神经元的加权和。

## #7 · 第 1 天

    如果几乎所有权重都是零，只有关心的区域带正权重，加权和主要看这片区域的亮度。再给周边像素负权重，中心亮会推高加权和，周边亮会把它拉低。这样布置时，中间像素亮而周边较暗的图像会得到较大的和。这个手动布置权重的例子，说明一组连接怎样表达某种像素模式。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 9:42 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 9:59 · https://www.youtube.com/watch?v=aircAruvnKk

## #8 · 第 1 天

    加权和可能远超 0 到 1。课程用sigmoid将它变为 0 到 1 之间的激活值。讲者进一步设想，想让神经元在加权和超过约 10 后才明显变亮，可以先在加权和上加 −10，再送进 sigmoid。额外加的这个数叫偏置。权重决定怎样从像素模式得到较大的和，偏置影响这个和要有多大才能明显激活神经元。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 10:14 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 10:32 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 10:57 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 11:23 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · sigmoid · 又叫 logistic 曲线。它随输入单调增加，输入很负时接近 0，输入很正时接近 1。
    术语 · 偏置 · 在应用激活函数以前，加到加权和上的一个数。

## #9 · 第 1 天

    刚才只算了一个神经元。第一个隐藏层的 16 个神经元各自连向全部 784 个输入，每个神经元有自己的一组权重和一个偏置。因此仅从输入层到第一个隐藏层就有 784×16 个权重、16 个偏置，其他层之间还有各自的参数。整个网络的权重和偏置合计约 13,000 个。学习的任务就是从众多可能的设定里找到能解决问题的一组。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 11:36 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 11:59 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 12:18 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 12:31 · https://www.youtube.com/watch?v=aircAruvnKk

## #10 · 第 1 天

    讲者把一层的激活排成一列，把连接权重排成矩阵。矩阵乘上激活列向量，就能同时求出下一层所有神经元的加权和。接着加上偏置列向量，再对结果的每个分量分别应用 sigmoid。把这个过程一层接一层地做，整张网络就成了一个把 784 个数变成 10 个数的函数。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 13:26 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 13:58 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 14:29 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 14:43 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 15:39 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 矩阵 · 按行和列组织的一组数。在这里，每一行收集通往同一个下一层神经元的权重。

## #11 · 第 1 天

    片尾访谈还提到另一种激活函数ReLU。它比较 0 和输入，保留较大的那个值。因此正输入原样保留，负输入得到零。嘉宾回顾了 sigmoid 早期的使用，并谈到 ReLU 在很深的网络上表现良好的经验。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 17:19 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 17:39 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 18:11 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · ReLU · 修正线性单元，取 0 和输入两者中较大的一个。

## #12 · 第 2 天

    训练资料是一批手写数字图像，每张图都附着正确的数字标签。课程用 MNIST 说明为什么这个例子适合入门：这个数据库提供数万张有标签的手写数字图。训练时，网络利用这些例子调整权重和偏置。训练后，再给它一批之前没见过、同样带标签的图，检查它能正确分类多少张。能把训练中得到的能力用到新例子上，就是这里要检验的泛化。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 1:52 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 2:17 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 2:31 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 泛化 · 把训练中得到的能力用到没见过的输入上。

## #13 · 第 2 天

    演示先随机设定各权重和偏置。一张手写 3 传进网络，输出层十个激活值起初杂乱。标签则给出了一个清楚的目标：希望表示 3 的位置接近 1，其余位置接近 0。把十个实际输出各自减去对应的目标值，每项都平方，再把平方相加，这个和就叫该样本的代价。讲者用它衡量实际输出离想要的输出有多远。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 3:19 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 3:31 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 3:51 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #14 · 第 2 天

    把同样的计算用于全部训练图像，并把各样本的代价平均，就得到这组参数的总表现分数。这个代价函数有约 13,000 个输入，即这个网络的所有权重和偏置，返回一个数。已经定下参数的识别网络则把一张图的 784 个像素值变成十个激活。用同一批训练资料比较不同参数组，就能用代价来判断哪一组的训练输出总体更接近目标。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:05 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:18 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:35 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:53 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 8:55 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 代价函数 · 课中定义为全部训练样本的平均代价，输入是一组权重和偏置，输出是一个数。

## #15 · 第 2 天

    先看只有一个变量的函数。讲者把它想成一条有起伏的曲线。从某个位置出发，若当前位置的斜率为正，向左迈一小步会降低函数值；若斜率为负，就向右迈。每走一步便在新的位置重新计算斜率，再选下一个方向。如果步长随斜率大小变化，靠近较平的谷底时步子也会变小，这有助于减少走过头的情况。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 5:20 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:00 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:43 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #16 · 第 2 天

    一条曲线可以有几个谷底。不同起点可能走进不同谷底，因此沿附近的斜率下降，可能接近的只是一个局部极小值。讲者强调，约 13,000 个输入的代价函数也有这样的限制。二元情形可以想象为一张起伏的曲面，两个参数决定你站在平面上的位置，代价就是该处的高度。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:20 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:24 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:55 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 局部极小值 · 在所在位置附近，函数值比周围低的点。

## #17 · 第 2 天

    在曲面上，梯度给出最陡的上坡方向，长度表示那个方向有多陡。把方向翻转，负梯度就指向局部最陡的下坡。梯度下降用这个方向反复迈小步。实际网络中，可以把权重和偏置依次排成一列，负梯度也有同样多的分量，逐个告诉你该怎样推这些参数。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 7:26 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 7:47 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 8:17 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 8:33 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 10:20 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 梯度 · 由各变量方向上的偏导数组成的向量，指向函数局部上升最快的方向。
    术语 · 梯度下降 · 在当前位置求梯度，沿负梯度迈一小步，然后在新位置重复。

## #18 · 第 2 天

    读一个负梯度分量时，可以先看符号，再与其他分量比大小。正号对应向增大的方向推相应参数，负号对应向减小的方向推。分量相对越大，这个方向上的同等幅度小改动对当前代价的影响越明显。讲者举的二元例子是梯度为（3，1），在这个位置附近，同等幅度的小改动对第一个变量的影响约是第二个的三倍。训练时实际走的是反向，因此在这个例子里两个变量都往减小的方向推。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 10:45 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 11:37 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 12:02 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 7:39 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #19 · 第 2 天

    按讲者的演示，两个隐藏层各 16 个神经元的网络，对此前没见过的图像约有 96% 分类正确。讲者说调整隐藏层结构并做些微调可以到 98%。这些是这个手写数字设置下的表现。代价衡量的是训练样本的平均表现，而这两个百分比讨论的是在新图像上按预测类别计数得到的结果。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 2:17 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:18 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 13:02 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 13:36 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #20 · 第 2 天

    再看模型实际学到的参数。第一集曾设想从小边缘组合成环和长线。讲者把输入层到第一个隐藏层的连接权重按像素位置排成网格观察，看到的是近似随机的图案，中间只有一些模糊的样式。把随机噪声喂给这个网络时，它甚至会看起来很有把握地输出 5。训练资料里的数字居中、边界清楚，代价鼓励它对这些输入给出明确的判断，这为观察到的现象提供了背景。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 14:02 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 14:24 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 14:37 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 15:09 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 15:41 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #21 · 第 2 天

    片尾提到另一项研究，把一个较深的图像识别网络拿来训练，并预先打乱数据的标签。讲者说，它依然能达到用正确标签训练时的训练准确率水平，测试表现则如随机猜测。这个例子提出一个问题：代价下降时，模型在多大程度上学到了图像的结构，又在多大程度上记住了训练数据？要计算每一步该怎么调参，下一集会介绍从训练样本高效求梯度的反向传播。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 17:56 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 18:09 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 18:21 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 9:23 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #22 · 第 3 天

    今天要计算前一集需要的梯度。单个训练样本先对各输出的误差平方求和，全部样本再平均。为了知道怎样降低这个平均代价，需要知道每个权重和偏置在当前位置稍动一点会造成什么变化。反向传播就是课程用来计算梯度的算法。讲者先把问题缩成一个样本，让参数变化怎样产生影响变得容易追踪。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 1:02 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 1:43 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 2:04 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 3:07 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 反向传播 · 从输出向较早的层计算代价对参数的敏感程度，据此高效求梯度的算法。

## #23 · 第 3 天

    课程给了两个分量作为尺度的例子。若负梯度在一条连接权重上的分量是 3.2，在另一条上是 0.1，那么在当前参数附近，对两个权重分别做同样幅度的极小改动，前者引起的代价变化幅度大约是后者的 32 倍。先从这种局部的敏感程度来理解梯度，再去看每一层想怎样推动参数。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 1:49 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 2:11 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 2:26 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #24 · 第 3 天

    讲者拿一张手写 2 作样本。训练进度尚早，输出层各激活可能都离理想值有一段距离。标号 2 的神经元排在第三个，希望把它推高，其余输出应往下推。某个值离它的目标越远，调整诉求就越大。在这张样本的演示里，代表 8 的输出已经较接近它的目标，所以它向下的诉求小于代表 2 的输出向上的诉求。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 3:39 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 3:52 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 4:13 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 4:22 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #25 · 第 3 天

    先盯住希望变亮的那个输出。它把前一层激活做加权求和，再加偏置，最后通过激活函数。因此讲者列了三个可配合的途径：提高这个输出神经元的偏置，提高连到它的权重，以及改变前一层神经元的激活。偏置直接加进总和，权重则先乘相应的前层激活。理解这一点，就可以比较把同样幅度的调整放在不同连接上会有什么结果。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 4:42 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:01 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:14 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #26 · 第 3 天

    在当前这个例子上，来自较亮神经元的连接乘到了更大的激活值，因此把这条连接的权重增加同样一点，对加权和的影响会大于来自较暗神经元的连接。讲者用这个差别来解释，梯度下降还要比较改动多少更有效。他把强激活与希望更强的激活之间的连接得到较大增强，作为对赫布式说法的一种宽松类比。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:14 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:44 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:55 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 6:25 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #27 · 第 3 天

    再从前一层的激活看同一个加权和。若某个前层神经元通过正权重连到代表 2 的输出，想提高这个输出时可以希望它更亮；若通过负权重连接，则希望它更暗。所对应的权重幅度越大，改变该前层激活对这个加权和的影响越大。激活由前面的参数和输入算出，所以这里先记下希望它怎么变，之后再追查相关的权重和偏置。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 6:41 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 6:49 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:02 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:12 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #28 · 第 3 天

    前一层神经元同时影响其他输出。代表 2 的输出希望更亮，其余输出也各自有希望变暗的程度。求倒数第二层中一个神经元的调整诉求时，要把这些输出提出的影响加起来，考虑各连接权重以及各输出当前离目标的程度。得到倒数第二层的这组诉求以后，就可以用同样的思路继续求更早层的参数该怎样调。这个逐层往回的计算说明了“反向”的意思。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:24 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:42 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:01 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:14 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #29 · 第 3 天

    此时合起来的影响还只来自一张 2。若只听这个样本，网络会被推向把所有图都判成 2。对其他训练样本也逐个做相同的计算，再按每个参数把它们的调整诉求取平均，才把整批资料都考虑进去。讲者在这一集直观地把平均后的调整诉求看作负梯度，或与它成比例。下一集会用偏导数给出精确的计算。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:28 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:44 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:01 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 11:44 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #30 · 第 3 天

    每一步都把数万样本算一遍会很慢。课中常用的做法是先随机打乱训练资料，再分成多个小批量，比如每组 100 个样本，每小步用其中一组计算。小组给出的方向近似于全量方向，计算则快得多。讲者拿摇摇晃晃但步子快的下坡作比，称这种做法为随机梯度下降。反复更新，目的是逐步接近较低的训练代价。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:33 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:45 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:56 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 10:12 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 10:31 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 11:14 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 小批量 · 从打乱后的训练资料划出的一小组样本，用这一组估计一次参数更新。
    术语 · 随机梯度下降 · 课程在这里用随机分出的小批量估计梯度，逐次更新参数。

## #31 · 第 3 天

    这些计算仍然要有样本供网络学习。课程后来回到手写数字这个例子，指出 MNIST 已经提供大量人工标过的图像。换成别的任务，可能要请人标数万张图，或者给其他形式的数据补上可用的标签。先前的计算说明标签如何通过代价影响各层参数，准备足够的带标签资料也是这一训练设置的一部分。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 1:02 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 11:57 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 12:06 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #32 · 第 4 天

    讲者从每层只有一个神经元的网络开始。它由三个权重和三个偏置决定，先关注最后两个神经元之间的连接。末层写作第 L 层，末层激活是 a(L)，上一层的激活是 a(L−1)。这些上标用来说明数值所在的层，下标留给稍后同一层里的不同神经元。给定一个训练样本时，y 是希望网络输出的值，比如 0 或 1。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 0:39 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:05 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:16 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:23 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #33 · 第 4 天

    单个样本的代价记作 C0，等于（a(L) − y）2。平方作用于实际输出和目标值的整个差。为把计算拆成几段，讲者另设 z(L)，代表权重乘前一层激活再加偏置，也就是 w(L) × a(L−1) + b(L)。对 z(L) 应用所选的非线性函数，比如 sigmoid，就得到末层激活。依赖关系依次是先有 z，再有 a，最后结合固定的目标 y 算代价。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:32 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:01 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:19 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:07 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #34 · 第 4 天

    这里的代价针对当前样本。沿这条末层连接追踪变化时，图像和目标值都先固定。想象把权重往前推很小一点，观察由此产生的代价变化，再拿代价的变化量和权重的变化量作比较。讲者用这个变化量之比帮助理解导数。等到变化很小时，这个问题问的是：在当前取值附近，权重变动一点，代价会跟着变多少？
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:23 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:19 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:41 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:55 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 3:08 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #35 · 第 4 天

    现在轻轻改动末层权重。变化先影响 z，再经激活函数改变 a，最后影响这个样本的代价。要知道代价对权重的小变化有多敏感，可以把问题拆成三个局部变化率。链式法则在这里就是将这三段导数相乘：z 对权重、a 对 z、代价对 a。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:41 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 3:08 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 3:23 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 3:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    术语 · 链式法则 · 沿着一条连续的依赖路径，把各段导数相乘，求上游变量微小变化对最终量的影响。

## #36 · 第 4 天

    离代价最近的那一段是平方差的导数，结果为 2（a(L) − y）。差距越大，这一因子的绝对值越大。中间一段是所选激活函数在 z 处的导数。回到靠近权重的那一段，由于 z 里权重乘的是前层激活，所以 z 对权重的导数为 a(L−1)。这给出了上一集的直觉：前层激活越强，等幅的权重改动对 z 的影响越大。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:07 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:27 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:37 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:53 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #37 · 第 4 天

    如果问的是偏置，末层激活到代价这两段保持相同，靠近起点的一段换成 z 对偏置的导数。偏置是直接加进去的，所以这个因子为 1。如果要追踪到上一层的激活，又只需替换最靠近起点的一段。因为 z 中前层激活乘的是 w(L)，这次的因子就是该权重。知道代价怎样响应上一层激活的变化以后，就可以继续用链式法则追到更早的权重和偏置。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:40 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:50 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:58 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:06 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:15 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:33 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #38 · 第 4 天

    上面的乘积是对一个训练样本算出来的。要得到完整代价对同一权重的导数，就把各训练样本算出的这个结果取平均。逐个参数这么做，便能得到完整梯度的各个分量。这里的偏导数用来单独回答“稍微动这一个权重或偏置，代价会怎样变”。当这些分量放在一起时，就描述了一组可同时更新的参数。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:09 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:16 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:28 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 9:23 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    术语 · 偏导数 · 多个变量共同决定一个函数值时，固定其余变量，只看其中一个变量的微小变化产生怎样的影响。

## #39 · 第 4 天

    同一层有多个神经元时，需要用更多的索引。讲者用 k 表示第 L−1 层中的神经元，用 j 表示第 L 层中的神经元。从 k 连到 j 的权重记作 wjk(L)，目标索引 j 在前，来源索引 k 在后。这样与第一集把通往同一个目标神经元的权重放在矩阵同一行的写法一致。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:51 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:07 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:33 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 13:48 · https://www.youtube.com/watch?v=aircAruvnKk

## #40 · 第 4 天

    单个训练样本现在有多个输出。对每个末层激活 aj(L)，算它与目标 yj 的平方差，再把各项相加。每个末层神经元依然先算由上一层激活和权重形成的和，再加偏置得到自己的 z，然后过激活函数。于是想查某一条权重怎样影响代价时，沿这条连接到目标激活的导数乘积仍然和单神经元时很像。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:15 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:26 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:53 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 8:15 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #41 · 第 4 天

    现在改动的是前层的一个激活。它可以一边经过末层第 0 个激活影响代价，一边经过末层第 1 个激活影响同一个代价，还能连到其他末层神经元。先对每一条路径求出局部导数的乘积，再把这些贡献相加，就求出代价对该前层激活的敏感程度。对前层其他激活也做这一步，接着就能继续找通向前层的各权重和偏置的影响。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 8:28 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 8:44 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 8:50 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 9:03 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #42 · 第 4 天

    把分支上的步骤展开看：以前层第 k 个激活通往末层第 j 个激活这一支为例，先看连接权重把这次变化传给第 j 个加权和的程度，再看它经激活函数传给第 j 个输出的程度，最后看这个输出与目标的差怎样影响代价。每一支都这样计算。把合计结果留给更早一层，便能继续通过同样的计算找到更早参数的偏导。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:15 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:15 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:53 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 8:28 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 9:03 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## 图

无图。
