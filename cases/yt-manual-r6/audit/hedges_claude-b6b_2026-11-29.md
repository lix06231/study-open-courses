# 分寸词核对清单

按出处附近的字幕筛查，请读上下文判断。

## 今天学

### #11 · 第 1 天 · 可能缺 · 而且，这算是人们对分层结构抱有的一种希望

    01_but-what-is-a-neural-network-deep-learning-chapter [7:47] · might · but this is a hope that we might have, a sort of goal with the layered structure like this.
    01_but-what-is-a-neural-network-deep-learning-chapter [7:47] · sort of · but this is a hope that we might have, a sort of goal with the layered structure like this.
    01_but-what-is-a-neural-network-deep-learning-chapter [8:00] · might · And even beyond image recognition, there are all sorts of intelligent things you might want to do that break down into layers of abstraction.

### #19 · 第 2 天 · 可能缺 · 所谓让网络“学习”，就是需要一个算法：给

    02_gradient-descent-how-neural-networks-learn-deep-le [1:34] · maybe · And remember, the motivation we had in mind here for the layered structure was that maybe the second layer could pick up on the edges,
    02_gradient-descent-how-neural-networks-learn-deep-le [1:34] · could · And remember, the motivation we had in mind here for the layered structure was that maybe the second layer could pick up on the edges,
    02_gradient-descent-how-neural-networks-learn-deep-le [1:41] · might · and the third layer might pick up on patterns like loops and lines, and the last one could just piece together those patterns to recognize digits.
    02_gradient-descent-how-neural-networks-learn-deep-le [1:41] · could · and the third layer might pick up on patterns like loops and lines, and the last one could just piece together those patterns to recognize digits.

### #25 · 第 2 天 · 待查 · 把复杂度稍微提高一点，换成 2 个输入、

    02_gradient-descent-how-neural-networks-learn-deep-le [6:55] · a bit · Bumping up the complexity a bit, imagine instead a function with two inputs and one output.
    02_gradient-descent-how-neural-networks-learn-deep-le [7:01] · might · You might think of the input space as the xy-plane, and the cost function as being graphed as a surface above it.

### #33 · 第 3 天 · 待查 · 反向传播（backpropagation

    03_backpropagation-intuitively-deep-learning-chapter- [2:34] · a little · just a little bit, it's going to cause some change to the cost, and that change is 32 times greater than what the same wiggle to that second weight would give.

### #41 · 第 3 天 · 待查 · 把视角稍微再拉远一点：以上全都是单个“2

    03_backpropagation-intuitively-deep-learning-chapter- [8:28] · a bit · And zooming out a bit further, remember that this is all just how a single training example wishes to nudge each one of those weights and biases.

### #47 · 第 4 天 · 待查 · 为了写起来更省事，我们给加权和取个专门的

    04_backpropagation-calculus-deep-learning-chapter-4 [2:10] · might · This is a lot of terms, and a way you might conceptualize it is that the weight, previous action and the bias all together are used to compute z,

### #51 · 第 4 天 · 待查 · 讲者觉得人很容易一头扎进公式里，忘了停下

    04_backpropagation-calculus-deep-learning-chapter-4 [4:45] · I think · Now I don't know about you, but I think it's easy to get stuck head down in the formulas without taking a moment to sit back and remind yourself of what they all mean.

## 想深入

### 深读 #1 · 第 1 天 · 可能缺 · 在视频结尾，讲者采访了深度学习理论博士

    01_but-what-is-a-neural-network-deep-learning-chapter [16:54] · a little · I've been a little slow to progress in the probability series this summer, but I'm jumping back into it after this project, so patrons you can look out for updates there.
    01_but-what-is-a-neural-network-deep-learning-chapter [17:15] · I think · So Lisha one thing I think we should quickly bring up is this sigmoid function.
    01_but-what-is-a-neural-network-deep-learning-chapter [17:19] · kind of · As I understand it early networks use this to squish the relevant weighted sum into that interval between zero and one, you know kind of motivated by this biological analogy of neurons either being inactive or active.

### 深读 #2 · 第 1 天 · 可能缺 · Lisha Li 指出这种做法如今有点老

    01_but-what-is-a-neural-network-deep-learning-chapter [17:30] · kind of · Exactly. But relatively few modern networks actually use sigmoid anymore. Yeah. It's kind of old school right? Yeah or rather ReLU seems to be much easier to train.
    01_but-what-is-a-neural-network-deep-learning-chapter [17:30] · seems · Exactly. But relatively few modern networks actually use sigmoid anymore. Yeah. It's kind of old school right? Yeah or rather ReLU seems to be much easier to train.
    01_but-what-is-a-neural-network-deep-learning-chapter [17:39] · kind of · And ReLU, ReLU stands for rectified linear unit? Yes it's this kind of function where you're just taking a max of zero
    01_but-what-is-a-neural-network-deep-learning-chapter [17:47] · sort of · and a where a is given by what you were explaining in the video and what this was sort of motivated from I think was a partially by a biological analogy with how neurons would either be activated or not.
    01_but-what-is-a-neural-network-deep-learning-chapter [17:47] · I think · and a where a is given by what you were explaining in the video and what this was sort of motivated from I think was a partially by a biological analogy with how neurons would either be activated or not.
    01_but-what-is-a-neural-network-deep-learning-chapter [18:01] · kind of · And so if it passes a certain threshold it would be the identity function but if it did not then it would just not be activated so it'd be zero so it's kind of a simplification.

### 深读 #4 · 第 2 天 · 可能缺 · 半年后在 ICML 发表的另一篇论文则指

    02_gradient-descent-how-neural-networks-learn-deep-le [18:54] · a little · And so half a year later at ICML this year, there was not exactly rebuttal paper, but paper that addressed some aspects of like, hey, actually these networks are doing something a little bit smarter than that.
    02_gradient-descent-how-neural-networks-learn-deep-le [19:03] · almost · If you look at that accuracy curve if you were just training on a random data set that curve went down very slowly, almost in a linear fashion. So you’re really struggling to find that local minimum of the right weights.
    02_gradient-descent-how-neural-networks-learn-deep-le [19:12] · a little · Whereas if you're actually training on a structured dataset, one that has the right labels, you fiddle around a little bit in the beginning,
    02_gradient-descent-how-neural-networks-learn-deep-le [19:20] · kind of · but then you kind of dropped very fast to get to that accuracy level, and so in some sense it was easier to find that local maxima.
    02_gradient-descent-how-neural-networks-learn-deep-le [19:38] · tend to · layers, but one of the results was saying how if you look at the optimization landscape, the local minima that these networks tend to learn are actually of equal quality,
