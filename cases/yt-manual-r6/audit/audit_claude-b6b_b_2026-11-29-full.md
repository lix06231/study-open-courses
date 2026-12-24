# 核对全文清单

编号对应核对报告的出处单位。

## #1 · 第 1 天

    即使把数字“3”潦草地画在只有 28×28 像素的低分辨率网格里，你的大脑也能毫不费力地认出它是 3，哪怕不同图片中具体像素的数值差异很大、眼睛里被激活的感光细胞很不一样，视觉皮层依然能把它们归为同一个概念。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 0:04 · https://www.youtube.com/watch?v=aircAruvnKk

## #2 · 第 1 天

    但如果让你坐下来写一个传统程序，输入这 28×28 的像素网格，输出 0 到 9 之间的判断结果，这个任务就会瞬间变得极其困难。讲者认为如今几乎不用再多解释机器学习和神经网络的重要性；本集不预设背景，先把神经网络当作一个数学结构来看待——这一集讲结构，下一集讲“学习”。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 0:49 · https://www.youtube.com/watch?v=aircAruvnKk

## #3 · 第 1 天

    这里采用的是手写数字识别这个算是经典的入门例子，而且在最初两集里，我们只看最朴素、不加任何花哨修饰的基础形式（plain vanilla form）。虽然近年来神经网络算是有过一阵研究热潮，出现了非常多的变体，但讲者认为理解这种基础形式是学习更强大现代变体的某种必要前提，而且即便是这种最简单的形式，也能够学会识别手写数字，同时我们也会看到它在哪些地方还达不到人们可能抱有的某些期待。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 1:40 · https://www.youtube.com/watch?v=aircAruvnKk

## #4 · 第 1 天

    顾名思义，神经网络受到大脑的启发，但在这里，“神经元”（neuron）目前只需要被看作一个装数字的东西——具体来说是一个 0 到 1 之间的数字。例如，网络从对应 28×28 像素的 784 个神经元开始，每个神经元存着对应像素的灰度值（0 表示黑，1 表示白）。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 2:48 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 神经元 · 在基础神经网络中，神经元可以简单理解为一个装着 0 到 1 之间数字的单元。

## #5 · 第 1 天

    神经元里的这个数字称为它的“激活值”（activation），你脑海里或许可以想象激活值越高，这个神经元就越亮。这 784 个神经元构成了第一层（输入层）；跳到最后一层（输出层），则有 10 个神经元分别代表 0 到 9 这 10 个数字，它们的激活值表示系统认为图像对应某个数字的程度。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 3:25 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 激活值 · 神经元中存储的数值（如 0 到 1 之间），数值越高可以想象成神经元越“亮”。

## #6 · 第 1 天

    中间还有两层称为“隐藏层”（hidden layers）。在这个网络里，讲者选择了两层隐藏层、每层各 16 个神经元，并坦言这多少有点随意——选两层是为了待会解释分层动机，选 16 则是为了方便在屏幕上画下，实践中这类结构还有很大实验空间。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 4:03 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 隐藏层 · 夹在输入层和输出层之间的中间层，负责逐层转换和提取信息。

## #7 · 第 1 天

    网络运行时，前一层的激活值决定下一层的激活值（这在某种程度上松散地类比了生物神经元中一组神经元激发会引起另一组激发）。喂入一张图片点亮输入层的 784 个神经元后，激活模式一层层往后传递，最后输出层最亮的那个神经元，某种程度上就是网络对这张图所代表数字的判断。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 4:33 · https://www.youtube.com/watch?v=aircAruvnKk

## #8 · 第 1 天

    在看具体数学公式之前，为什么我们会合理期待这种分层结构能表现出智能呢？人在认数字时常常会拼合部件：比如 9 上面有一个圆环、右边有一条竖线；8 上面有一个圆环、下面也有一个圆环；4 大致拆成三条线段。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 5:32 · https://www.youtube.com/watch?v=aircAruvnKk

## #9 · 第 1 天

    在理想情况下，我们也许会希望倒数第二层的每个神经元正好对应一种子部件：只要输入图像上部大致出现圆环（例如 9 或 8），对应神经元的激活值就会接近 1，这样最后一层只需要学会把哪些子部件组合对应到哪些数字就行了。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 6:07 · https://www.youtube.com/watch?v=aircAruvnKk

## #10 · 第 1 天

    同理，识别圆环本身也可以继续拆解：一种合理的做法是先识别组成它的小边缘，而长线条（比如你可能会在 1、4、7 里看到的线）也许也可以看成若干小边缘的组合模式。因此，我们可能会希望第二层的神经元分别对应各种相关的小边缘——也许当这样一张图进来时，它会点亮大约 8 到 10 个特定小边缘对应的神经元。不过，最终训练出来的网络到底是不是真的这么做的，讲者留到后面探讨如何训练时再揭晓。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 6:41 · https://www.youtube.com/watch?v=aircAruvnKk

## #11 · 第 1 天

    而且，这算是人们对分层结构抱有的一种希望或目标；你可以想象，能够像这样检测边缘和模式对其他图像识别任务会很有用，甚至在图像之外，还有各种你可能想做的智能任务都能这样逐层拆解。比如语音解析就是从原始音频中挑出不同声音，再组合成音节、单词，进而形成短语和更抽象的想法。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 7:47 · https://www.youtube.com/watch?v=aircAruvnKk

## #12 · 第 1 天

    回到具体机制：想象自己正在设计一层的激活值究竟可能如何决定下一层的激活值。假设我们希望第二层某个神经元专门检测特定区域有没有一条边缘，我们需要什么样的参数（旋钮）来让网络足够灵活、能够设想把像素组合成边缘或把边缘组合成模式呢？
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 8:21 · https://www.youtube.com/watch?v=aircAruvnKk

## #13 · 第 1 天

    做法是给该神经元与前一层每个神经元之间的连接都分配一个“权重”（weight），也就是一个个数字，然后把前一层所有激活值按这些权重求加权和。讲者觉得把这些权重排成一个小网格很有帮助：如果我们把几乎所有像素的权重都设为 0，只在关注区域内设正权重（视频中用绿色像素示意），而如果你真的想检测边缘，你可能会把周围像素设为负权重（用红色像素示意），那么当中间区域亮而周围暗时，这个加权和就会最大。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 9:08 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 权重 · 连接两个神经元的数值，用来控制前一层各个神经元对当前神经元加权和的贡献大小和正负方向。

## #14 · 第 1 天

    但算出的加权和可能是任意实数，而我们希望激活值落在 0 到 1 之间，因此常见的做法是把加权和喂进一个压缩函数，把整条实数轴压进 0 到 1 区间。常用的一种是 Sigmoid 函数（也叫逻辑斯蒂曲线）：很大的负输入会接近 0，正输入会接近 1，在 0 附近平缓上升。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 10:14 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · Sigmoid 函数 · 一种 S 形曲线函数（也称逻辑斯蒂曲线），能把任意实数压缩到 0 到 1 之间。

