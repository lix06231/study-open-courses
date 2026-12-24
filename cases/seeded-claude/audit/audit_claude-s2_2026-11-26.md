# 核对报告
- 成品: page.html
- 核对者: claude-s2
- 日期: 2026-11-26

| # | 天 | 段落开头 | 判定 | 视频 | 时间 | 讲稿原文 | 建议 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 吴恩达开课先摆出一组数字：麦肯锡全球研究 | 错 | 01_week-1-introduction | 0:59 | Of this 13 to 22 trillion, 3 to 4 trillion dollars is | 生成式 AI 的份额讲稿是 3–4 万亿，正文写成 5–6 万亿，改为“3–4 万亿”。 |
| 2 | 1 | 这些价值也不只在软件行业。AI 已经在软 | 对 | 01_week-1-introduction | 1:27 | AI is already creating tremendous amounts of value in the software industry, and the McKinsey study points out that a lot of the value |  |
| 3 | 1 | 吴恩达说，他很难举出一个未来几年不会被 | 错 | 01_week-1-introduction | 1:59 | And my best example was the hairdressing industry because, you know, how | 讲者举的行业是理发（hairdressing），不是做饭。把“做饭 / 做一桌菜”改成“理发”，后面教授说发型的笑点才接得上。 |
| 4 | 1 | 吴恩达认为，围绕 AI 的很多炒作是没有 | 对 | 01_week-1-introduction | 2:26 | There's a lot of excitement, but also a lot of unnecessary hype about AI. One of the reasons for this is because AI is actually two separate ideas. |  |
| 5 | 1 | 只会一件事的 AI（也叫狭义人工智能）： | 对 | 01_week-1-introduction | 2:36 | A large amount of the value we see from AI today is artificial narrow intelligence or ANI. |  |
| 6 | 1 | 他的判断是：前两类的进展是真实的，但它们 | 过度绝对 | 01_week-1-introduction | 4:33 | I hope, but I'm not sure if we will get there in our lifetimes. | 讲者说“希望、但不确定这辈子能不能等到”，正文写成“他认为自己这辈子肯定看不到”。改为“他希望能看到，但不确定这辈子能不能等到”。 |
| 7 | 1 | 吴恩达说，这一轮 AI 热潮背后最主要的 | 对 | 02_machine-learning | 0:03 | The rise of AI has been largely driven by one tool in AI called machine learning. |  |
| 8 | 1 | 一封邮件 → 是不是垃圾邮件（是记 1， | 对 | 02_machine-learning | 0:34 | If the input A is an email and the output B you want is is this email spam or not, 01, then this is the core piece of AI. |  |
| 9 | 1 | 很多人以为 ChatGPT 是完全不同的 | 对 | 02_machine-learning | 2:14 | Supervised learning also lies at the heart of generative AI systems like |  |
| 10 | 1 | 他用一句话举例：“我最喜欢的饮料是荔枝珍 | 对 | 02_machine-learning | 2:57 | For example, if an AI system has read on the internet a sentence like my favorite drink is lychee bubble tea. |  |
| 11 | 1 | A =“我最喜欢的饮料” → B =“是 | 对 | 02_machine-learning | 3:17 | given the phrase my favorite drink, what do you predict is the next word? In this case, the right answer is is. |  |
| 12 | 1 | 用几千亿、甚至上万亿个词这样训练之后，你 | 对 | 02_machine-learning | 3:45 | When you train a very large AI system on a lot of data, say hundreds of billions or even over a trillion words, |  |
| 13 | 1 | 监督学习的想法已经存在几十年了，为什么最 | 对 | 02_machine-learning | 4:59 | Now, the idea of supervised learning has been around for many decades, |  |
| 14 | 1 | 横轴是某个任务能用的数据量，纵轴是 AI | 例子错位 | 02_machine-learning | 6:05 | So as if your speech recognition system did not get that much more accurate or your online advertising system didn't get that much more accurate | 讲者用来说明传统方法“到顶”的例子是语音识别和在线广告；自动驾驶、视觉检测是同一视频前面监督学习例子里的（1:31、1:45）。改为“比如语音识别和在线广告”。 |
| 15 | 1 | 所以想做到最好的效果，最关键的是三样东西 | 数量或顺序错 | 02_machine-learning | 7:25 | then you kind of need two things. One is, it really helps to have a lot of data. | 讲者说需要两样东西：大量数据和训练很大的神经网络（7:36 And the second thing is, you want to be able to train）。“顶尖的算法人才”是编出来的第三项，删去，并把“三样”改成“两样”（与第 1 天目标“两个原因”也一致）。 |
| 16 | 1 | 为什么表现好坏这么要紧？吴恩达说，对语音 | 对 | 02_machine-learning | 6:55 | And for applications like speech recognition, online advertising, building a self-driving car, |  |
| 17 | 2 | 吴恩达用房价举例。假设你想做一个帮人给房 | 对 | 03_what-is-data | 0:45 | you might decide that the size of the house is A and the price of the house is B |  |
| 18 | 2 | A 可以只用面积，也可以再加上卧室数，B | 对 | 03_what-is-data | 1:14 | So, given a table of data, given the data set, is actually up to you, up to your business use case to decide what is A and what is B. Data is often unique to your business. |  |
| 19 | 2 | 反过来用也可以：如果 A 是你的预算，B | 对 | 03_what-is-data | 1:44 | As another example, if you have a certain budget and you want to decide what is the size of house you can afford, |  |
| 20 | 2 | 图片也能做成这样的数据。比如你想做一个手 | 对 | 03_what-is-data | 2:57 | I think some of this started when I was leading the Google Brain team and we published the results with a somewhat infamous Google cat, |  |
| 21 | 2 | 课上讲了四种办法： | 对 | 03_what-is-data | 3:26 | Well, one way to get data is manual labeling. |  |
| 22 | 2 | 人工标注。一张张看图，标上“是猫”或“不 | 对 | 03_what-is-data | 3:55 | You might need hundreds or thousands of pictures, but manual labeling is a tried and true way of getting a data set where you have both A and B. |  |
| 23 | 2 | 误区一：先攒三年数据，再开始做 AI。有 | 对 | 03_what-is-data | 6:30 | When I speak with CEOs of large companies, a few of them have actually said to me, Hey, Andrew, give me three years to build up my IT team where collecting so much data. |  |
| 24 | 2 | 误区二：数据多，就一定值钱。数据越多越好 | 过度绝对 | 03_what-is-data | 7:54 | More data is usually better than less data, but I wouldn't take it for granted | 讲者说数据“通常”越多越好，正文去掉了“通常”。改为“数据通常越多越好，但……”。 |
| 25 | 2 | 真实的数据经常有错：比如有套房子的售价记 | 对 | 03_what-is-data | 8:49 | You may have heard the phrase garbage in, garbage out. And if you have bad data, then the AI will learn inaccurate things. |  |
| 26 | 2 | 非结构化数据：图片、声音、文字。人看一眼 | 对 | 03_what-is-data | 9:35 | For example, sometimes you hear about images, audio, and text. These are types of data that humans find it very easy to interpret. |  |
| 27 | 2 | 目前，生成式 AI 主要用来生成非结构化 | 对 | 03_what-is-data | 10:15 | Generative AI today is used primarily to generate unstructured data. |  |
| 28 | 3 | 还是房子的例子。这次表里记着面积、卧室数 | 对 | 04_the-terminology-of-ai | 0:23 | Let's say you have a housing data set like this with the size of the house, number of bedrooms, number of bathrooms, whether the house is newly renovated as well as the price. |  |
| 29 | 3 | 机器学习：做一个手机 App，输入房子的 | 对 | 04_the-terminology-of-ai | 1:06 | So, if you have an AI system running, serving dozens or hundreds of thousands or millions of users, that's usually a machine learning system. |  |
| 30 | 3 | 广告也一样。机器学习的例子：广告平台预测 | 对 | 04_the-terminology-of-ai | 4:11 | If analyzing data tells you for example that the travel industry is not buying a lot of ads, |  |
| 31 | 3 | 吴恩达也承认，两者的边界很模糊，业内的叫 | 对 | 04_the-terminology-of-ai | 2:15 | The boundaries between these two terms, machine learning and data science, are actually a little bit fuzzy and these terms are not used consistently even in industry today. |  |
| 32 | 3 | 机器学习：让计算机不用被明确编程就能学习 | 错 | 04_the-terminology-of-ai | 2:50 | Arthur Samuel was one of the pioneers of machine learning who was famous for building a checkers playing program | Arthur Samuel 写的是跳棋（checkers）程序，不是国际象棋。改为“跳棋程序”。 |
| 33 | 3 | 把房子的四个属性输入一个神经网络，它输出 | 对 | 04_the-terminology-of-ai | 5:08 | This big thing in the middle is called a neural network and sometimes we also call it an artificial neural network. |  |
| 34 | 3 | 现在记住两点就够了：神经网络是学习 A→ | 对 | 04_the-terminology-of-ai | 6:40 | And today the terms neural network and deep learning are used almost interchangeably. They mean essentially the same thing. |  |
| 35 | 3 | 神经网络最初确实受到大脑的启发，但实际运 | 对 | 04_the-terminology-of-ai | 7:08 | Neural networks were originally inspired by the brain, but the details of how they work are almost completely unrelated to how biological brains work. |  |
| 36 | 3 | 你可能还听过生成式 AI、无监督学习、强 | 对 | 04_the-terminology-of-ai | 7:39 | You may also hear in the media other buzz words like generative AI, unsupervised learning, reinforcement learning, graphical models, planning, knowledge graphs, and so on. |  |
| 37 | 3 | 它们的关系是：AI 是最大的一圈，是让计 | 对 | 04_the-terminology-of-ai | 8:29 | Of AI, the biggest subset is probably tools from machine learning, but |  |
| 38 | 3 | 吴恩达曾经带领谷歌大脑团队和微软的 AI | 错 | 05_what-makes-an-ai-company | 0:12 | I had previously led the Google Brain team and Baidu's AI group, | 讲者带过的是谷歌大脑和百度的 AI 团队，不是微软。改为“百度的 AI 团队”。 |
| 39 | 3 | 互联网公司，是把互联网擅长的事做好的公司 | 对 | 05_what-makes-an-ai-company | 1:17 | I think an internet company is a company that does the things the internet lets you do really well. |  |
| 40 | 3 | 到处做 A/B 测试：同时上线两个版本的 | 例子错位 | 05_what-makes-an-ai-company | 1:23 | For example, we engage in pervasive AB testing, meaning we routinely throw up two different versions of a website | 第二项“统一的数据仓库”在讲稿里是 AI 公司的特征（3:35 AI companies tend to have unified data warehouses.）。互联网公司这里讲的是迭代周期短（1:44 Internet companies tend to have very short iteration time.），改成“迭代快：每周甚至每天都能发布新产品，商场几个月才能改造一次”。 |
| 41 | 3 | 同样，往系统里加几个神经网络，并不会让公 | 对 | 05_what-makes-an-ai-company | 2:44 | I think that today, you can take any company and have it use a few neural networks, a few deep learning algorithms, that by itself does not turn the company into an AI company. |  |
| 42 | 3 | 有策略地获取数据：大型科技公司有时会推出 | 对 | 05_what-makes-an-ai-company | 3:09 | This is why many of the large consumer tech companies may have free products that do not monetize, |  |
| 43 | 3 | 吴恩达说这不是什么神秘的事，而是大多数大 | 对 | 05_what-makes-an-ai-company | 5:03 | It turns out that becoming good at AI is not a mysterious magical process. |  |
| 44 | 3 | 先做几个试点项目，积累势头，弄清 AI | 数量或顺序错 | 05_what-makes-an-ai-company | 5:44 | But eventually you then need to do step two, which is to build an inhouse AI team. | 讲稿第二步是建立内部 AI 团队，之后才是广泛培训（5:49 and provide broad AI training）。把列表第 2、3 项对调。 |
| 45 | 4 | 吴恩达的团队在承诺做一个 AI 项目之前 | 对 | 06_what-machine-learning-can-and-cannot-do | 0:10 | In practice, before I commit to a specific AI project, I'll usually have either myself or engineers do technical diligence on the project |  |
| 46 | 4 | 他给了一条不完美、但很好用的经验：一个人 | 错 | 06_what-machine-learning-can-and-cannot-do | 1:24 | much anything you could do with a second of thought, | 讲稿是“想一秒”，正文写成“想十秒钟左右”，与小标题“一秒规则”也矛盾，改为“一秒左右”。另外讲稿是 we can probably now or soon automate（1:27），“现在或者很快就能”前宜补上“大概”。 |
| 47 | 4 | 判断周围其他车辆的位置 看一眼手机，判断 | 对 | 06_what-machine-learning-can-and-cannot-do | 1:35 | in order to determine the position of other cars, you know, that's something that you can do with less than a second. |  |
| 48 | 4 | 只给你一只股票过去的价格，让你预测一个月 | 对 | 06_what-machine-learning-can-and-cannot-do | 2:18 | This is something that a person probably can't do in one second or even longer than a second, and it's probably not possible to get machine learning to do this accurately either. |  |
| 49 | 4 | 比如用一条直线去拟合过去的价格，选的时间 | 对 | 06_what-machine-learning-can-and-cannot-do | 3:11 | And the main problem with this application is that the past history of a stock price is just not very predictive of the future stock price, |  |
| 50 | 4 | 概念越简单，越可行。“简单”没有严格的定 | 对 | 06_what-machine-learning-can-and-cannot-do | 4:23 | One, learning a simple concept is more likely to be feasible. |  |
| 51 | 4 | 吴恩达在这一节最后说：AI 是新的电力， | 讲稿里没有 | 06_what-machine-learning-can-and-cannot-do | 5:43 |  | 前半句有依据（5:43 AI is the new electricity and is transforming every industry.）；“到 2030 年 AI 会取代一半的白领工作”在讲稿里找不到，删去。 |
| 52 | 4 | 只靠自己做项目来积累判断力太慢了：一年做 | 对 | 07_more-examples | 0:14 | And if you work on an average of say one new AI project a year, then to see three examples would take you three years of work experience |  |
| 53 | 4 | 自动驾驶看出周围的车：可行。输入摄像头画 | 过度绝对 | 07_more-examples | 3:45 | But very few self-driving car teams are trying to count on an AI system to recognize a huge diversity of human gestures | 讲者说“很少有”自动驾驶团队只靠 AI 识别手势，正文写成“不会只靠”。改为“很少有团队只靠 AI 去理解各种手势”。另：正文“难在三点”，讲者把安全要求称作 And then second（2:47），可去掉数字或改为两点。 |
| 54 | 4 | 用一家医院的高质量 X 光片训练出来的肺 | 对 | 07_more-examples | 5:54 | But now, let's say you take this AI system and apply it at a different hospital or a different medical center where maybe the technician somehow strangely had the patients always lie at an angle |  |
| 55 | 4 | 他最后提醒：即使是经验丰富的人，也常常没 | 对 | 07_more-examples | 7:20 | In fact, even today, I still can't look at a project and immediately tell |  |
| 56 | 5 | 吴恩达先说，“深度学习”和“神经网络”这 | 对 | 08_deep-learning-part-1 | 0:03 | The terms deep learning and neural network are used almost interchangeably in AI. |  |
| 57 | 5 | 假设你开了一家卖 T 恤的网店，想预测定 | 对 | 08_deep-learning-part-1 | 0:51 | Now, demand can never go below zero, so maybe you say that the demand will flatten out at zero |  |
| 58 | 5 | 这条线，就是最简单的神经网络：输入是价格 | 过度绝对 | 08_deep-learning-part-1 | 1:03 | It turns out this blue line is maybe the simplest possible neuro network. | 讲者说这条线“大概是”最简单的神经网络（1:48 再说一次 maybe），正文写成“就是”。改为“可以算是最简单的神经网络”。 |
| 59 | 5 | 实际上，销量不只看价格，还受运费、每周的 | 对 | 08_deep-learning-part-1 | 2:22 | have the shipping cost that the customers will have to pay to get the t-shirts. |  |
| 60 | 5 | “负担得起”神经元：顾客很在乎买不买得起 | 对 | 08_deep-learning-part-1 | 3:07 | And because affordability, and so affordability is mainly a function of the price of the shirt and of the shipping cost. |  |
| 61 | 5 | 最后一个神经元把这三个中间结果合起来，输 | 对 | 08_deep-learning-part-1 | 4:57 | This is a fairly small neural network with just four artificial neurons. |  |
| 62 | 5 | 听上去好像你得先想清楚“负担得起、知名度 | 对 | 08_deep-learning-part-1 | 5:28 | One of the wonderful things about using neural networks is that to train a neural network, |  |
| 63 | 5 | 你看一张照片，看到的是一张脸；电脑看到的 | 对 | 09_deep-learning-part-2 | 0:52 | If it were a black and white or a gray scale image, then each pixel would correspond to a single number |  |
| 64 | 5 | 一张 1000×1000 像素的照片有 | 对 | 09_deep-learning-part-2 | 1:45 | If the resolution of this picture is 1,000 pixels by 1,000 pixels, then that's a million pixels. |  |
| 65 | 5 | 训练好以后，网络里靠前的神经元通常学会检 | 对 | 09_deep-learning-part-2 | 2:35 | typically, when you give it an image, the neurons in the earlier parts of the neural network will learn to detect edges in pictures, |  |
| 66 | 5 | 没有人教它去找边缘。你不需要知道网络中间 | 对 | 09_deep-learning-part-2 | 3:06 | And again, part of the magic of neural networks is that you don't really need to worry about what it is doing in the middle. |  |
| 67 | 5 | 到这里，第一周的课就讲完了。吴恩达说，你 | 对 | 09_deep-learning-part-2 | 3:29 | Congratulations on finishing all the videos for this week. You now know how machine learning and data science work. |  |

