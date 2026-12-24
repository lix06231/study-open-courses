# 字幕时间索引

全部为 YouTube 自动字幕（source: auto）。`[?]` 表示听写拿不准，正文避免依赖。05 号文件对应原课第 6 集（原课第 5 集不在本章）。

## 01 Introduction | Deep Learning Tutorial 1 (Tensorflow Tutorial, Keras & Python)（3:33）
时长 3:33，英文约 602 词

https://www.youtube.com/watch?v=Mubj_fqiAv8

- 0:00 开始一套用 Python 讲的深度学习教程，面向绝对初学者，不需要深度学习背景
- 0:08 需要的前置：一点 Python、pandas 和机器学习
- 0:16 Python：跟他的 Python 播放列表学前 16 集（"16 video 1 6"）
- 0:24 pandas：可以（maybe）跟前 9 集，弄清 pandas 里的数据清洗流程
- 0:32 机器学习：跟他的机器学习播放列表，"probably few of those tutorials"，举例 SVM、决策树、线性回归
- 0:46 列表里也有项目，不做项目也可以；之后再来学这套深度学习系列
- 0:55 未来几周陆续制作视频，做好一个就加进播放列表
- 1:04 你需要的只是：愿意学、一台还不错的电脑（"you don't need any - computer" [?] 中间词没听清）、Python/pandas/机器学习基础
- 1:21 用 Keras（字幕 "Kira's"，听写错）和 TensorFlow；"I might use PyTorch as well but I'm not sure"
- 1:29 会尽量讲简单，因为深度学习"especially is little heavy on mathematics and statistics"，人们常跟不上这些概念
- 1:43 目标：任何新手，即使没有数学或统计背景，也能跟下来，"hopefully" 写出一些深度学习程序
- 1:58 需要的数学概念会在系列中逐步讲（"tutorial place oh" = playlist）
- 2:07 会用简单的数据集，便于理解
- 2:15 也会提供练习题，"I'm not promising anything"，看他的时间安排；让你练习并贴出答案
- 2:23 NVIDIA 送他一块 Titan RTX GPU（字幕 "r-tx"），顶级，约 2,500 美元，免费赠送
- 2:37 感谢 NVIDIA 支持；"you will have to use GPU if you are performing any heavy deep learning jobs"（"chops" = jobs）
- 2:45 计划发开箱视频，并用 NVIDIA GPU 自己装一台 PC
- 2:55 "you probably don't need to do all of that"，用笔记本电脑也能跑
- 3:04 如果打算在自己电脑上跑深度学习任务，NVIDIA 是"perfect GPU"
- 3:11 "III is to work for any video" [?]（疑为 I used to work for Nvidia，视频 02 1:50 他明确说过曾在 NVIDIA 工作）
- 3:18 十年前在设备驱动开发团队，给这些 GPU 写驱动（"Wester was" [?] 疑为 drivers）
- 3:25 "now I will be using the CPU for doing deep learning jobs" [?]（上下文疑为 GPU）
- 3:33 下一集讲深度学习为什么火起来

## 02 Why deep learning is becoming so popular? | Deep Learning Tutorial 2 (Tensorflow2.0, Keras & Python)（5:22）
时长 5:22，英文约 876 词

https://www.youtube.com/watch?v=yfsTZbwgMSE