## #15 · 第 1 天

    也许你不希望加权和刚超过 0 就让神经元点亮，也许只希望加权和超过比如 10 才开始明显激活，那么就可以在套用 Sigmoid 之前先加上一个数（例如 -10）。这个额外加上的数字叫做“偏置”（bias）。于是，权重告诉你这个神经元在关注什么像素模式，而偏置告诉你加权和需要有多高，神经元才会开始有意义地激活。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 10:49 · https://www.youtube.com/watch?v=aircAruvnKk
    术语 · 偏置 · 加在加权和之后、进入压缩函数之前的一个额外常数，决定神经元开始明显激活的门槛。

## #16 · 第 1 天

    这还只是一个神经元。第一层到第二层有 16 个隐藏神经元，每个都连着全部 784 个输入神经元，这就已经有 784 × 16 个权重，外加 16 个偏置。把后面各层之间的连接也全部算上，整个网络总共几乎恰好有大约 13,000 个权重和偏置——也就是大约 13,000 个可以调节的旋钮。所谓“学习”，指的就是让计算机为这海量数字找到一组有效取值，从而实际解决手头的问题。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 11:36 · https://www.youtube.com/watch?v=aircAruvnKk

## #17 · 第 1 天

    把每个神经元的计算单独写出来会有点繁琐，因此在文献中通常用线性代数来紧凑表达：把一层的激活值排成列向量，把所有权重排成矩阵（矩阵每一行对应前一层到下一层某个神经元的全部连接），把偏置也排成向量。先做矩阵向量乘法再加上偏置向量，最后在外面套上 Sigmoid（表示对向量里的每个分量分别做 Sigmoid 运算），整层的传递就能写成一个极其简洁的表达式，这也会让代码更简单且运行更快，因为许多计算库对矩阵乘法做了大量优化。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 13:26 · https://www.youtube.com/watch?v=aircAruvnKk

## #18 · 第 1 天

    讲者最后总结，与其把神经元只看成装数字的容器，其实更准确地说是把每个神经元看成一个函数；实际上，整个神经网络本身也就是一个函数——一个接收 784 个数字作为输入、吐出 10 个数字作为输出、内部包含约 13,000 个参数（不断重复矩阵向量乘法和 Sigmoid 压缩）的极其复杂的函数。而且在某种程度上，它看起来这么复杂反而让人觉得有点安心——如果它再简单些，又怎么可能胜任识别手写数字的挑战呢？
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 15:17 · https://www.youtube.com/watch?v=aircAruvnKk

## #19 · 第 2 天

    所谓让网络“学习”，就是需要一个算法：给网络看大量带标签的手写数字训练图片，让它自己调整那大约 13,000 个权重和偏置，从而提高在训练数据上的表现；同时我们希望这种分层结构（比如第二层也许找小边缘、第三层也许找圆环和长线）能帮它泛化到从未见过的新图片上。要检验是否真的泛化，方法就是在训练后拿它从未见过的新标注图片来测准确率；这里用到的经典数据集是 MNIST 数据库，里面有数万张带标签的手写数字图片。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 1:41 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · MNIST 数据库 · 一个包含数万张带人工标注的手写数字（0–9）图片的经典公开数据集。

## #20 · 第 2 天

    概念上，权重有点像神经元之间连接的强度，而偏置则某种程度上表明神经元倾向于（tends to）保持活跃还是不活跃。一开始，我们只是完全随机地初始化所有权重和偏置，这时的网络表现自然会非常糟糕。比如输入一张“3”的图片，输出层 10 个数字会乱成一团。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 3:01 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #21 · 第 2 天

    为了让计算机知道自己错得有多离谱，我们需要定义一个“代价函数”（cost function）：把输出层每个神经元的实际激活值，与我们希望它达到的目标值（比如“3”对应的神经元应该是 1，其余 9 个都应该是 0）相减并平方，再把这 10 个平方差加起来，这就是单个训练样本的代价。当网络自信且正确地分类时，这个平方和很小；当它似乎完全不知所措时，这个和就很大。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 3:36 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 代价函数 · 衡量神经网络当前预测结果与期望结果之间差距总和的函数，数值越小表示表现越好。

## #22 · 第 2 天

    接着，我们计算手头所有数万张训练样本的平均代价，用它来衡量网络整体有多糟糕。如果说神经网络本身是接收 784 个输入、吐出 10 个输出、由 13,000 个参数决定行为的函数，那么代价函数就是叠在它上面的一层复杂度：它把这约 13,000 个权重和偏置作为输入，吐出 1 个数字来描述这组参数有多差。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 4:18 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #23 · 第 2 天

    光告诉计算机它做得很烂还不够，还得告诉它怎么改参数才能变好。先别急着想象 13,000 个输入的怪物，先想一个只有 1 个输入、1 个输出的简单函数：微积分课有时能直接算出最小值，但对于极其复杂的函数，直接求解不一定可行，13,000 个输入的代价函数更是肯定不行。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 5:09 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #24 · 第 2 天

    更灵活的策略是从任意起点出发，看当前位置的斜率：斜率为正就往左移，斜率为负就往右移。反复这样检查斜率并迈步，你脑海里或许会浮现小球顺着山坡往下滚的画面，最终它会逼近某个局部最小值（local minimum）。不过即使在这个极简的 1 维例子里，也可能有很多个山谷，落进哪一个取决于随机起步的位置，而且不保证落进的就是全局最小代价——这一点在神经网络里也一样成立。另外，如果每一步的大小正比于斜率，那么在接近谷底斜率变平缓时，步子也会自动变小，这某种程度上能帮你避免冲过头。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 5:51 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 局部最小值 · 函数在某片邻域内的最低点，但不一定是全局最低点。

## #25 · 第 2 天

    把复杂度稍微提高一点，换成 2 个输入、1 个输出的函数（你可以把输入空间想象成 xy 平面，代价函数则是其上方的曲面）。学过多元微积分的同学会知道，函数的“梯度”（gradient）指向函数上升最快的方向，那么取负梯度，自然就是函数下降最快的方向，而梯度向量的长度则表示这个最陡坡度有多陡。对我们而言，重要的是原则上存在计算这个向量的方法：只要算出梯度方向、朝下坡迈一小步，不断重复即可。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 6:55 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 梯度 · 多元函数在某一点指向函数值上升最快方向的向量，其负方向则指向下降最快方向。

## #26 · 第 2 天

    把这个思路推广到 13,000 个输入：把所有权重和偏置排成一个巨大的列向量，代价函数的负梯度就是这个庞大空间里的一个方向向量，告诉你对这 13,000 个数字做怎样的微调能让代价下降得最快。反复按负梯度方向微调参数以逼近某个局部最小值的过程，就叫做“梯度下降”（gradient descent）。也正因为需要代价函数足够平滑才能一步步往下滚，人工神经元才采用连续变化的激活值，而不是像生物神经元那样只有激活或不激活的二元状态。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 8:33 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    术语 · 梯度下降 · 通过反复计算代价函数的负梯度并沿该方向小步微调参数，从而逼近局部最小值的优化过程。

