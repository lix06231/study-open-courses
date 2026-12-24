# 页面结构约定

`check_structure.py`、`extract_claims.py`、`fill_sources.py`、`assemble.py` 都按这份约定解析页面，写作时必须遵守。

## 天

```html
<section class="pane day" data-pane="1" hidden>
  <p class="kicker">第 1 天 · 约 20 分钟</p>
  <h2>…</h2>
  <div class="step">       <!-- 1 热身 -->
  <div class="step lesson"><!-- 2 今天学 -->
  <div class="step">       <!-- 3 马上试 -->
  <div class="step">       <!-- 4 用到你身上 -->
</section>
```

- `data-pane` 是数字，从 1 开始连续编号。章末小测用 `data-pane="test"`，错题本用 `data-pane="mist"`，不算天。
- 每个 step 的标题：`<div class="step-h"><span class="n">2</span>今天学<span class="t">9 分钟</span></div>`。步骤名以固定名称开头即可（如“热身：先猜一猜”）；`span.t` 写 `N 分钟`。

## 今天学

- 用 `h3` 分小节，结尾 `<div class="recap"><b>一句话记住</b>…</div>`。
- **出处单位**：每个 `<p>` 是一个单位；每个 `<ol>`/`<ul>` 整体是一个单位。`<p>` 必须自带出处；列表内含出处，或者紧挨着的前一个单位是带出处的 `<p>`，也算有出处。
- 不需要出处的容器：`div.extra`、`details.deep`、`div.recap`、`figure`、`table`。

## 出处

```html
<a class="src" href="<视频页 URL>" target="_blank" rel="noopener"
   data-label="<视频名>" data-t="2:31" data-v="03_what-is-data">出处</a>
```

- 放在段落末尾。`data-v` 是字幕文件名（不含 `.txt`），`data-t` 是讲稿里对应位置的时间。
- 平台支持时间跳转时，`href` 带时间参数（见各平台说明）。

## 补充理解

```html
<div class="extra"><span class="lab">补充理解 · 不是课程原话</span>…</div>
```

## 其他

- 术语：`<button class="term" data-def="解释">术语</button>`
- 想深入：`<details class="deep"><summary>想深入<span class="skip">可跳过 · 约 3 分钟</span></summary><div class="in">…</div></details>`
- 图：在 body 里写 `{{FIG:文件名.svg}}`，`assemble.py` 会内联成 data URI。
