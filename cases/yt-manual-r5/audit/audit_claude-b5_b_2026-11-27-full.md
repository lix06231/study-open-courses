# 核对全文清单

编号对应核对报告的出处单位。

## #1 · 第 1 天

    即使把数字 3 写得潦草、渲染在只有 28×28 像素的低分辨率网格里，人脑也能毫不费力地认出它是 3，哪怕不同图片里每个像素的具体数值差别很大。但如果让你写一个传统程序，输入 28×28 的像素网格，输出 0 到 10 之间的一个数来表示它是几，这件事就会从轻松变得极其困难。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 0:04 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 0:49 · https://www.youtube.com/watch?v=aircAruvnKk

## #2 · 第 1 天

    这节课要搭建一个能学会识别手写数字的神经网络，而且先看最朴素、不加额外花哨变体的基础形式。虽然形式最简单，它依然能学会识别手写数字，同时也会让你看到它在哪些地方还达不到我们的一些期望。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 1:40 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 2:12 · https://www.youtube.com/watch?v=aircAruvnKk

## #3 · 第 1 天

    顾名思义，神经网络受大脑启发，但先把概念拆简单：此时你可以把神经元想成一个装着数字的东西，具体来说是一个 0 到 1 之间的数。网络从对应输入图像 28×28 个像素的一组神经元开始，总共 784 个神经元，每个保存对应像素的灰度值（从 0 表示黑到 1 表示白）。神经元里的这个数叫作激活值（activation），激活值高时就像神经元被点亮了。这 784 个神经元组成网络的第一层。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 2:37 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 2:52 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 神经元 · neuron：在本章开篇被简化为“保存一个 0 到 1 之间数字的东西”，后文进一步说明更准确地看是一个接收上一层输出并算出 0 到 1 之间数字的函数。
    术语 · 激活值 · activation：神经元内部保存的数值，范围在 0 到 1 之间；数值越大，你可以想象成这个神经元越亮。

## #4 · 第 1 天

    跳到最后一层，它有 10 个神经元，各自代表 0 到 9 中的一个数字。它们的激活值同样在 0 到 1 之间，表示系统认为输入图片有多大可能对应那个数字。中间还有两层叫作隐藏层（hidden layers）。在这套网络里，讲者选了两层、每层 16 个神经元，并坦言这有点随意：选两层是为了马上引出分层结构，选 16 个只是为了屏幕放得下，实践中具体结构还有很大实验空间。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 3:46 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 4:03 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 隐藏层 · hidden layers：位于输入层和输出层之间的中间层；本例选了两层、每层 16 个神经元，讲者坦言这是为了配合后续讲解和屏幕排版而做的任意选择。

## #5 · 第 1 天

    网络工作的方式是：前一层的激活值决定下一层的激活值。如果你把一张图片输进去，按像素亮度点亮输入层的 784 个神经元，这种激活模式会依次引发下一层、再下一层的特定模式，最后在输出层呈现一种激活模式，其中最亮的那个神经元就是网络对这张图所代表数字的选择。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 4:33 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 4:58 · https://www.youtube.com/watch?v=aircAruvnKk

## #6 · 第 1 天

    为什么会期望这样的分层结构表现得像有智能？讲者先给出一种“理想中的设想”：人认数字时会把部件拼起来，比如 9 上面有个圆环、右边有条竖线，8 上面有个圆环、下面也有个圆环，4 大致拆成三条线。在理想情况下，倒数第二层的每个神经元或许对应一种子部件，只要图片上方出现圆环（比如 9 或 8），特定神经元的激活值就接近 1。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 5:32 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 6:07 · https://www.youtube.com/watch?v=aircAruvnKk

## #7 · 第 1 天

    而识别圆环或长线段又可以继续拆解成识别各个小边缘，所以或许第二层的每个神经元对应不同的小边缘。在这个设想里，当输入一张数字 9 的图片时，可能先点亮约 8 到 10 个特定小边缘对应的神经元，接着点亮上方圆环和长竖线对应的神经元，最后点亮代表 9 的神经元。讲者也提醒，最终训练好的网络到底是不是这样工作，要等看到训练方法后再回来检验。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 6:48 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 7:23 · https://www.youtube.com/watch?v=aircAruvnKk