## #27 · 第 2 天

    在 13,000 维空间里想象方向有点困难，但有一种不用空间想象的理解方式：负梯度的每个分量其实同时告诉你两件事。第一，它的正负号告诉你对应的权重或偏置应该调高还是调低；第二，更重要的是，各个分量之间的相对大小，大致告诉你哪些改动更重要。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 10:33 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #28 · 第 2 天

    在我们的网络里，改动某个权重对代价函数产生的影响，可能会比改动另一个权重更大。比如一个二元函数在某点的梯度是 (3, 1)，除了表示山坡最陡上升方向外，也可以解读为：至少在当前点附近，改动第一个变量的重要性是第二个变量的 3 倍，拨动第一个旋钮带来的“性价比”（bang for your buck）要高得多。同样地，13,000 维负梯度向量编码了每个权重和偏置对代价函数的相对重要性。至于具体怎么高效算出这个梯度，就是下一集的主题——反向传播。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 11:05 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #29 · 第 2 天

    随机初始化后用梯度下降反复调整，这个两层各 16 个神经元的网络在从未见过的新图片上表现如何？讲者介绍，这个主要出于美观考虑选出的结构表现并不差，对新图片的分类准确率大约能达到 96%（讲者也提到，看看它认错的那些样本，你可能会觉得该对它宽容一点）；稍微调整一下隐藏层结构并做几处改动，还能提高到大约 98%。虽然不算最好，但讲者觉得，在从未明确告诉它该找什么模式的前提下，能做到这一步已经相当令人惊叹。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 13:02 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #30 · 第 2 天

    那么，它真的像第 1 集设想的那样，也许第二层学会了识别小边缘、也许第三层拼出了圆环和线段吗？讲者坦言：至少在这个网络里，完全不是这样。把第一层到第二层的权重可视化出来，看到的并不是孤立的小边缘，而是看起来几乎随机的图案，只在中间有非常松散的纹理。似乎在那个大得难以想象的 13,000 维空间里，网络找到了一个不错的局部最小值，虽然成功分对了大多数图片，但靠的并不是人类原本可能期望的那些模式。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 14:02 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #31 · 第 2 天

    更说明问题的是，如果给它输入一张纯粹的随机噪声图片，一个真正“聪明”的系统也许会觉得不确定——也许几乎不激活那 10 个输出神经元，或者把它们均匀地激活；但这个网络却会非常自信地给出某个胡乱的分类结果，仿佛它觉得这团噪声是“5”的把握，跟看一张真正的“5”一样大。换句话说，哪怕它很擅长识别数字，它也完全不知道怎么画数字。这很大程度上是因为训练环境太受限了：在它的“宇宙”里，除了居中的清晰数字之外什么都没有，代价函数也从未激励它在拿不准时保持谦虚。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 15:09 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #32 · 第 2 天

    讲者解释，你可能会奇怪他为什么一开始要用识别边缘和模式来引入这个网络——其实这个 80、90 年代研究出来的老式基础网络并不是终点，而是一个起点，越深挖隐藏层到底在干嘛，它看起来就越没那么聪明。如果你想动手实践，他强烈推荐 Michael Nielsen 关于深度学习与神经网络的免费公开书籍（里面包含这个例子的代码与数据），以及 Chris Olah 的博客和 Distill 上的文章。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 16:02 · https://www.youtube.com/watch?v=IHZwWFHWa-w

## #33 · 第 3 天

    反向传播（backpropagation）是高效计算代价函数负梯度的核心算法。负梯度的每个分量反映代价函数对各个权重和偏置的敏感度（比如某条边对应的分量是 3.2、另一条边是 0.1，哪怕只微调前者一点点，引起的代价变化也是后者的 32 倍）。讲者提到自己当初学反向传播时，最让人头晕的就是各种符号和下标追踪，但一旦拆开来看，它每一步的效果其实都相当直观，只是许多微小的调整一层层叠在了一起。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 1:43 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 反向传播 · 用于高效计算代价函数负梯度的核心算法，通过将误差引起的调整需求从输出层逐层向后传递来确定各参数的更新方向与比例。

## #34 · 第 3 天

    这一集我们先完全不管数学记号，只盯住单个训练样本——比如一张手写数字“2”的图片。假设网络还没训练好，输出层的激活值看起来很随机（例如 0.5、0.8、0.2……）。我们不能直接动手去改输出层的激活值，我们能控制的只有权重和偏置；但先记下我们“希望”输出层发生什么变化会很有帮助：我们希望代表“2”的那个神经元调高，其余神经元全部调低，而且期望调整的幅度应该正比于当前值与目标值之间的差距。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 3:07 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #35 · 第 3 天

    再放大一点，只看“数字 2”这一个我们想调高的输出神经元。它的激活值是由前一层所有激活值的加权和加上偏置、再经过 Sigmoid 或 ReLU 算出来的，因此有三条不同的途径可以合力提高它的激活值：第一，调高偏置；第二，调高权重；第三，改变前一层的激活值。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 4:42 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #36 · 第 3 天

    先看权重怎么调：不同的权重影响力并不相同。那些与前一层“最亮”的神经元相连的权重影响最大，因为它们乘以了更大的激活值。对这个训练样本而言，调高这些权重对最终代价的影响，会比调高连着较暗神经元的权重更大——记住，梯度下降关心的不只是升或降，而是哪条路“性价比最高”。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:14 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #37 · 第 3 天

    讲者顺带提到，这至少在某种程度上让人联想到神经科学里的赫布理论（Hebbian theory），常被概括为“一起激发的神经元会连在一起”。不过讲者也明确谨慎地声明，自己无法断言人工神经网络与生物大脑的运作是否相同，这句类比本身也带有几个限定条件，只是作为一个很松散的类比很有意思。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 5:55 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 赫布理论 · 神经科学中的学习假说，常概括为“一起激发的神经元会连接得更紧密”（neurons that fire together wire together）。

## #38 · 第 3 天

    再看第三条途径——改变前一层的激活值：凡是与“数字 2”神经元通过正权重相连的前层神经元，我们希望它们变得更亮；通过负权重相连的，则希望它们变暗。同样地，追求变化大小与对应权重大小成正比，能带来最高的性价比。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 6:41 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #39 · 第 3 天

    当然，我们同样不能直接修改前一层神经元的激活值，只能把这些期望变化记录下来。但要注意，刚刚只是“数字 2”这一个输出神经元的愿望；别忘了我们还希望其余所有输出神经元变得更不活跃，它们各自也对倒数第二层该怎么变有自己的想法。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:12 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #40 · 第 3 天

    于是，我们把“数字 2”的愿望和所有其他输出神经元的愿望（同样按各自权重大小和自身需要调整的幅度加权）加在一起。这正是“反向传播”这个名字的由来：把这些期望效果加起来后，就得到了一份希望倒数第二层如何微调的清单；有了这份清单，就可以递归地把完全相同的流程套用到决定倒数第二层的那些权重和偏置上，一层层往回推进。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 7:42 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #41 · 第 3 天

    把视角稍微再拉远一点：以上全都是单个“2”样本一厢情愿的愿望。如果只听这一个“2”的，网络最终就会被激励得把所有图片都猜成 2。所以必须对每一个其他训练样本都走一遍同样的反向传播流程，记下每个样本希望怎么改权重和偏置，最后把这些期望改动求平均。粗略地说，这组汇总并平均后的微调量，就是上一集提到的代价函数负梯度，或者至少与之成正比。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 8:28 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #42 · 第 3 天

    在实践中，每走一步梯度下降都要把数万个训练样本的影响全部算一遍再相加，对计算机来说实在太耗时了。因此常见的替代做法是：先把训练数据随机打乱，然后切分成许多“小批量”（mini-batch），比如每批放 100 个样本，每次只根据这一个小批量算一步。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:33 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 小批量 · 将打乱后的训练数据切分成的小组（例如每组 100 个样本），每次只用一组来估算梯度并更新参数。