- 0:00 2003 年他用 C++ 实现了反向传播算法，是大学最后一年的项目
- 0:06 神经网络的概念已经存在很多年，那为什么最近几年深度学习火起来？
- 0:15 本集讨论 "few reasons"（没有报总数）
- 0:24 **原因 1**：数据量增长。如今任何企业都有某种 "idea adoption" [?]（疑为 IT adoption）
- 0:32 企业用软件管理业务，还有手机 App；几年前不是这样 → 业务交易数据量在增长
- 0:48 社交媒体：很多人发照片、点赞/点踩等 → 能做 Twitter 情感分析这类有趣的事
- 1:03 "deep learning works better if the volume of data is higher"；神经网络的一般原则：需要海量数据
- 1:12 业务数据和个人数据都在增长，所以现在做深度学习说得通
- 1:27 **原因 2**：硬件进步。2003 年他的笔记本只有 500 MB 内存"500 or even less"，跑深度学习任务要几个小时
- 1:34 现在同样的任务在他的电脑上几秒钟跑完
- 1:43 还有专用硬件：GPU 和 TPU
- 1:50 GPU 首先想到 NVIDIA；"i used to work for nvidia"，见证了 GPU 的演进
- 1:57 GPU 擅长并行计算，深度学习正适合
- 2:07 TPU：讲者说是 "tensorflow processing unit"，Google 最近开始造
- 2:15 "there also you can learn a deep learning job" [?]（疑为 run）
- 2:22 这些硬件进步让普通人能在本地或云上跑任务
- 2:36 **原因 3**：Python 和开源生态，"this is probably the most important reason"
- 2:44 2003 年用 C++，难写，需要是软件工程师
- 2:52 Python 很容易，"even a student who is in the fifth grade can learn python"
- 3:01 很多数学家、统计背景的人不会编程，也能几天学会 Python 写深度学习程序；以前不可能
- 3:18 C++、Java 难学；Python 容易，任何人几天学会编程，有数学统计背景就能做深度学习
- 3:33 另一方面：深度学习框架 PyTorch（Facebook）、TensorFlow（Google），免费安装，就能写用神经网络的程序
- 3:57 **另一个原因（未编号）**：云。没有 GPU/TPU 可以租云服务器，不用投资硬件
- 4:13 买 GPU、TPU 或高配电脑 "you might have to spend a lot of money"；现在想玩，租台云电脑即可
- 4:22 入门门槛 "overall is becoming less and less"：成本和学习曲线两方面
- 4:36 **再一点（未编号）**：AI 热潮，每家公司都想做 AI
- 4:43 Google 宣布从 mobile first 转向 AI first；"every big companies are not following" [?]（疑为 now following）
- 4:50 不做机器学习/AI 就 "kind of running behind"
- 4:58 "majority of the business executives" 想投钱到 AI 和机器学习，进一步加速深度学习发展
- 5:06 "these are some of the reasons why deep learning is taking off"
- 5:15 下一集用一个简单类比讲什么是神经网络

## 03 What is a neuron? | Deep Learning Tutorial 3 (Tensorflow Tutorial, Keras & Python)（16:40）
时长 16:40，英文约 2532 词

https://www.youtube.com/watch?v=VhRtaziEWd4

