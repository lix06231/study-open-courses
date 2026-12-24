# 页面结构约定

`check_structure.py`、`extract_claims.py`、`fill_sources.py`、`assemble.py` 都按这份约定解析页面，`assets/template.html` 里的脚本也按它绑定互动。写作时必须遵守。下面的写法照抄即可，不用去读模板的 JavaScript。

## 面板一览

`body.html` 从上到下依次放这些面板：

| 面板 | `data-pane` | 必需 | 说明 |
| --- | --- | --- | --- |
| 首页 | `home` | 是 | 封面和“每天这样学”，带 `#go-today` 按钮 |
| 每天 | `1`、`2`…… | 是 | 从 1 开始连续编号 |
| 章末小测 | `test` | 建议有 | 混合各天内容，5–8 题 |
| 错题本 | `mist` | 是 | 内容由脚本生成，只写外壳 |

## 首页

```html
<section class="pane" data-pane="home">
  <div class="cover">
    <p class="eyebrow">课程名 · 中文学习版</p>
    <h1>本章一句话标题</h1>
    <p class="sub">N 天学完，每天 20 分钟左右。对应原课……</p>
    <div class="how"><b>每天这样学</b><ol><li>…</li></ol></div>
    <button class="today" id="go-today">开始今天的学习</button>
  </div>
</section>
```

## 天

```html
<section class="pane day" data-pane="1" hidden>
  <p class="kicker">第 1 天 · 约 20 分钟</p>
  <h2>…</h2>
  <ul class="goals"><li>…</li></ul>  <!-- 可选：学完你能…… -->
  <div class="step">       <!-- 1 热身 -->
  <div class="step lesson"><!-- 2 今天学 -->
  <div class="step">       <!-- 3 马上试 -->
  <div class="step">       <!-- 4 用到你身上 -->
  <button class="finish" data-day="1">完成第 1 天</button>
  <p class="next-note" data-next="1" hidden>明天学：……</p>
</section>
```

- 每个 step 的标题写成 `<div class="step-h"><span class="n">2</span>今天学<span class="t">9 分钟</span></div>`。步骤名以固定名称开头即可（如“热身：先猜一猜”）；`span.t` 写 `N 分钟`。
- 最后一天的 `next-note` 写“接下来做章末小测”。

## 热身

第 1 天写先猜再学的问题；第 2 天起回忆前一天，答案下面放“记得 / 没记住”，再放一个复习位（错题本里的题会自动出现在这里）。

```html
<!-- 第 1 天 -->
<div class="recall" data-id="d1w1" data-day="1">
  <p class="q">问题</p>
  <button class="reveal">想好了，看答案</button>
  <div class="a" hidden>答案</div>
</div>

<!-- 第 2 天起 -->
<div class="review-slot" data-day="2"></div>
<div class="recall" data-id="d2w1" data-day="2">
  <p class="q">问题</p>
  <button class="reveal">想好了，看答案</button>
  <div class="a" hidden>答案<div class="rate"><button data-r="ok">记得</button><button data-r="no">没记住</button></div></div>
</div>
```

## 马上试和章末小测

```html
<div class="quiz" data-id="d1q1" data-day="1" data-answer="c">
  <p class="q">题干</p>
  <button class="opt" data-k="a">选项</button>
  <button class="opt" data-k="b">选项</button>
  <button class="opt" data-k="c">选项</button>
  <div class="explain" hidden><b>答案：……</b>解释，依据讲稿。</div>
</div>
```

- 章末小测的题写 `data-day="test"`，`data-id` 用 `t1`、`t2`……。面板末尾放 `<div class="score" id="score" hidden></div>`。
- `data-id` 在同一章内唯一（热身、小测共用一个命名空间）。

## 用到你身上

```html
<textarea data-note="d1" placeholder="举一个填写示例"></textarea>
<div class="saved" data-saved="d1"></div>
<div class="stuck"><span>卡住了？把这段提问复制给任意一个 AI。</span>
  <button class="copy" data-prompt="完整的提问，含今天学了什么和“我的背景是：____”">复制提问</button></div>
```

## 错题本

```html
<section class="pane day" data-pane="mist" hidden>
  <p class="kicker">错题本</p>
  <h2>需要再看一眼的题</h2>
  <div id="mist-list"></div>
</section>
```

## 今天学

- 用 `h3` 分小节，结尾 `<div class="recap"><b>一句话记住</b>…</div>`。
- **出处单位**：每个 `<p>` 是一个单位；每个 `<ol>`/`<ul>` 整体是一个单位。`<p>` 必须自带出处；列表内含出处，或者紧挨着的前一个单位是带出处的 `<p>`，也算有出处。
- 列表要继承上一段的出处时，中间不要插 `<figure>`、`div.extra` 等容器，否则 `check_structure.py` 报缺少出处。要插图就把图放在列表后面，或者给列表第一项单独配出处。
- 不需要出处的容器：`div.extra`、`details.deep`、`div.recap`、`figure`、`table`。`details.deep` 里写的是课程原话时，可以在段末写出处标记，会转成链接，核对者在全文清单里能看到。

## 出处

```html
<a class="src" href="<视频页 URL>" target="_blank" rel="noopener"
   data-label="<视频名>" data-t="2:31" data-v="03_what-is-data">出处</a>
```

- 放在段落末尾。`data-v` 是字幕文件名（不含 `.txt`），`data-t` 是讲稿里对应位置的时间。
- 一段内容横跨好几处字幕时，`data-t` 写这段主要论点开始的时间。
- 平台支持时间跳转时，`href` 带时间参数（见各平台说明）。
- 段落或列表项结尾写 `[[03@1:24]]`，`03` 对应 `transcripts/03_*.txt` 的唯一文件。标记直接写在「今天学」的 `p` 或 `li` 文本中，一处可连续放多个标记。写在「今天学」以外的地方（热身、补充框、小测）会报错，那些地方要提视频时间就直接写文字。`fill_sources.py --markers` 根据字幕头部填链接并另存正文，原稿保留标记。组装时传生成的正文。
- 旧案例可继续用 `sources.json`。前缀匹配范围是整个 body，含热身和小测。匹配到多处时把前缀写长一点。

## 补充理解

```html
<div class="extra"><span class="lab">补充理解 · 不是课程原话</span>…</div>
```

## 图

```html
<figure>
  <img src="{{FIG:d2-sigmoid.svg}}" alt="写清图里画了什么">
  <figcaption>图注</figcaption>
</figure>
```

- `{{FIG:文件名.svg}}` 只会被替换成 data URI，所以**必须写在 `img` 的 `src` 里**。直接写在正文里，页面上会出现一长串 base64 文字。
- SVG 放在 `figs/`，`assemble.py --figs figs` 会内联。图里的文字在 375px 宽的手机上要看得清；长说明放进 `figcaption`，不要塞进图里。
- 按讲者幻灯片重画的示意图，图注写「依据视频 X 的 m:ss 重画」；看不到画面、只按讲述画的，写「依据视频 X m:ss–m:ss 的讲述绘制」。图里新增课程未给出的数值时注明「示意数据」。
- 课程视频里的照片、截图等不能自己画的画面，不放图，用文字描述。这一段末尾已经有出处，正文里不必再写一遍时间。

## 其他

- 术语：`<button class="term" data-def="解释">术语</button>`
- 想深入：`<details class="deep"><summary>想深入<span class="skip">可跳过 · 约 3 分钟</span></summary><div class="in">…</div></details>`
- 示意数据：表或图加 `data-illustrative`，并在内容或图注里写“示意数据”。