## #43 · 第 3 天

    用小批量算出来的方向并不是基于全部训练数据的真实梯度，所以它不是下山最精确高效的路线；但每个小批量通常已经能给出一个相当不错的近似，更重要的是带来了巨大的计算加速。如果画出轨迹，标准梯度下降像一个谨慎计算每一步精确方向后才慢吞吞迈步的人，而这种做法则有点像一个醉汉跌跌撞撞下山，虽然路线摇晃，但步子迈得飞快。这种技术就叫做“随机梯度下降”（stochastic gradient descent）。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 9:56 · https://www.youtube.com/watch?v=Ilg3gGewQ5U
    术语 · 随机梯度下降 · Stochastic Gradient Descent（SGD），利用随机打乱后切分的小批量样本近似计算梯度并快速迭代更新参数的方法。

## #44 · 第 3 天

    讲者最后还强调了一点：要让这套算法（以及许多其他机器学习方法）真正跑起来，你往往需要大量带人工标注的训练数据（例如 MNIST 里由人标好的数万张图片），而获取这些标注数据本身就是机器学习工作中的常见挑战。
    出处 · 03_backpropagation-intuitively-deep-learning-chapter- · Backpropagation, intuitively | Deep Learning Chapter 3 · 11:57 · https://www.youtube.com/watch?v=Ilg3gGewQ5U

## #45 · 第 4 天

    这一集在默认你看过第 3 集的基础上，稍微正式地进入微积分。讲者提醒，这部分内容至少有一点令人困惑是非常正常的，因此要经常暂停下来思考；而主要目标，是展示机器学习领域通常如何看待微积分里的链式法则，这和大多数微积分入门课的讲法不太一样。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 0:04 · https://www.youtube.com/watch?v=tIeHLnjs5U8
    术语 · 链式法则 · 微积分中求复合函数导数的法则，把总体变化率拆成相邻环节微小变化率之比相乘。

## #46 · 第 4 天

    我们先从一个极简网络开始：每层只有 1 个神经元，整张网只由 3 个权重和 3 个偏置决定。我们把注意力集中在最后两个神经元之间的连接上，用带括号的上标 (L) 标明层号（注意这不是幂次方，只是为了把下标留给后面的神经元编号）：最后一层激活值记为 a(L)，前一层激活值记为 a(L−1)，期望输出记为 y（比如 y 可能是 0 或 1），那么这单个训练样本的代价就记作 C0 = (a(L) − y)2。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 0:39 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #47 · 第 4 天

    为了写起来更省事，我们给加权和取个专门的名字 z(L) = w(L)a(L−1) + b(L)，然后再把它喂进非线性函数（如 Sigmoid 或 ReLU）得到 a(L) = σ(z(L))。你可以这样想象它们的关系：w(L)、a(L−1) 和 b(L) 一起算出 z(L)，接着算出 a(L)，最后连同常数 y 一起算出代价 C0。当然，a(L−1) 本身也会受到更前面权重和偏置的影响，不过现在我们先聚焦这最后一步；而且所有这些量都只是普通数字，不妨把每个数字都想象成各自在一条小巧的数轴上取值。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 1:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #48 · 第 4 天

    第一个目标是搞清代价函数对权重 w(L) 的敏感度，也就是求导数 ∂C0/∂w(L)。你可以把 ∂w 想成对权重做的一丁点微小扰动（比如改变 0.01），把 ∂C0 想成由此引起的代价变化，我们想要的就是两者的比值。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 2:41 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #49 · 第 4 天

    在概念上，对 w(L) 的微小扰动会先引起 z(L) 的微小变化，进而引起 a(L) 的变化，最终直接影响 C0。于是我们把总比值拆成三个相邻比值的乘积，这就是链式法则：∂C0/∂w(L) = (∂z(L)/∂w(L)) · (∂a(L)/∂z(L)) · (∂C0/∂a(L))。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 3:08 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #50 · 第 4 天

    接着逐项求导：第一，∂C0/∂a(L) = 2(a(L) − y)，它的大小正比于网络输出与目标值之间的差距，差距越大，即使微小改动也可能会对最终代价产生很大影响；第二，∂a(L)/∂z(L) 就是 Sigmoid（或你选用的其他非线性函数）的导数 σ'(z(L))；第三，∂z(L)/∂w(L) 在这里正好等于 a(L−1)。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 3:56 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #51 · 第 4 天

    讲者觉得人很容易一头扎进公式里，忘了停下来提醒自己这些符号的含义：看最后一项，权重微调能对最后一层产生多大影响，取决于前一个神经元有多强——这正是上一集说的“一起激发就一起连接”。还要记得，这里算的只是单个样本的导数，完整代价函数的导数需要把所有训练样本算出来的该表达式求平均，而这也只是整个梯度向量里的一个分量。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 4:45 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #52 · 第 4 天

    虽然这只是众多偏导数中的一个，但讲者指出它其实已经完成了超过一半的工作。比如要算代价对偏置 b(L) 的敏感度，表达式几乎一模一样，只需把 ∂z(L)/∂w(L) 换成 ∂z(L)/∂b(L)，而看公式就知道这个导数就是 1。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 5:40 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #53 · 第 4 天

    同样地，这正是“反向传播”发力的地方：要看代价函数对前一层激活值 a(L−1) 有多敏感，只需把链式法则开头的导数换成 ∂z(L)/∂a(L−1)，它正好等于权重 w(L)。即使我们无法直接改动前一层的激活值，记下这个导数也很有用，因为接下来只要不断往回迭代这套链式法则，就能算出代价对更早层权重和偏置的敏感度。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:06 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #54 · 第 4 天

    你可能会觉得每层只有 1 个神经元太简陋了，真实网络会不会复杂到爆炸？讲者坦言，当每层有多个神经元时，其实变化并没有那么大，主要只是多了一些用来追踪位置的下标而已。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:43 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #55 · 第 4 天

    我们用下标 k 索引第 L−1 层的神经元，用下标 j 索引第 L 层的神经元。单样本代价变成对最后一层所有神经元求平方差之和：C0 = Σ (a(L)j − yj)2；连接第 k 个神经元到第 j 个神经元的权重记作 w(L)jk（下标顺序看似有点反直觉，但正好和第 1 集权重矩阵的索引一致）。对某个特定权重求导的链式法则表达式，形式上与单神经元时基本一样，讲者也建议你可以暂停下来自己对照每一项。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 6:59 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## #56 · 第 4 天

    真正发生变化的，是代价函数对前一层某一个神经元激活值 a(L−1)k 的偏导数：因为这一个神经元同时连着下一层的多个神经元（比如 a(L)0、a(L)1 等），它会通过多条不同路径影响代价函数，所以在求偏导时，必须把所有路径传回来的影响加在一起。一旦知道了代价对倒数第二层激活值的敏感度，就可以对更前面所有层的权重和偏置重复完全相同的过程——差不多就是这样了，这些链式法则表达式共同给出了梯度向量里的每个分量，让网络得以反复下山最小化代价；不过讲者也补充说，这里面叠着很多层次的复杂度，如果一下子没完全消化也很正常。
    出处 · 04_backpropagation-calculus-deep-learning-chapter-4 · Backpropagation calculus | Deep Learning Chapter 4 · 8:28 · https://www.youtube.com/watch?v=tIeHLnjs5U8

