"""给 body.html 的出处链接填时间戳，并把出处拆细到每一段。

时间依据 transcripts/INDEX.md（learn.deeplearning.ai 英文字幕）。
可重复运行：已经有出处的段落只更新 data-t，不会重复插入。
"""
import re

BASE = "https://learn.deeplearning.ai/courses/ai-for-everyone/lesson/"
V = {
    "intro": ("quis4/week-1-introduction", "Introduction"),
    "ml":    ("i76hs/machine-learning", "Machine Learning"),
    "data":  ("gf8y9/what-is-data%3F", "What is data?"),
    "term":  ("e58r6/the-terminology-of-ai", "The terminology of AI"),
    "co":    ("z96o8/what-makes-an-ai-company%3F", "What makes an AI company?"),
    "can":   ("qg6d5/what-machine-learning-can-and-cannot-do", "What ML can and cannot do"),
    "more":  ("r4or3/more-examples-of-what-machine-learning-can-and-cannot-do", "More examples"),
    "dl1":   ("nbzh5/non-technical-explanation-of-deep-learning-(part-1%2C-optional)", "Deep learning, Part 1"),
    "dl2":   ("vgjn4/non-technical-explanation-of-deep-learning-(part-2%2C-optional)", "Deep learning, Part 2"),
}

# (段落或列表项开头的文字, 视频, 时间)。开头文字必须在 body.html 里唯一。
MAP = [
    # 第 1 天
    ("吴恩达开课先摆出一组数字", "intro", "0:44"),
    ("这些价值也不只在软件行业", "intro", "1:27"),
    ("吴恩达说，他很难举出一个", "intro", "1:46"),
    ("吴恩达认为，围绕 AI 的很多炒作", "intro", "2:26"),
    ("他的判断是：前两类的进展是真实的", "intro", "3:40"),
    ("吴恩达说，这一轮 AI 热潮背后", "ml", "0:17"),
    ("很多人以为 ChatGPT 是完全不同", "ml", "2:14"),
    ("他用一句话举例", "ml", "2:57"),
    ("用几千亿、甚至上万亿个词", "ml", "3:45"),
    ("监督学习的想法已经存在几十年了", "ml", "4:59"),
    ("横轴是某个任务能用的数据量", "ml", "5:17"),
    ("所以想做到最好的效果", "ml", "7:20"),
    ("为什么表现好坏这么要紧", "ml", "6:55"),
    # 第 2 天
    ("吴恩达用房价举例", "data", "0:11"),
    ("A 可以只用面积", "data", "0:57"),
    ("反过来用也可以", "data", "1:44"),
    ("图片也能做成这样的数据", "data", "2:11"),
    ("课上讲了四种办法", "data", "3:20"),
    ("误区一：", "data", "6:30"),
    ("误区二：", "data", "7:38"),
    ("真实的数据经常有错", "data", "8:47"),
    ("非结构化数据：", "data", "9:31"),
    ("目前，生成式 AI 主要用来生成", "data", "10:15"),
    # 第 3 天
    ("还是房子的例子。这次表里", "term", "0:23"),
    ("广告也一样", "term", "3:36"),
    ("吴恩达也承认，两者的边界很模糊", "term", "2:15"),
    ("把房子的四个属性输入一个神经网络", "term", "4:43"),
    ("现在记住两点就够了", "term", "6:32"),
    ("神经网络最初确实受到大脑的启发", "term", "7:00"),
    ("你可能还听过生成式 AI", "term", "7:39"),
    ("它们的关系是", "term", "8:17"),
    ("吴恩达曾经带领谷歌大脑团队", "co", "0:12"),
    ("互联网公司，是把互联网擅长的事做好", "co", "1:17"),
    ("同样，往系统里加几个神经网络", "co", "2:42"),
    ("吴恩达说这不是什么神秘的事", "co", "4:45"),
    # 第 4 天
    ("吴恩达的团队在承诺做一个 AI 项目之前", "can", "0:10"),
    ("他给了一条不完美、但很好用的经验", "can", "1:17"),
    ("只给你一只股票过去的价格", "can", "2:06"),
    ("比如用一条直线去拟合", "can", "2:45"),
    ("概念越简单，越可行", "can", "4:23"),
    ("数据越多，越可行", "can", "5:02"),
    ("吴恩达在这一节最后说", "can", "5:43"),
    ("只靠自己做项目来积累判断力太慢了", "more", "0:03"),
    ("自动驾驶看出周围的车", "more", "0:44"),
    ("看懂行人对车做的手势", "more", "1:26"),
    ("从胸部 X 光片判断有没有肺炎", "more", "3:58"),
    ("只读教科书学会诊断肺炎", "more", "4:18"),
    ("用一家医院的高质量 X 光片", "more", "5:30"),
    ("他最后提醒", "more", "7:13"),
    # 第 5 天
    ("吴恩达先说，“深度学习”和“神经网络”", "dl1", "0:03"),
    ("假设你开了一家卖 T 恤的网店", "dl1", "0:23"),
    ("这条线，就是最简单的神经网络", "dl1", "1:03"),
    ("实际上，销量不只看价格", "dl1", "2:15"),
    ("最后一个神经元把这三个中间结果合起来", "dl1", "4:18"),
    ("听上去好像你得先想清楚", "dl1", "5:11"),
    ("你看一张照片，看到的是一张脸", "dl2", "0:38"),
    ("一张 1000×1000 像素的照片", "dl2", "1:45"),
    ("训练好以后，网络里靠前的神经元", "dl2", "2:35"),
    ("没有人教它去找边缘", "dl2", "3:06"),
    ("到这里，第一周的课就讲完了", "dl2", "3:29"),
]


def link(key, t):
    path, label = V[key]
    return (f'<a class="src" href="{BASE}{path}" target="_blank" rel="noopener" '
            f'data-label="{label}" data-t="{t}">视频 · {label}</a>')


def main():
    body = open("body.html", encoding="utf-8").read()
    added = updated = 0
    for prefix, key, t in MAP:
        # 找到以这段文字开头的 <p> 或 <li>（中间允许有内联标签）
        hits = [m for m in re.finditer(r"<(p|li)>([\s\S]*?)</\1>", body)
                if re.sub(r"<[^>]+>", "", m.group(2)).startswith(prefix)]
        assert len(hits) == 1, f"{prefix!r} 匹配到 {len(hits)} 处"
        m = hits[0]
        tag, inner = m.group(1), m.group(2)
        if 'class="src"' in inner:
            old = re.search(r'<a class="src"[^>]*>[^<]*</a>', inner).group(0)
            assert f'href="{BASE}{V[key][0]}"' in old, f"{prefix!r} 原出处指向别的视频"
            new_inner = inner.replace(old, link(key, t))
            updated += 1
        else:
            new_inner = inner + link(key, t)
            added += 1
        body = body[:m.start()] + f"<{tag}>{new_inner}</{tag}>" + body[m.end():]
    empty = len(re.findall(r'data-t=""', body))
    assert empty == 0, f"还有 {empty} 个出处没填时间"
    open("body.html", "w", encoding="utf-8").write(body)
    print(f"更新 {updated} 个，新增 {added} 个，共 {body.count('class=\"src\"')} 个出处")


if __name__ == "__main__":
    main()