## #8 · 第 1 天

    上一层怎样具体算出下一层的激活值？假设我们希望第二层的某个神经元检测图片某一小块区域有没有边缘。做法是给它与第一层每个神经元之间的连线分配一个权重（weight，也就是一个数），然后按这些权重计算第一层所有激活值的加权和。如果想让这个神经元只在特定区域很亮、而周围像素较暗时才明显响应，可以把关心的区域设为正权重、周围像素设为负权重，其余权重设为零。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 8:30 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 9:08 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 权重 · weight：连接上一层神经元与当前神经元的数值，用来计算上一层激活值的加权和；正权重关注亮像素，负权重可抑制周围像素。

## #9 · 第 1 天

    算出的加权和可能是任意实数，但我们希望激活值落在 0 到 1 之间。常见做法是把加权和送进一个把实数轴压缩到 0 与 1 之间的函数，常用的是 Sigmoid 函数（也叫逻辑斯蒂曲线）：很负的输入结果接近 0，很正的输入结果接近 1，在输入 0 附近稳步上升。如果你不希望加权和一超过 0 就被激活，而是希望超过比如 10 才开始明显激活，就在送进 Sigmoid 之前先加上一个像 -10 这样的数，这个额外的数叫作偏置（bias）。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 10:14 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 10:57 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · Sigmoid 函数 · sigmoid function（也称逻辑斯蒂曲线 logistic curve）：把任意实数压缩到 0 到 1 之间的函数，极负输入接近 0，极正输入接近 1，在 0 附近稳步上升。
    术语 · 偏置 · bias：加在加权和之后、送入 Sigmoid 等函数之前的额外数值，用来决定加权和需要有多大，神经元才开始明显激活。

## #10 · 第 1 天

    权重告诉你这个神经元在关注什么像素模式，偏置告诉你加权和需要达到多高它才开始有意义地激活。第二层的 16 个神经元每个都连着第一层的全部 784 个神经元，光第一层到第二层就有 784×16 个权重加上 16 个偏置。把后面层之间的连线也算上，这个网络几乎正好有 13,000 个权重和偏置——也就是 13,000 个可以调节的“旋钮”。我们常说的“学习”，指的就是让计算机为这成千上万个参数找到一组合适的数值，从而真正解决手头的问题。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 11:23 · https://www.youtube.com/watch?v=aircAruvnKk
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 12:18 · https://www.youtube.com/watch?v=aircAruvnKk

## #11 · 第 2 天

    手写数字识别被称为神经网络的“Hello World”。之所以适合入门，是因为 MNIST 数据库已经收集了数万张带有人工标签的手写数字图片。训练时我们给网络看大量训练数据，让它调整那约 13,000 个权重和偏置；训练完再用它从未见过的新带标签图片测试准确率，检验它是否真正具备泛化能力。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 0:28 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 1:52 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 2:17 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #12 · 第 2 天

    一开始，我们把所有权重和偏置完全随机地初始化，网络的表现自然一塌糊涂——输入一张 3 的图片，输出层像一团乱麻。于是我们需要定义一个代价函数（cost function）：把网络实际输出的 10 个数字与你希望它输出的目标值（目标数字为 1，其余为 0）逐一相减、求平方再加起来，这就是单个训练样本的代价。网络自信且答对时，这个平方和很小；胡乱输出时，它就很大。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 3:19 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 3:36 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 代价函数 · cost function：衡量网络输出有多糟糕的函数。单个样本的代价是各输出激活值与目标值之差的平方和，总代价是所有训练样本代价的平均值。