## 图

### 图 1 · 第 1 天

    alt · 四层神经网络结构示意图：输入层784个像素神经元，两层各16个隐藏神经元，输出层10个数字神经元
    图注 · 依据视频 01 3:08–4:33 的讲述绘制：784-16-16-10 四层网络结构与层间连接示意。
    SVG 文字 · ⋮
    SVG 文字 · ⋮
    SVG 文字 · 输入层
    SVG 文字 · 784 个像素
    SVG 文字 · ⋮
    SVG 文字 · ⋮
    SVG 文字 · 隐藏层 1
    SVG 文字 · 16 个神经元
    SVG 文字 · ⋮
    SVG 文字 · ⋮
    SVG 文字 · 隐藏层 2
    SVG 文字 · 16 个神经元
    SVG 文字 · 输出层
    SVG 文字 · 10 个数字 (0–9)
    SVG 文字 · 总共将近 13,000 个权重和偏置

### 图 2 · 第 3 天

    alt · 提高输出神经元激活值的三条途径：调高偏置、调高权重（最亮连接影响最大）、以及希望前一层神经元按权重正负变亮或变暗并向后汇总
    图注 · 依据视频 03 4:42–8:20 的讲述绘制：单神经元调整的三条途径与愿望向后传播过程。
    SVG 文字 · 前一层神经元
    SVG 文字 · 很亮（激活高）
    SVG 文字 · 较暗（激活低）
    SVG 文字 · ③ 希望正权重相连的变亮
    SVG 文字 · ② 调高权重
    SVG 文字 · 最亮连接的权重影响最大
    SVG 文字 · 目标输出神经元（如 2）
    SVG 文字 · 调高
    SVG 文字 · ① 调高偏置 b
    SVG 文字 · （与其他输出神经元共同传回愿望）
    SVG 文字 · 汇总期望，向后传播

### 图 3 · 第 4 天

    alt · 单神经元最后一层计算图：w(L)、a(L-1) 和 b(L) 计算出 z(L)，再经激活函数得到 a(L)，并与 y 共同算出 C0
    图注 · 依据视频 04 1:45–3:56 的讲述绘制：单神经元最后一层计算链路与链式法则三项比值。
    SVG 文字 · w(L)
    SVG 文字 · a(L-1)
    SVG 文字 · b(L)
    SVG 文字 · z(L)
    SVG 文字 · a(L)
    SVG 文字 · y
    SVG 文字 · C0
    SVG 文字 · ∂z/∂w = a(L-1)
    SVG 文字 · ∂a/∂z = σ'(z)
    SVG 文字 · ∂C0/∂a = 2(a-y)

## 表外内容

### 首页

    3Blue1Brown · 深度学习系列 · 中文学习版
    神经网络、梯度下降与反向传播
    4 天学完，每天 18–20 分钟。对应原课 Neural Networks 第 1–4 集，从网络结构、梯度下降到反向传播的直觉与微积分推导。
    每天这样学
    热身（2 分钟）：第 1 天先猜再学；第 2 天起先回忆前一天要点，再看答案。
    今天学（7–9 分钟）：按视频讲述顺序拆成小节，带原文出处与核心图示。
    马上试（3 分钟）：当场做 2–3 道选择题，检验当天最容易混淆的概念。
    用到你身上（5–6 分钟）：用自己的话写下一段笔记或联系实际场景，保存留档。
    开始今天的学习

### 第 1 天

    第 1 天 · 约 20 分钟
    什么是神经网络？从 784 个像素到 13,000 个旋钮
    明白“神经元”和“激活值”在这个经典网络里具体指什么
    分清权重（weight）与偏置（bias）各自控制什么
    理解为什么整张网络本质上只是一个带参数的数学函数

#### 1 热身：先猜一猜 2 分钟

    如果把一张 28×28 像素的手写数字“3”图片喂给神经网络，输入层大约需要多少个“神经元”？每个神经元里装的又是什么？
    想好了，看答案
    对应 28×28 = 784 个像素，输入层就有 784 个神经元。在这里，每个神经元本质上只装一个 0 到 1 之间的数字，代表对应像素的灰度值（0 代表纯黑，1 代表纯白）。

#### 2 今天学 9 分钟

    为什么手写数字识别很难写成普通程序
    补充理解 · 不是课程原话 讲者在此处（0:49）口头说的是“between 0 and 10”，但在 3:46 明确说明输出层共 10 个神经元、分别代表 0 到 9 这 10 个数字，因此正文按 0 到 9 表述。
    神经元、激活值与四层结构
    依据视频 01 3:08–4:33 的讲述绘制：784-16-16-10 四层网络结构与层间连接示意。
    理想中的“分层拆解”动机
    权重、偏置与 Sigmoid 压缩
    13,000 个旋钮与矩阵向量写法
    补充理解 · 不是课程原话 你可以把“矩阵乘法 + 偏置向量 + 压缩函数”想象成工厂流水线的一道标准工序：784 个原料数字经过 16 套不同的配方（权重矩阵的 16 行）和门槛调整（偏置），同时产出 16 个半成品激活值，接着再送进下一道工序。
    想深入：现代网络为什么较少用 Sigmoid 而常用 ReLU？ 可跳过 · 约 2 分钟
    在视频结尾，讲者采访了深度学习理论博士 Lisha Li（任职于提供本片部分资助的 Amplify Partners）。讲者提到早期网络某种程度上受生物神经元“激活或不激活”类比的启发，用 Sigmoid 把加权和压缩到 0 到 1 之间。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 17:03 · https://www.youtube.com/watch?v=aircAruvnKk
    Lisha Li 指出这种做法如今有点老派了，相对较少的现代网络还会使用 Sigmoid，而 ReLU（Rectified Linear Unit）似乎更容易训练。ReLU 就是取 0 和 a 的最大值：当超过特定阈值时它就是恒等函数（原样输出），未超过时则不激活（输出 0）。她认为这某种程度上也部分受到生物神经元激活机制的启发，算是一种简化；早期使用 Sigmoid 时训练非常困难，后来人们尝试 ReLU，发现它在极深神经网络中恰巧效果非常好。
    术语 · ReLU · Rectified Linear Unit（修正线性单元），公式为 max(0, a)，负数归零、正数原样输出。
    出处 · 01_but-what-is-a-neural-network-deep-learning-chapter · But what is a neural network? | Deep learning chapter 1 · 17:30 · https://www.youtube.com/watch?v=aircAruvnKk
    一句话记住 一个基础神经网络本质上是一个带约 13,000 个可调参数（权重和偏置）的复合函数：权重决定关注什么模式，偏置决定激活门槛，再经压缩函数逐层传递。