- 0:00 今天讲单个神经元的神经网络背后的理论
- 0:08 数据集：年龄、是否买了保险；想建一个函数，给定年龄预测是否买保险
- 0:18 这就是二分类问题：输入年龄，输出 0 或 1；0 = 不买，1 = 买（字幕 "person might buy insurance"）
- 0:36 跟过他机器学习教程的人会记得这个数据集
- 0:51 逻辑回归那一集是本集前置，链接在简介；不想看他也会讲理论
- 1:19 逻辑回归 "is basically an algorithm that can be used for classification problem"
- 1:27 散点图：x 轴年龄，y 轴 0 和 1
- 1:45 用线性回归可以画一条最佳拟合线（线性回归见他的教程第 2、3 集）
- 2:15 不可能画一条线穿过所有点，所以找最佳拟合线
- 2:33 这条线就是预测函数；预测 85 岁的 "dadima"（祖母）会不会买
- 2:46 x=85 时线上的值大于 1；高于 0.5 就判买
- 3:03 0.5 及以上买，以下不买 → 红色分界
- 3:10 大约 42 岁开始买保险（"around 42 years"）
- 3:17 这个问题上线性回归 "works perfectly fine"，但有一个问题
- 3:26 数据里出现离群点：一些年纪很大的已投保者
- 3:34 最佳拟合线被拉平；用 0.5 划界，会把某些点误分类
- 3:56 分界变成 48 岁及以上才买
- 4:11 如果画成另一种线（S 形）就好得多，不会误分那些点
- 4:18 当然还会有一些离群点
- 4:25 "machine learning all we are doing is coming up with some best guess function it might not be perfect and that's fine but most of the data points this works okay"
- 4:42 形状像字母 S，叫 sigmoid 或 logit 函数
- 4:51 只是个名字，别被数学术语吓到，很简单
- 5:06 公式：1 / (1 + e^(−z))；e 是欧拉数
- 5:13 欧拉数像 π 一样是常数，约 2.71（讲者说 2.71）
- 5:21 "why is it 2.71 universe decided it to be that way"，类比人有两条腿两只眼
- 5:40 这个函数把输入 z 转换到 0 到 1 之间
- 5:46 例：z=200 → e^(−200) 很小 → 结果接近 1
- 6:11 z 为负数 → 那一项很大 → 结果趋向 0
- 6:28 大的正值压到 1，负方向超过某点压到 0
- 6:54 为什么需要 sigmoid？分两步
- 7:00 第 1 步：仍用线性回归画直线 y = mx + b，x 是年龄，b 是 bias（偏置）
- 7:32 第 2 步：对它套 sigmoid，直线变成 S 形；取第 1 步的输出转成曲线，更适合分类
- 8:05 x 是年龄；"Z is nothing but if person will buy the insurance"（讲者把输出也叫 Z）
- 8:14 分类只关心 0 和 1
- 8:23 回归：连续输出，如房价预测，给卧室数、平方英尺，得出 40 万或 50 万美元
- 8:46 分类：0/1、垃圾邮件/非垃圾邮件，即类别；sigmoid 正为此
- 8:55 小于 0.5 判 0，大于 0.5 判 1
- 9:11 用线性回归解方程，就是求出 m 和 b
- 9:18 本例 m = 0.042，b = −1.53；不是随便写的，是保险数据集的真实值
- 9:42 他逻辑回归教程里：系数 m = 0.0415 → 约 0.042；截距 −1.527 → 约 −1.53
- 10:06 "these are the numbers I am putting on my PPT"
- 10:17 两步合在一起：先用 m、b 算 y，再套 sigmoid
- 10:26 这个两步函数就是逻辑回归
- 10:35 输入 35 岁：先算 y……"you will get point 48"（没讲清 0.48 是 y 还是 sigmoid 输出；自行验算：y≈−0.06，sigmoid≈0.485，应是 sigmoid 输出）
- 10:57 0.48 < 0.5 → 不买，所以用红色
- 11:14 输入 43 岁（字幕 "40 T 43" [?]）→ 0.57 > 0.5 → 买（验算 sigmoid(0.276)≈0.569 支持 43）
- 11:21 "you won the lottery"（玩笑）
- 11:28 这已经像一个神经元了：圆圈里的东西就是神经元
- 11:36 神经元 = 第一部分线性方程 + 第二部分激活函数
- 11:44 激活函数就是这里的 sigmoid
- 11:51 类比：家里的 LED 灯，激活=开，未激活=关，0 1 0 1
- 12:00 sigmoid 把任何值转到 0 和 1 之间 → 可以分类
- 12:16 "logistic regression you can think of it as a simple like a single neuron"
- 12:25 刚才只用了一个特征
- 12:32 术语：年龄叫 feature / input parameter / independent variable；是否买保险是 dependent variable
- 12:47 可以有多个因素：年龄、收入、教育
- 13:04 收入高可能会买；"might depend not only on age but on income and education"
- 13:13 没受教育、没有健康意识的人 "might not buy insurance"
- 13:21 三个特征 → 一个新方程；系数 0.08、0.2 等是"out of thin air"随手写的，没有计算 [?]（具体数字听写不清）
- 13:39 一般写法：w1·x1 + w2·x2 + w3·x3；这些常数叫 weights（权重），x 是特征，b 是 bias
- 14:04 用求和符号表示：Σ wi·xi + b（讲者说 i 从 0 到 n）
- 14:19 可以是 5 个、10 个、100 个特征
- 14:36 画成神经网络：单个神经元，输入 x1 x2 x3（年龄、收入、教育），权重 w1 w2 w3
- 15:06 第一步算加权和，再用激活函数（sigmoid）转到 0–1
- 15:22 输出 ≥ 0.5 → 神经元被激活（yes）；< 0.5 → 未激活
- 15:38 "if you know logistic regression" 你已经懂神经元
- 15:44 以后讲更多数学和理论，本集只讲单个神经元
- 15:59 之后用 TensorFlow 写 Python 代码，建这个单神经元网络做预测
- 16:16 求点赞评论

## 04 Neural Network Simply Explained | Deep Learning Tutorial 4 (Tensorflow2.0, Keras & Python)（10:58）
时长 10:58，英文约 1682 词

https://www.youtube.com/watch?v=ER2It2mIagI

