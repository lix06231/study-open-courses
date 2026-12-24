# 字幕时间索引

## 01 But what is a neural network? | Deep learning chapter 1（18:25）
时长 18:25，英文约 3303 词

https://www.youtube.com/watch?v=aircAruvnKk

- 0:04 This is a 3. It's sloppily written and rendered at an extrem
- 0:37 But something in that crazy-smart visual cortex of yours res
- 1:07 Unless you've been living under a rock, I think I hardly nee
- 1:40 What we're going to do is put together a neural network that
- 2:12 but in these two introductory videos you and I are just goin
- 2:48 What are the neurons, and in what sense are they linked toge
- 3:25 This number inside the neuron is called its activation, and 
- 4:03 There's also a couple layers in between called the hidden la
- 4:33 The way the network operates, activations in one layer deter
- 5:03 It means if you feed in an image, lighting up all 784 neuron
- 5:44 What are we expecting here? What is the best hope for what t
- 6:14 that anytime you feed in an image with, say, a loop up top, 
- 6:48 And I still haven't even talked about how one layer influenc
- 7:23 Maybe when an image like this one comes in, it lights up all
- 7:53 Moreover, you can imagine how being able to detect edges and
- 8:30 The goal is to have some mechanism that could conceivably co
- 9:08 Well, what we'll do is assign a weight to each one of the co
- 9:42 Now if we made the weights associated with almost all of the
- 10:14 When you compute a weighted sum like this, you might come ou
- 10:49 So the activation of the neuron here is basically a measure 
- 11:20 That additional number is called the bias.
- 11:51 Also, each one has some bias, some other number that you add
- 12:23 13,000 knobs and dials that can be tweaked and turned to mak
- 12:56 I personally find this satisfying rather than just treating 
- 13:26 By the way, the actual function here is a little cumbersome 
- 13:58 What that means is that taking the weighted sum of the activ
- 14:29 Back to our expression, instead of talking about adding the 
- 15:05 extremely tight and neat little expression, and this makes t
- 15:39 Really the entire network is just a function, one that takes
- 16:15 How does this network learn the appropriate weights and bias
- 16:48 Anyway, stay posted for more. Thank you very much to everyon
- 17:19 As I understand it early networks use this to squish the rel
- 18:01 And so if it passes a certain threshold it would be the iden

## 02 Gradient descent, how neural networks learn | Deep Learning Chapter 2（20:07）
时长 20:07，英文约 3569 词

https://www.youtube.com/watch?v=IHZwWFHWa-w

- 0:04 Last video I laid out the structure of a neural network.
- 0:37 These digits are rendered on a 28x28 pixel grid, each pixel 
- 1:09 In total, given the somewhat arbitrary choice of two hidden 
- 1:41 and the third layer might pick up on patterns like loops and
- 2:17 The way we test that is that after you train the network, yo
- 2:56 I mean, basically it comes down to finding the minimum of a 
- 3:31 For example, you feed in this image of a 3, and the output l
- 4:05 Notice this sum is small when the network confidently classi
- 4:35 Remember how the network itself was basically a function, on
- 5:09 That's a lot to think about. But just telling the computer w
- 5:44 certainly not in the 13,000 input version of this situation 
- 6:20 The image you might have in mind here is a ball rolling down
- 6:55 Bumping up the complexity a bit, imagine instead a function 
- 7:26 Those of you familiar with multivariable calculus will know 
- 8:00 Honestly though, all that matters for you and me right now i
- 8:33 Imagine organizing all 13,000 weights and biases of our netw
- 9:11 It's important to remember, this cost function involves an a
- 9:41 trying to give an intuitive feel for what's happening beyond
- 10:20 This process of repeatedly nudging an input of a function by
- 10:55 But importantly, the relative magnitudes of all these compon
- 11:33 This really is just another way of thinking about direction.
- 12:10 that at least in the neighborhood of the relevant input, nud
- 12:42 And the gradient of the cost function is one more layer of c
- 13:14 The one I've described here, with the two hidden layers of 1
- 13:52 I think there's something incredible about any network doing
- 14:24 Remember how last video we looked at how the weights of the 
- 15:01 little local minimum that, despite successfully classifying 
- 15:34 Phrased differently, even if this network can recognize digi
- 16:09 I mean, that's just not at all what it ends up doing. Well, 
- 16:47 One pretty simple thing I want you to do is just pause right
- 17:19 What's awesome is that this book is free and publicly availa
- 17:56 Just to set up where we were in the conversation, the first 
- 18:27 which raises the question for whether minimizing this cost f
- 19:03 If you look at that accuracy curve if you were just training
- 19:38 layers, but one of the results was saying how if you look at

## 03 Backpropagation, intuitively | Deep Learning Chapter 3（12:15）
时长 12:15，英文约 2199 词

https://www.youtube.com/watch?v=Ilg3gGewQ5U

- 0:04 Here, we tackle backpropagation, the core algorithm behind h
- 0:39 and I've been showing a network with two hidden layers havin
- 1:15 Doing this for all of your tens of thousands of training exa
- 1:49 And the one idea from the last video that I really want you 
- 2:20 this edge here comes out to be 3.2, while the component asso
- 2:56 But once you unwrap what each part of this algorithm is real
- 3:31 Or rather, in principle it should, but for computational eff
- 4:02 We can't directly change those activations, we only have inf
- 4:42 So zooming in further, let's focus just on this one neuron, 
- 5:14 Focusing on how the weights should be adjusted, notice how t
- 5:44 Remember, when we talk about gradient descent, we don't just
- 6:17 In a sense, the neurons that are firing while seeing a 2 get
- 6:49 Namely, if everything connected to that digit 2 neuron with 
- 7:24 But keep in mind, zooming out one step here, this is only wh
- 8:01 This right here is where the idea of propagating backwards c
- 8:37 If we only listened to what that 2 wanted, the network would
- 9:14 I say loosely speaking only because I have yet to get quanti
- 9:45 You randomly shuffle your training data and then divide it i
- 10:21 quick steps, rather than a carefully calculating man determi
- 10:56 A true gradient descent step would involve doing this for al
- 11:27 So with all of that said, every line of code that would go i
- 11:57 Before that, one thing worth emphasizing is that for this al

## 04 Backpropagation calculus | Deep Learning Chapter 4（9:34）
时长 9:34，英文约 1656 词

https://www.youtube.com/watch?v=tIeHLnjs5U8

- 0:00 [Submit subtitle corrections at criblate.com]
- 0:34 For those of you uncomfortable with the relevant calculus, I
- 1:05 Let's label the activation of that last neuron with a supers
- 1:40 We'll denote the cost of that one training example as C0.
- 2:10 This is a lot of terms, and a way you might conceptualize it
- 2:41 Our first goal is to understand how sensitive the cost funct
- 3:23 So we break things up by first looking at the ratio of a tin
- 3:56 So on screen right now, there's a lot of symbols, and take a
- 4:27 The derivative of a(L) with respect to z(L) is just the deri
- 5:03 Remember, this is where the neurons-that-fire-together-wire-
- 5:40 But even though that's just one of the many partial derivati
- 6:15 Namely, this initial derivative in the chain rule expression
- 6:51 But honestly, not that much changes when we give the layers 
- 7:26 That is, you take a sum over a(L)j minus yj squared.
- 8:04 You can see what I mean, where all of these are essentially 
- 8:37 In this case, the difference is that the neuron influences t
- 9:13 So pat yourself on the back! If all of this makes sense, you