#### 3 马上试 3 分钟

    小测 · d1q1
    在层间计算时，“权重”和“偏置”的分工有什么不同？
    选项 a · 权重决定神经元什么时候激活，偏置决定它关注哪些像素
    选项 b · 权重决定神经元关注什么模式，偏置决定加权和需要多高才开始明显激活
    选项 c · 权重只在输入层到隐藏层使用，偏置只在输出层使用
    正确答案 · b
    答案：B。按照视频中的解释，权重（正负与大小）决定神经元在挑选什么像素或前层模式，而偏置是在套用 Sigmoid 之前加上的数值，用来调节加权和需要达到多高，神经元才会开始有意义地激活。
    小测 · d1q2
    关于视频结尾访谈中提到的 Sigmoid 与 ReLU，以下哪种说法符合讲者与嘉宾的表述？
    选项 a · 现代所有深度网络都已经彻底禁止使用 Sigmoid
    选项 b · ReLU 会把所有输入都压缩到 0 到 1 之间
    选项 c · 如今相对较少的现代网络使用 Sigmoid，ReLU 似乎更容易训练，在极深网络中恰巧效果很好
    正确答案 · c
    答案：C。嘉宾 Lisha Li 明确说的是“相对较少的现代网络”用 Sigmoid，ReLU“似乎更容易训练”，在极深网络中“恰巧效果很好”，它取 max(0, a)，并不会把正数压到 1 以内。

#### 4 用到你身上 6 分钟

    想一个你平时工作或生活中需要“做判断/分类”的简单场景（比如判断一封邮件是不是垃圾邮件、或者挑出成熟的水果），试着模仿“输入特征 → 加权和 + 偏置 → 压缩判断”的思路，写下 2–3 个输入特征，并说明哪个特征你可能会给较大的正权重或负权重。
    练习提示 · 例如：判断邮件是否紧急。特征1：标题含“加急”（正权重）；特征2：发件人是系统自动通知（负权重）；偏置：只有综合得分够高才提醒我。
    卡住了？把这段提问复制给任意一个 AI。 复制提问
    复制提问 · 我刚学了神经网络基础结构：输入层数值经过权重加权求和、加上偏置，再经过激活函数输出 0~1 的结果。请帮我把下面这个生活/工作场景拆解成 3 个输入特征，并举例说明正权重、负权重和偏置分别起什么作用。我的背景是：____
    完成第 1 天
    明天学：梯度下降——计算机到底怎么自动调出这 13,000 个参数？

### 第 2 天

    第 2 天 · 约 20 分钟
    梯度下降：神经网络如何学习（以及它没学会什么）
    理解代价函数如何把“网络有多烂”变成一个可优化的数值
    看懂梯度下降与“下山找局部最小值”的直观联系，以及负梯度的另一种读法
    认清这个 96% 准确率的网络究竟学到了什么、又在哪些地方显得“并不聪明”

#### 1 热身：回忆昨天 2 分钟

    昨天我们把整个神经网络看作一个函数：它接收多少个输入数字，吐出多少个输出数字，内部大约有多少个可调参数？
    想好了，看答案
    它接收 784 个像素灰度值作为输入，吐出 10 个代表数字 0–9 的输出激活值，内部大约有 13,000 个权重和偏置参数。
    记得没记住

#### 2 今天学 9 分钟

    训练与测试：从随机乱猜到衡量“有多烂”
    从单变量斜率到 13,000 维的梯度下降
    负梯度的另一层理解：哪些旋钮“性价比”最高
    96% 的准确率背后，网络真的学会了吗？
    补充理解 · 不是课程原话 你可以把“没见过随机噪声”的盲目自信理解成：一个学生只做过标准选择题，从未见过“以上皆非”的选项，考试时遇到乱码题目也会硬挑一个最像的选项填上去，而且涂卡涂得特别用力。
    想深入：深度网络是在“理解规律”还是“死记硬背”？ 可跳过 · 约 2 分钟
    视频最后几分钟再次回到与 Lisha Li 的访谈片段（你可能还记得上一集介绍过她），讨论了两篇探究现代图像识别网络究竟如何学习的论文。第一篇论文把一个图像识别效果很好的深度网络拿来，在训练前把所有图片的标签随机打乱。虽然测试准确率肯定不会比随机瞎猜更好，但它依然能在训练集上达到和正常标签数据集一样的训练准确率——也就是说，这个网络上百万个权重足以让它把随机数据硬生生背下来，这让人不禁发问：最小化代价函数到底有没有学到某种图像结构，还是只是死记硬背？
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 17:38 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    半年后在 ICML 发表的另一篇论文则指出这些网络其实在做比纯背诵更聪明一点的事：如果在随机数据集上训练，准确率/误差曲线下降得非常慢，几乎呈线性，网络很难找到合适的局部最小值；而如果在有正确标签的结构化数据集上训练，开头稍微摸索一阵后曲线就会下降得非常快。Lisha Li 还提到几年前另一篇论文（对网络层做了较多简化）的结论：在优化地形中，这些网络往往学到的局部最小值其实具有同等质量，因此某种意义上只要数据集是有结构的，网络就应该更容易找到好解。
    出处 · 02_gradient-descent-how-neural-networks-learn-deep-le · Gradient descent, how neural networks learn | Deep Learning Chapter 2 · 18:54 · https://www.youtube.com/watch?v=IHZwWFHWa-w
    一句话记住 神经网络的“学习”就是反复沿代价函数的负梯度方向小步微调参数以逼近局部最小值，但能分对测试图并不意味着它一定学出了人类直觉里的特征。

#### 3 马上试 3 分钟

    小测 · d2q1
    关于梯度下降找到的结果，以下哪项描述更符合视频内容？
    选项 a · 它通常逼近某个局部最小值，落在哪个山谷取决于随机起点，不保证是全局最小
    选项 b · 只要步长与斜率成正比，就一定能找到全局最小的代价
    选项 c · 人工神经元采用 0/1 二元开关，是为了让梯度下降每一步更干脆
    正确答案 · a
    答案：A。视频明确指出，根据随机起点不同，可能落入不同的局部最小值，不保证是全局最小值；步长正比于斜率时，接近谷底步子会越来越小，某种程度上能帮你避免冲过头；而且为了保证代价函数平滑以便下山，人工神经元才需要连续激活值，而不是二元开关。
    小测 · d2q2
    在非空间视角下，代价函数负梯度向量里每个分量的“大小”代表什么？
    选项 a · 代表该神经元在输入图片里的像素亮度
    选项 b · 代表这个权重必须被固定成多少
    选项 c · 大约表示改动哪个权重或偏置对降低代价更重要（更有性价比）
    正确答案 · c
    答案：C。负梯度分量的正负号告诉我们该调高还是调低，而它们的相对大小则编码了各个权重和偏置对代价函数的相对重要性（视频里比喻为“bang for your buck”）。
    小测 · d2q3
    把随机噪声图片喂给这个准确率约 96% 的手写数字网络时，它会怎样表现？
    选项 a · 输出层 10 个神经元几乎都不亮，表示“不确定”
    选项 b · 它会自信地给出某个胡乱的分类结果
    选项 c · 它会自动拒绝输出并重新初始化权重
    正确答案 · b
    答案：B。网络并不会感到不确定，反而会非常自信地给出一个无意义的分类答案，很大程度上是因为它的训练环境只包含居中的清晰数字，代价函数也从未激励它表达“不确定”。