## #13 · 第 2 天

    把数万个训练样本的代价求平均，就得到整个网络的平均代价。请对比两层函数：网络本身输入 784 个像素值、输出 10 个数，以权重和偏置为参数；而代价函数叠在它上面，输入那约 13,000 个权重和偏置，只输出一个数字，用来衡量这组参数在全部训练数据上总体表现有多糟。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:18 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:49 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #14 · 第 2 天

    光告诉计算机它做得很差还不够，还得告诉它怎样修改权重和偏置才能变好。面对 13,000 个输入太难想象，先看只有一个输入数字的简单函数：我们想找使函数值最小的输入，但对于复杂的神经网络代价函数，没法直接用微积分公式把最小值解出来。更灵活的办法是像小球滚下山一样：从任意位置出发，看当前斜率是正就向左移、是负就向右移，每走一步重新看斜率并让步长与斜率成正比，就会逐渐逼近一个局部极小值（local minimum）。注意，从不同随机起点出发可能落进不同的山谷，并不保证找到全盘最小的值。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 5:16 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 5:51 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:24 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #15 · 第 2 天

    推广到两个输入时，可以把代价函数看成平面上方的曲面。在多变量微积分里，函数的梯度（gradient）指向让函数值上升最快的方向，因此把梯度取负（负梯度），就得到让代价下降最快的“下山”方向；而梯度向量的长度则表示最陡的那条斜坡有多陡。把 13,000 个权重和偏置排成一个巨大的列向量，代价函数的负梯度同样是一个方向，告诉你怎样微调这一大堆数能让代价降得最快。这种反复按负梯度倍数微调参数、向局部极小值逼近的过程，就叫梯度下降（gradient descent）。顺便一提，为了让代价函数平滑、方便一步步下山，人工神经元才采用连续变化的激活值，而不是生物神经元那种非开即关的二元状态。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:55 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 8:33 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 9:59 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 梯度 · gradient：由代价函数对各个参数（权重和偏置）的偏导数组成的向量，指向函数值上升最快的方向；取负梯度即指向下降最快的方向，其长度代表陡峭程度。
    术语 · 梯度下降 · gradient descent：反复计算代价函数的负梯度并朝该方向迈出小步，从而逐步降低代价、向局部极小值逼近的优化过程。

## #16 · 第 2 天

    除了空间里的“下山方向”，还有一种非空间的直觉更好用：负梯度向量的每个分量同时告诉你两件事——正负号决定对应的权重或偏置该调大还是调小，而各个分量的相对大小则编码了谁的影响更大（哪个改动最划算）。例如一个两输入函数在某点算出的梯度是 (3, 1)，既代表最陡上坡方向，也意味着在这个点附近，改动第一个变量的重要性是第二个变量的 3 倍。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 10:33 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 11:37 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #17 · 第 2 天

    把前面那个主要为呈现效果而选的两层各 16 个神经元的网络，用随机初始化加梯度下降训练后，它在从未见过的新图片上大约能答对 96%；稍微调整隐藏层结构还能提升到 98%。考虑到我们从未手动告诉它该找什么规律，这个成绩相当惊人。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 13:02 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 13:36 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #18 · 第 2 天

    但第 1 天我们曾设想“第二层认小边缘、第三层拼圆环和线段”，实际训练出来的网络真是这样吗？至少在这个网络里，完全不是。把第一层连向第二层某个神经元的权重画成像素图，看起来几乎是随机的，只在中间有一点松散的图案——看起来网络在 13,000 维空间里找到了一个虽然能把大多数数字分对、却并不符合我们希望它学出的结构的局部极小值。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 14:02 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 14:24 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #19 · 第 2 天

    更有意思的是，讲者输入一张随机噪点图，一个真正“聪明”的系统或许会感到不确定，但这一次网络却像确信它是 5 一样，极其自信地给出了一个毫无道理的答案。讲者指出，这很大程度上是因为它的训练环境极其受限：在它眼里整个宇宙只有居中的静止数字，代价函数也从未鼓励它在面对未知时保持谦虚。说到底，这种基础全连接网络只是八九十年代的老技术，理解它是为了迈向更强大的现代架构。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 15:09 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 16:09 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #20 · 第 3 天

    前两章已经搭好了舞台：输入层 784 个像素值、两层各 16 个隐藏神经元、输出层 10 个数字，以及用单个样本输出与目标值之差的平方和在数万个样本上求平均得到的总代价函数。我们要找的正是这个代价函数的负梯度，它能告诉我们怎样调整全部权重和偏置，从而最有效地降低代价。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 0:31 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 1:02 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 1:22 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #21 · 第 3 天

    反向传播（backpropagation）就是用来高效计算这个极其复杂的负梯度的算法。再次记住：负梯度每个分量的大小，反映的是代价函数对对应权重或偏置有多敏感——比如一条边上的分量是 3.2、另一条边上是 0.1，就说明代价对第一个权重的敏感度是第二个的 32 倍：把第一个权重轻轻拨动一点点，引起的代价变化是同样拨动第二个权重的 32 倍。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 1:43 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 2:04 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 2:20 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 反向传播 · backpropagation：高效计算代价函数负梯度的核心算法，告诉我们每个权重和偏置该怎么微调、以及各自对降低代价有多敏感。