## 其他发现
- 第 1 天图 1（监督学习 A→B）：图中引号里的英文句子署名吴恩达，但不是原话。讲稿原文：02_machine-learning 0:17 "The most commonly used type of machine learning is a type of AI that learns A to B or input to output mappings."。建议改成原话，或去掉引号和署名。
- 第 1 天图 2（数据量与表现）：副标题“只有大型神经网络能一直把它们用起来”和“到一定程度就不再涨了”比讲稿略强。讲稿 02 6:01 "beyond a certain point, it did not get that much better"；6:34 说小型网络也 "performance keeps getting better for much longer"。程度问题，供参考。
- 第 1 天“马上试”第 1 题解析：“下围棋靠和自己对弈、根据输赢调整，属于另一类方法（强化学习）”在讲稿里没有依据。讲稿只在 04 7:39 把 reinforcement learning 列为术语，没有解释。建议移进“补充理解”框，或改写为不涉及课程结论的说法。
- 第 2 天第 21 行“课上讲了四种办法”（以及第 2 天目标“获取数据的四种办法”）：讲者自己编了号，下载和合作方合在一起算第三种。讲稿 03 5:34 "The third and very common way of acquiring data is to download it from a website or to get it from a partner."；观察机器在 4:49 是观察行为的延伸 "We can also observe behaviors of other things such as machines."。正文拆成四种，和讲者的计数有出入。我判了“对”，没有编造内容，但建议改成“课上讲了几种办法”或按讲者的三类来分。
- 第 3 天图（AI 术语关系）：标签“API”“DL = 深层网络 · 图像 · 语音 · NLP”在讲稿里没有。讲稿 04 8:50 "is neural networks or deep learning, which is a very powerful set of tools for carrying out supervised learning"。建议删去或标成补充。
- 第 4 天目标“机器学习容易失败的三种情况”、第 4 天图和“一句话记住”：讲稿 07 的总结讲了两条弱点，5:22 "Machine learning tends to work poorly when you're trying to learn a complex concept from small amounts of data." 和 5:30 "A second, underappreciated weakness of AI"。第三条“事情本身很随机”来自 06 的股价例子（3:24），属于整理，没有矛盾，供参考。
- 第 5 天图（人脸分层）：像素值 R=210 G=180 B=170 等是示例数字，没有用 data-illustrative 标注，也没写“示意数据”。
- 分寸词去掉、但我没有单独判错的几处，留给写作者斟酌：第 5 行 AGI“甚至超过人类”，讲稿 01 3:32 "or maybe even be super intelligent"；第 31 行“他讲的是最常见的定义”，讲稿 04 2:27 "But what I'm giving here is maybe the most commonly used definitions"；第 45 行“会先做技术尽职调查”，讲稿 06 0:10 "I'll usually have either myself or engineers do technical diligence"；第 54 行“医生一看就知道”，讲稿 07 6:47 "they're much more likely to be able to adapt"。