#### 4 用到你身上 6 分钟

    结合今天学到的“盲目自信”与“局部最小值”，想一想你在生活或工作中见过的某套评分规则、推荐算法或自动化工具：它是不是也只在“熟悉的题型”上表现很好，一旦遇到异常输入（类似随机噪声）就会给出离谱但看似笃定的结果？写下你的观察。
    练习提示 · 例如：公司简历筛选关键词系统，遇到正常简历能大致归类，但遇到把技能词堆在页脚的异常排版时也会给高分，因为它从未被教过识别异常格式。
    卡住了？把这段提问复制给任意一个 AI。 复制提问
    复制提问 · 我刚学了梯度下降和代价函数，还了解到即使测试准确率达到 96% 的模型，面对随机噪声也会盲目自信地乱猜，而且权重可能根本没学出人类以为的规律。请帮我用这个思路分析一个我熟悉的日常工具或算法，说说它的“训练环境局限”可能带来什么误判。我的背景是：____
    完成第 2 天
    明天学：反向传播——单靠一张训练图，愿望是怎么一层层往回传的？

### 第 3 天

    第 3 天 · 约 18 分钟
    反向传播的直观理解：把“愿望”一层层往回传
    看懂面对单张训练图片时，改变某个输出神经元激活值的三条途径
    理解为什么算法要叫做“反向”传播，以及为什么必须对所有样本的愿望求平均
    分清标准梯度下降与随机梯度下降（mini-batch）在算力与路线上的差异

#### 1 热身：回忆昨天 2 分钟

    为什么说只看“负梯度方向”还不够，我们还可以把负梯度向量看成一份“性价比清单”？
    想好了，看答案
    因为负梯度的每个分量不仅用正负号指明参数该调高还是调低，各分量的相对大小还大约反映了代价函数对每个权重和偏置的敏感度，告诉我们改动哪些参数能带来更显著的代价下降。
    记得没记住

#### 2 今天学 8 分钟

    先忘掉下标，只看一张“2”的图片
    提高一个神经元的三种途径
    依据视频 03 4:42–8:20 的讲述绘制：单神经元调整的三条途径与愿望向后传播过程。
    把所有“愿望”汇总并往回传
    为什么实际训练用“小批量”而不是全量样本
    补充理解 · 不是课程原话 如果把训练比作调音师调一台有一万多个旋钮的音响：全量梯度下降是让几万名听众全部听完一遍再汇总意见，调一次旋钮要等很久；随机梯度下降则是每次随机请 100 位听众给个大概反馈就立刻微调，虽然每次意见有点偏，但调得飞快，很快就能把音调准。
    一句话记住 反向传播负责从输出层误差出发，把单个样本“希望怎么改”按偏置、权重和前层激活三条路拆解并汇总往回传；实际训练时再用随机小批量（mini-batch）快速近似全量梯度。

#### 3 马上试 3 分钟

    小测 · d3q1
    在反向传播里，我们记录“希望前一层某些神经元变得更亮或更暗”，这是因为什么？
    选项 a · 我们可以直接在代码里把前一层的激活值强行改成想要的数字
    选项 b · 我们不能直接改激活值，但把这些期望加总后，就能继续往回算出更早层权重和偏置该怎么调
    选项 c · 这样可以跳过对权重和偏置的调整，只训练激活值
    正确答案 · b
    答案：B。视频反复强调我们无法直接修改激活值，只能控制权重和偏置；记录下所有输出神经元对前一层的期望变化并加总后，就能把调整要求递归地往回传播给更早层的权重和偏置。
    小测 · d3q2
    与全量梯度下降相比，使用 mini-batch 的随机梯度下降（SGD）有什么特点？
    选项 a · 每一步不是最精确的下山方向，但算得快得多，往往能给出相当不错的近似
    选项 b · 每一步都能算出完全精确的真实负梯度，而且速度更快
    选项 c · 它不需要打乱训练数据，也不需要求平均
    正确答案 · a
    答案：A。小批量只用了部分数据（如 100 个样本），算出的不是精确的全量负梯度，但能带来显著的计算加速并给出不错近似，轨迹就像“步子很快的醉汉下山”。

#### 4 用到你身上 5 分钟

    回顾一个你在学习或工作中“根据反馈复盘改进”的经历（比如改稿、做菜或练球）：你是等收集齐所有人的意见才改一版（类似全量梯度下降），还是每收到一小波反馈就快速试改一版（类似 mini-batch 随机梯度下降）？这两种节奏各有什么利弊？
    练习提示 · 例如：写周报或做产品原型时，先找 3–5 个同事快速看一版就改（mini-batch），比等全公司开大会收集意见再改快得多，但偶尔会被某几个人的偏好带偏一点。
    卡住了？把这段提问复制给任意一个 AI。 复制提问
    复制提问 · 我刚学了反向传播的直觉（把误差的调整愿望按影响大小逐层往回传）以及随机梯度下降（用 mini-batch 快速近似全量梯度）。请结合我的背景，帮我设计一个“小步快跑收反馈”的小实验，对比全量汇总与小批量迭代的区别。我的背景是：____
    完成第 3 天
    明天学：反向传播的微积分——把“愿望和影响比例”写成精确的链式法则。

### 第 4 天

    第 4 天 · 约 18 分钟
    反向传播背后的微积分：链式法则与多路径求和
    看懂单神经元网络里的基本记号（a(L)、z(L)、w(L)、b(L)、C0）
    理解 ∂C0/∂w(L)、∂C0/∂b(L) 与 ∂C0/∂a(L−1) 如何由链式法则算出
    弄清从单神经元推广到多神经元时，下标与“多路径求和”发生了什么变化

#### 1 热身：回忆昨天 2 分钟

    在直观理解里，调高哪个权重对提高目标神经元激活值的“性价比”最高？
    想好了，看答案
    与前一层最亮的神经元（即激活值最大的神经元）相连的权重影响最大，因为权重会乘上对应的激活值。
    记得没记住