## #22 · 第 3 天

    讲者坦言，自己当年初学反向传播时觉得最让人犯迷糊的是记号和下标追踪，但一旦把每一步拆开，每一小部分的作用其实都很直观，只是许多微调层层叠加在了一起。所以现在先暂时抛开繁琐的符号，只看单个训练样本（比如一张数字 2 的图片）会对权重和偏置产生什么影响。在网络还没训好时，输出层 10 个激活值可能乱七八糟，比如 0.5、0.8、0.2 之类。我们无法直接修改激活值，只能调整权重和偏置；但可以先记下我们希望输出层怎么变：让代表 2 的那个神经元激活值调高，其余 9 个调低，而且期望调整的幅度与它们离目标值的差距成正比（例如已经接近目标的“8”号神经元，改动需求就比“2”号小些）。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 2:48 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 3:39 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 4:13 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #23 · 第 3 天

    放大聚焦到“数字 2”这一个需要调高的输出神经元。它的激活值是由上一层激活值的加权和加上偏置、再套进 Sigmoid 或 ReLU 算出来的，因此有三条途径可以合力提高它的激活值：
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 4:42 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:01 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #24 · 第 3 天

    第 1 项 · 途径一：增加偏置（bias）。
    第 2 项 · 途径二：增加权重（weights）。并且各条权重的影响力不同：连接上一层“最亮”神经元的权重乘上了更大的激活值，因此至少对当前这个训练样本的代价而言，调大它比调大连接暗神经元的权重影响更显著。讲者顺带指出，这有些类似神经科学里的赫布理论“一起激发的神经元连在一起”（neurons that fire together, wire together），不过只作为非常松散的类比。
    第 3 项 · 途径三：改变上一层的激活值。凡是用正权重连向“2”的上一层神经元变得更亮、用负权重连向它的变得更暗，“2”就会更亮；同样，改变幅度的需求与对应权重大小成正比。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:07 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:07 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:14 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:55 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 6:41 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #25 · 第 3 天

    我们虽然不能直接改上一层的激活值，但记下这组“愿望清单”很关键。而且不只是“2”对倒数第二层有愿望，另外 9 个希望变暗的输出神经元也各自对倒数第二层有不同的调整愿望。把所有输出神经元对倒数第二层的愿望按权重大小和各自需要改变的幅度加总起来，就得到倒数第二层每个神经元总体希望怎么变。拿到这份清单后，就可以递归地用完全相同的步骤，继续往倒数第三层、再往前一层推进——这就是“反向传播”名字的由来。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:12 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:42 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:01 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #26 · 第 3 天

    不过，这还只是一张“2”的图片想要的结果。如果只看这一张图，训练就会鼓励网络把所有图都判成 2。因此若要计算全训练集的精确梯度，就必须对所有训练样本都走一遍这个反向传播流程，把每个样本对每个权重和偏置的期望调整量全部记录下来求平均，得到的这组平均微调量（粗略地说）就与代价函数的负梯度成正比。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:28 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:44 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:01 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #27 · 第 3 天

    在实际计算中，每迈出一步梯度下降都要把数万个样本的影响全部加起来实在太慢。常用的办法是先把训练数据随机打乱，再分成许多小批量（mini-batch，比如每批 100 个样本），然后只根据一个 mini-batch 算出一步调整。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:33 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:45 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 小批量 · mini-batch：将随机打乱后的训练数据切分成的小批次（如每批 100 个样本），用单批数据近似计算一步梯度下降以大幅提速。

## #28 · 第 3 天

    这样做算出来的并不是全部数据上的精确负梯度，所以每一步不是最省力的精准下山方向；但它能给出相当不错的近似，并且带来巨大的计算加速。讲者打了个比方：就像一个醉汉跌跌撞撞但步子飞快地下山，而不是一个精打细算的人每走一步前都慢吞吞地精确测算正下坡方向。这种做法就叫随机梯度下降（stochastic gradient descent）。最后讲者强调，无论算法多巧妙，这类机器学习依然离不开大量带标签的训练数据（例如有人手工标好的数万张 MNIST 图片）。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:56 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 10:31 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 11:57 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 随机梯度下降 · stochastic gradient descent（随机梯度下降，SGD）：将数据随机打乱并分成多个 mini-batch，逐批计算近似梯度并更新参数的方法。