- 0:00 不用繁重数学，简单到高中生也能懂
- 0:08 一群从没见过考拉的学生；考拉是澳大利亚的可爱动物
- 0:21 任务：训练这群学生，给一张图，判断里面有没有考拉
- 0:36 做成团队合作，每人一项职责：Mike 只负责眼睛，Mohan 只负责鼻子
- 0:49 每人负责从图里检测考拉身体的一个特定部位
- 0:57 打分 0–1：0 = 肯定不是考拉眼睛；0.5 = 像但不确定，"maybe 50 50"；1 = 肯定是
- 1:12 怎么训练也很重要，后面讲；先假设他们已训练好
- 1:28 Mike 成了考拉眼睛专家，Mohan 成了鼻子专家
- 1:42 给狮子图：Mike 打 0.03，眼睛是圆眼球但不像考拉的
- 1:58 鼻子也打个分；分数 > 0.5 就说是考拉的眼睛/鼻子
- 2:07 扩展：Shakib 负责耳朵（字幕 shakib/sakib/saket/sakhib，拼写不定 [?]）
- 2:16 三人把结果交给 Serena（字幕 saturna/serenade [?]），她判断图里是否有考拉的脸
- 2:33 Serena 用一个公式（公式在画面上，字幕未读出）
- 2:41 考拉鼻子很突出，和其他动物不同 → 突出特征给更多权重
- 3:03 根据三人分数用公式算脸分
- 3:12 示例分数：脸分 0.79 > 0.5 → 是考拉脸
- 3:27 狮子图：脸分 0.15，"remotely looking like koala's face"
- 3:44 其余同学：Jyoti 检测腿，Chain [?] 检测尾巴，交给 Nidhi 判断是否有考拉身体
- 4:00 Serena 和 Nidhi 交给 Sergey 给最终答案，他也用某种公式
- 4:08 这里给脸更多权重，因为识别人或动物时通常更看重脸
- 4:24 这种团队合作就是神经网络；每个人是一个神经元
- 4:39 每人做一个子任务，把结果传给下一组
- 4:48 Serena、Nidhi = 隐藏层；Mike、Mohan 等 = 输入层/第一层；Sergey = 输出层/最后一层
- 4:56 这是一个训练好的神经网络
- 5:04 最重要的是怎么训练、怎么检测这些特征
- 5:14 设想学生还没训练；放进教室，给一张图
- 5:28 一开始随机猜：Mike 随机猜有没有考拉眼睛，大家都随机猜，Sergey 给结论
- 5:42 Sergey 出教室问主管（supervisor），主管知道正确答案
- 5:51 Sergey："这看起来不是考拉"；主管："错了，这是考拉"
- 6:00 Sergey 回教室说"这其实是考拉"；Serena、Nidhi 告诉 Mike、Mohan、Shakib "下次小心"
- 6:23 他们利用犯错的经验；错误从 Sergey 传到 Serena、Nidhi，再到其余人
- 6:38 这个过程叫 backward error propagation（反向误差传播）
- 6:46 把反馈传给其余人，让他们调整权重
- 6:52 拿 n 张考拉图重复同样过程
- 7:15 小组不断调整权重（"adjusting their brains"），直到得出正确答案
- 7:24 给成千上万张图（"thousands or ten thousand"），训练后小组越来越会识别考拉脸
- 7:40 起初错很多，随时间不断改进
- 7:47 怎么改进权重：用导数和一些数学；推荐 3Blue1Brown 的视频
- 8:03 神经网络的灵感来自人脑
- 8:12 类比：小时候学自行车，摔倒、再试、再摔，最终掌握
- 8:20 大脑有数十亿 "and maybe trillions" 个神经元，训练过程一直在进行
- 8:35 误差回路/反向传播反馈在神经元间进行，神经元之间的权重不断调整，直到犯错最少
- 8:44 你学深度学习时，大脑里也在进行深度学习
- 9:00 有软件工程背景的人可能会说这更像分布式计算：每人做明确任务，结果在后面汇总
- 9:18 "it is okay to think that way" 但这不是神经网络最有趣的部分
- 9:26 最迷人的是训练本身：你不告诉每个学生做什么，他们自己聪明地找出要做的子任务/特征
- 9:50 背后有数学，以后的视频讲
- 9:57 现实中面对复杂数据集，你不知道该看哪些特征
- 10:04 只要建一个网络：输入层、几个隐藏层、输出层，网络会自己找出来
- 10:20 每个神经元会找出自己的子任务；你要做的就是给它大量数据
- 10:28 求评论反馈；系列会讲 CNN、RNN、激活函数等，用 TensorFlow 写代码并配练习

## 05 Pytorch vs Tensorflow vs Keras | Deep Learning Tutorial 6 (Tensorflow Tutorial, Keras & Python)（2:09）
时长 2:09，英文约 345 词

https://www.youtube.com/watch?v=z-ZR_8BZ1wQ

（原课第 6 集）

- 0:00 讲 PyTorch、TensorFlow、Keras 的区别
- 0:08 PyTorch 和 TensorFlow 是两个最流行的深度学习框架；还有第三个 CNTK（Microsoft），没那么流行
- 0:17 PyTorch 来自 Facebook，TensorFlow 来自 Google
- 0:23 Keras 不是完整的深度学习框架，只是包在 TensorFlow、CNTK、Theano 外面的一层好用的封装（wrapper）
- 0:31 以前直接用 TensorFlow 或 CNTK 编程没那么容易，"a little difficult"
- 0:46 于是创建了 Keras 作为封装，提供便利
- 1:03 代码片段（画面上）；安装 Keras：pip install keras（字幕 "paper install" 为听写错）
- 1:12 TensorFlow 2.0 把 Keras 做成了 TensorFlow 库的一部分；另一段代码从 tensorflow 里直接用 keras
- 1:21 本系列不单独安装 Keras，只用 TensorFlow 和内置的 Keras 的便捷 API
- 1:44 以前单独用 Keras 可以指定后端，默认 TensorFlow，可以改成 CNTK 或 Theano
- 1:53 本系列不深入这些，只在 TensorFlow 里用 Keras 写程序
- 2:09 结束
