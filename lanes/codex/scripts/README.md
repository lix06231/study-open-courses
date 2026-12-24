# 公开课每日学习版脚本

需要 Python 3.11 或以上版本。脚本只用标准库，输入和输出为 UTF-8。以下命令从包含 `scripts/` 和 `assets/` 的目录运行。

退出码 `0` 表示成功，`1` 表示检查发现问题或任务无法完成，`2` 表示命令用法、文件读取或输入格式错误。警告本身不影响退出码。

## normalize_transcript.py

将 WebVTT、SRT、B 站 JSON、yt-dlp json3 或带时间的纯文本转为统一格式。每个视频用一个文件，文件名按 `NN_<slug>.txt` 命名。手工导出的字幕用 `--source manual`，自动字幕用 `--source auto`。默认语言为 `en`。Coursera VTT 中仅含 `[BLANK_AUDIO]` 等音频标记的字幕段会被跳过，视频时长仍取末段的结束时间。

```sh
python3 scripts/normalize_transcript.py original.vtt -o transcripts/01_intro.txt \
  --platform youtube --course "示例课程" --video "Introduction" \
  --url "https://example.org/intro" --source auto --language en
```

## build_index.py

按文件名排序读取目录内的统一格式 `.txt` 字幕。从每个视频首条字幕开始，每隔约 30 秒摘录一条，供写作者整理真正的要点。

```sh
python3 scripts/build_index.py transcripts -o transcripts/INDEX.md
```

## fill_sources.py

按折叠空白后的文字前缀匹配唯一的段落或列表项。匹配时跳过出处文字。新链接会带上课程页地址、视频名、时间和字幕文件名。原有链接仅更新出处字段。`--dry-run` 检查匹配并报告待补出处。映射失败时保留原文件。

```json
{
  "videos": {
    "01_intro": {"url": "https://example.org/intro", "label": "Introduction"}
  },
  "map": [["第一个段落的开头", "01_intro", "0:44"]]
}
```

```sh
python3 scripts/fill_sources.py body.html --map sources.json --dry-run
python3 scripts/fill_sources.py body.html --map sources.json
```

## assemble.py

套用模板并根据正文的数字天面板生成标签。用 `{{FIG:diagram.svg}}` 引用 SVG，脚本将图片内联到单文件 HTML。`--internal` 接收说明的 HTML 片段。模板含 `{{TITLE}}`、`{{DAY_TABS}}`、`{{BODY}}` 和 `{{INTERNAL}}`。每章使用独立标题，因为浏览器用标题保存进度、答题和笔记。

```sh
python3 scripts/assemble.py --body body.html --template assets/template.html \
  --title "示例课程 · 第一章" --figs figs --internal internal.html -o page.html
```

兼容面板 `home`、`test` 和 `mist`。使用数字 `data-pane` 标记每日面板。完成按钮用 `class="finish"` 和 `data-day`。小测的 `data-id` 与练习的 `data-note` 在同一章内应各自唯一。

## check_structure.py

检查四步顺序、每日用时、课程段落出处和补充标注。给出 `--transcripts` 后，脚本会验证 `data-v` 指向同名的字幕文件，并检查 `data-t` 未超出视频时长。加 `data-illustrative` 标出使用示例数字的表或图，并在内容或图注里写「示意数据」。写作者和核对者还需检查示例数据是否都已标注。

```sh
python3 scripts/check_structure.py page.html --transcripts transcripts --min 18 --max 20
```

## extract_claims.py

按页面顺序输出 Markdown 核对清单，预填段首、视频和时间。段首取去除出处文字、折叠空白后的前 20 字符。若一个单位有多条出处，只预填第一条。旧页面缺少 `data-v` 时，清单预填视频标题，核对者需要填写对应字幕的文件名（不含扩展名）。

```sh
python3 scripts/extract_claims.py page.html -o audit.md --auditor reviewer
```

## check_audit.py

检查段落覆盖、判定、引文及时间。引文可以跨越连续字幕行。匹配忽略标点、空白、大小写和全半角差异。时间按引文首次出现字的位置计算，重复引文以离报告所填时间最近的一次为准。核对者仍需逐段判断课程表述是否准确。

```sh
python3 scripts/check_audit.py audit.md --page page.html --transcripts transcripts --tolerance 15
```

## score_seeded.py

按答案表输出 JSON 得分与明细。答案格式为 `[{"start": "段落开头", "type": "例子错位"}]`。每条答案最多命中一次。无有效分母的比例输出 `0.0`。

```sh
python3 scripts/score_seeded.py audit.md --answers answers.json
```

## 回归测试

```sh
python3 -m unittest discover -s scripts/tests -v
python3 scripts/check_structure.py scripts/tests/fixtures/page_v05.html
```

`scripts/tests/fixtures/` 内的样章和字幕依据第三方课程，供内部测试使用。