## #29 · 第 4 天

    这节假设你已看过第 3 天的直觉讲解，现在用微积分把同样的思想写正式。讲者提醒大家边看边时常暂停思考，这里的重点是展示机器学习里人们如何看待微积分里的链式法则——它和多数微积分入门课的讲法不太一样。我们先看一个极简网络：每层只有 1 个神经元，由 3 个权重和 3 个偏置决定，目标是弄清代价函数对这些变量有多敏感。我们聚焦在最后两个神经元之间的连接，把最后一个神经元的激活值记为 a(L)，前一个记为 a(L−1)。注意上标 (L) 表示所在层数，不是次方，这样可以把下标留给后面区分同一层的不同神经元。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 0:04 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 0:21 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 0:39 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:05 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #30 · 第 4 天

    设我们希望最后一个激活值在某个训练样本上的目标值是 y（例如 0 或 1），那么这一个样本的代价记作 C0 = (a(L) − y)2。为了写起来更清楚，我们把加权和加上偏置专门起名叫 z(L) = w(L)a(L−1) + b(L)，再经过 Sigmoid 或 ReLU 等非线性函数 σ 得到 a(L) = σ(z(L))。于是依赖链很清晰：w(L)、a(L−1) 和 b(L) 共同算出 z(L)，z(L) 算出 a(L)，再和常数 y 一起算出代价 C0。当然 a(L−1) 本身也受更前面一层自己的权重和偏置影响，不过这里先不聚焦那里；所有这些量本质上都只是数字，各自都可以想成一条小小的数轴。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:23 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:10 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:27 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #31 · 第 4 天

    我们要算代价 C0 对权重 w(L) 微小变化的灵敏度，也就是导数 ∂C0 / ∂w(L)。你可以把 ∂w 想成给权重的一个微小推力（比如 0.01），∂C 是它引起的代价微小变化，我们想要两者的比值。从概念上看，w(L) 的微小推力先引起 z(L) 的微小变化，接着引起 a(L) 的微小变化，最终直接影响代价 C0。因此我们把它拆成三段比值：z(L) 的变化与 w(L) 微小变化之比 ∂z(L) / ∂w(L)，a(L) 的变化与引起它的 z(L) 变化之比 ∂a(L) / ∂z(L)，以及代价 C0 的变化与中间量 a(L) 变化之比 ∂C0 / ∂a(L)。根据微积分的链式法则（chain rule），把这三个比值相乘，就得到 C0 对 w(L) 微小变化的灵敏度：∂C0 / ∂w(L) = (∂z(L) / ∂w(L)) · (∂a(L) / ∂z(L)) · (∂C0 / ∂a(L))。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:41 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 3:23 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    术语 · 链式法则 · chain rule：把复合函数的导数拆成每一小步变化率比值的乘积，例如 ∂C0/∂w = (∂z/∂w)·(∂a/∂z)·(∂C0/∂a)。