#### 2 今天学 8 分钟

    从每层只有 1 个神经元的极简网络起步
    依据视频 04 1:45–3:56 的讲述绘制：单神经元最后一层计算链路与链式法则三项比值。
    用“微小扰动”看懂链式法则
    顺手求出对偏置与前一层激活值的导数
    推广到每层有多个神经元
    补充理解 · 不是课程原话 多路径求和可以想成：一个员工同时向 10 位主管汇报（对应下一层 10 个神经元），想知道这位员工工作变动对公司总业绩的影响，就得把他对 10 位主管业绩的影响分别算出来再加总。
    一句话记住 反向传播的微积分核心就是沿着计算链把导数逐段相乘（链式法则），遇到前层神经元连接多个下游神经元时，就把所有路径的影响加总。

#### 3 马上试 3 分钟

    小测 · d4q1
    在单神经元链式法则推导中，∂z(L)/∂w(L)、∂z(L)/∂b(L) 与 ∂z(L)/∂a(L−1) 分别等于什么？
    选项 a · 分别是 1、a(L−1)、w(L)
    选项 b · 分别是 w(L)、1、a(L−1)
    选项 c · 分别是 a(L−1)、1、w(L)
    正确答案 · c
    答案：C。因为 z(L) = w(L)a(L−1) + b(L)，所以对 w(L) 求导得 a(L−1)，对 b(L) 求导得 1，对 a(L−1) 求导得 w(L)。
    小测 · d4q2
    从每层 1 个神经元推广到每层多个神经元时，求代价对前一层某激活值 a(L−1)k 的偏导数有什么关键变化？
    选项 a · 不需要再用链式法则，直接等于对应权重
    选项 b · 因为该神经元通过多条路径影响下一层多个神经元，需要把各条路径的贡献相加
    选项 c · 只需要保留通向最大输出神经元的那一条路径
    正确答案 · b
    答案：B。视频明确指出，在多神经元情况下，对特定权重求导的表达式基本相同，但对前一层激活值求导时，由于它同时影响 a(L)0、a(L)1 等多个下游神经元，必须把各条路径相加。

#### 4 用到你身上 5 分钟

    不看上面的公式，试着用自己的话把 ∂C0/∂w(L) 的三项乘积写出来，并解释每一项各自回答了什么问题（提示：谁对谁的敏感度）。
    练习提示 · 1. 改一点权重，加权和 z 变多少（取决于前层激活值 a^(L-1)）；2. z 变一点，输出激活 a 变多少（取决于激活函数导数）；3. a 变一点，代价 C0 变多少（正比于输出和目标的差）。
    卡住了？把这段提问复制给任意一个 AI。 复制提问
    复制提问 · 我刚学了反向传播的微积分推导，用链式法则把代价对权重的导数拆成三项乘积，并在多神经元时对前层激活值做多路径求和。请出 1 道带具体数字（比如 w=2, a_prev=0.5, y=1）的极简手算小练习，带我走一遍这三项的数值计算。我的背景是：____
    完成第 4 天
    接下来做章末小测

### 章末小测

    章末小测 · 6 题
    把 4 天内容串起来检验一下
    小测 · t1
    1. 在第 1 集搭建的基础手写数字识别网络（784-16-16-10）中，为什么说整个网络本质上只是一个函数？
    选项 a · 因为它只能输出一个 0 到 1 之间的数字
    选项 b · 因为它接收 784 个数字作为输入，经过约 13,000 个参数控制的矩阵乘法与压缩函数，吐出 10 个数字作为输出
    选项 c · 因为它的权重和偏置在训练前后永远不会改变
    正确答案 · b
    答案：B。每一个神经元都可以看作一个函数，整张网络合起来就是一个输入 784 个数字、输出 10 个数字、包含约 13,000 个可调参数的复杂复合函数。
    小测 · t2
    2. 为什么人工神经元在基础梯度下降框架下需要连续变化的激活值（而不是生物神经元式的 0/1 二元开关）？
    选项 a · 为了让代价函数有平滑的输出，从而能通过小步下山逼近局部最小值
    选项 b · 因为计算机无法表示 0 和 1 这两个整数
    选项 c · 为了让随机噪声输入时所有输出都变成 0.5
    正确答案 · a
    答案：A。第 2 集提到，梯度下降需要代价函数有平滑的输出才能一步步往山下走，这就是人工神经元采用连续激活值的原因。
    小测 · t3
    3. 关于第 1 集设想的“第二层学小边缘、第三层拼圆环和线段”，实际训练完这个 784-16-16-10 网络后发生了什么？
    选项 a · 网络精确学出了人类期待的孤立小边缘和圆环，因此准确率达到 100%
    选项 b · 网络完全无法分类任何新图片，准确率只有 10%
    选项 c · 网络准确率约 96%，但第一层到第二层的权重看起来几乎随机、只在中间有松散图案，并非设想中的孤立小边缘
    正确答案 · c
    答案：C。视频第 2 集揭晓，网络虽然在测试集上达到了约 96% 的准确率，但可视化权重后发现它并没有学出孤立的小边缘，而是落进了一个能分对大部分数字但模式松散的局部最小值。
    小测 · t4
    4. 为什么反向传播需要把所有训练样本（或一个 mini-batch）计算出的期望调整量求平均，而不能只看单个样本？
    选项 a · 因为单个样本算不出链式法则的导数
    选项 b · 因为只听单个样本（如一张“2”）的愿望，会激励网络把所有图片都猜成 2
    选项 c · 因为求平均能把 13,000 个参数减少到 10 个
    正确答案 · b
    答案：B。第 3 集指出，单个“2”的样本只想让数字 2 变亮、其他变暗，如果只听它的，网络最终会被激励得把所有图都判成 2；代价函数本身就是所有训练样本代价的平均。
    小测 · t5
    5. 在标准梯度下降和随机梯度下降（SGD）的对比中，哪种比喻更贴切？
    选项 a · 全量梯度下降像谨慎算准每一步方向的慢行者；SGD 像步子飞快但路线摇晃的醉汉下山
    选项 b · 全量梯度下降路线更摇晃，但每一步都比 SGD 快
    选项 c · 两者路线完全相同，只是起名不同
    正确答案 · a
    答案：A。第 3 集用这个经典比喻说明：mini-batch 每次只用一小批（如 100 个）样本估算方向，虽不是最精确的下山方向，但计算加速巨大。
    小测 · t6
    6. 在第 4 集的微积分表达式 ∂C0/∂w(L) = (∂z(L)/∂w(L)) · (∂a(L)/∂z(L)) · (∂C0/∂a(L)) 中，哪一项在直观上对应“一起激发的神经元连得更紧”？
    选项 a · ∂C0/∂a(L) = 2(a(L) − y)
    选项 b · ∂a(L)/∂z(L) = σ'(z(L))
    选项 c · ∂z(L)/∂w(L) = a(L−1)
    正确答案 · c
    答案：C。权重微调对加权和 z(L) 的影响正比于前一层神经元的激活值 a(L−1)，前层越亮，该权重的变化对代价的影响就越大。

### 错题本

    错题本
    需要再看一眼的题

### 页面其他说明

    3Blue1Brown · 深度学习第1-4章 · 每日学习版
    开始 第 1 天 第 2 天 第 3 天 第 4 天 章末小测 错题本
    横滑切换学习日
    内部改版说明