## #32 · 第 4 天

    这三项分别算出来很简单：
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:07 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:27 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:37 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #33 · 第 4 天

    第 1 项 · ∂C0 / ∂a(L) = 2(a(L) − y)，大小正比于当前输出和目标值的差距，差距越大，同样的小幅改动对单样本代价的局部影响越大。
    第 2 项 · ∂a(L) / ∂z(L) = σ′(z(L))，就是所用 Sigmoid 或其他非线性函数的导数。
    第 3 项 · ∂z(L) / ∂w(L) = a(L−1)。讲者提醒别只埋头看公式而忘了含义：最后这一项说明，微调权重对当前层的 z(L)（继而对当前层激活值）的影响程度取决于前一个神经元 a(L−1) 有多强，这也呼应了第 3 天提到的“一起激发的神经元连在一起”这一松散类比。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:07 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:27 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:37 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #34 · 第 4 天

    这只是一个样本的偏导数，因为总代价是所有训练样本代价的平均，所以总代价对 w(L) 的偏导数也需要把所有样本上的这个表达式求平均——这还只是梯度向量里的一个分量，但已经完成了超过一半的工作。代价对偏置 b(L) 的灵敏度几乎一模一样，只需把 ∂z(L) / ∂w(L) 换成 ∂z(L) / ∂b(L)，而它的值就是 1。至于代价对上一层激活值 a(L−1) 的灵敏度，链式法则里的第一项导数 ∂z(L) / ∂a(L−1) 算出来正好是权重 w(L)；虽然不能直接改上一层的激活值，但记下这个灵敏度，就能把同一套链式法则不断向后迭代，算出更前面各层权重和偏置的灵敏度。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:09 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:40 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:06 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #35 · 第 4 天

    你可能会觉得每层只有 1 个神经元太简单，真实网络会不会指数级变复杂？其实给每层加上多个神经元时没变多少，只是多了几个下标来追踪位置：用 k 标记第 L−1 层的神经元，用 j 标记第 L 层的神经元。单样本代价变成对输出层所有神经元求平方差之和：C0 = Σj (aj(L) − yj)2；连接第 k 个到第 j 个神经元的权重记作 wjk(L)（这个下标顺序起初可能觉得有点反，但它正好和第 1 天介绍的权重矩阵索引一致）。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:43 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:15 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 7:33 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #36 · 第 4 天

    对某个特定权重 wjk(L) 求偏导的链式法则形式几乎不变。真正有变化的是代价对上一层某个激活值 ak(L−1) 的偏导数：因为这个神经元会同时通过多条不同路径影响最终代价——一方面它影响 a0(L) 进而影响代价，另一方面它也影响 a1(L) 进而影响代价，所以必须把所有这些路径的影响加起来。一旦算出倒数第二层每个激活值的灵敏度，往前每一层的权重和偏置都可以照此重复计算，这就是驱动神经网络学习的全部微积分核心；一次理解不完很正常，多花点时间消化即可。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 8:15 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 8:28 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 9:03 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 9:34 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## 图

### 图 1 · 第 1 天

    alt · 四层神经网络结构示意图：输入层 784 个神经元，经过两个各 16 个神经元的隐藏层，连接到输出层 10 个代表数字 0 到 9 的神经元，其中最亮的神经元表示识别结果。
    图注 · 依据视频 01 3:08–5:32 的讲述绘制。
    SVG 文字 · 输入层
    SVG 文字 · 784 个神经元
    SVG 文字 · 隐藏层 1
    SVG 文字 · 16 个
    SVG 文字 · 隐藏层 2
    SVG 文字 · 16 个
    SVG 文字 · 输出层
    SVG 文字 · 10 个 (0–9)
    SVG 文字 · 最亮

### 图 2 · 第 2 天

    alt · 单变量代价函数曲线示意图：横轴是参数，纵轴是代价值，曲线上有两个山谷代表不同的局部极小值，小球沿着斜率向下滚入山谷。
    图注 · 依据视频 02 5:51–6:55 的讲述绘制。只画走势，坐标没有数值。
    SVG 文字 · 一个可调参数 →
    SVG 文字 · 代价值 →
    SVG 文字 · 局部极小值 1
    SVG 文字 · 局部极小值 2
    SVG 文字 · 沿负梯度下山

### 图 3 · 第 3 天

    alt · 提高目标神经元激活值的三条途径：1 增加偏置 b，2 增加权重 w，3 改变上一层激活值。
    图注 · 依据视频 03 4:42–5:14 的讲述绘制。
    SVG 文字 · 1. 增加偏置 b
    SVG 文字 · 2. 增加权重 w
    SVG 文字 · 3. 改上层激活值
    SVG 文字 · 目标神经元
    SVG 文字 · 激活值 ↑

### 图 4 · 第 4 天

    alt · 单神经元链式法则依赖图：w^(L)、a^(L-1)、b^(L) 连向 z^(L)，z^(L) 连向 a^(L)，a^(L) 与目标值 y 共同决定单样本代价 C0。
    图注 · 依据视频 04 1:45–3:56 的讲述绘制。
    SVG 文字 · w^(L)
    SVG 文字 · a^(L-1)
    SVG 文字 · b^(L)
    SVG 文字 · z^(L)
    SVG 文字 · a^(L)
    SVG 文字 · y
    SVG 文字 · C0
