# 公开课每日学习版脚本

需要 Python 3.11 或以上版本。脚本只用标准库，输入和输出为 UTF-8。在章节目录运行以下命令，先设置技能路径：

```sh
skill_dir="/实际路径/study-open-courses"
```

退出码 `0` 表示成功，`1` 表示检查发现问题或任务无法完成，`2` 表示命令用法、文件读取或输入格式错误。警告本身不影响退出码。辅助筛查脚本 `check_hedges.py` 始终返回 `0`。

## normalize_transcript.py

将 WebVTT、SRT、B 站 JSON、yt-dlp json3 或带时间的纯文本转为统一格式。每个视频用一个文件，文件名按 `NN_<slug>.txt` 命名。手工导出的字幕用 `--source manual`，自动字幕用 `--source auto`。默认语言为 `en`。Coursera VTT 中仅含 `[BLANK_AUDIO]` 等音频标记的字幕段会被跳过，视频时长仍取末段的结束时间。

```sh
python3 "$skill_dir/scripts/normalize_transcript.py" original.vtt -o transcripts/01_intro.txt \
  --platform youtube --course "示例课程" --video "Introduction" \
  --url "https://example.org/intro" --source auto --language en
```

## build_index.py

按文件名排序读取目录内的统一格式 `.txt` 字幕。从每个视频首条字幕开始，每隔约 30 秒摘录一条，供写作者整理真正的要点。

每个视频标题下显示「时长 m:ss，英文约 N 词」，供拆天时估算。时长取字幕头，满一小时用 `h:mm:ss`。英文词数按全部字幕正文估算，含内部撇号或连字符的英文词算一个，纯数字和中文不计。

```sh
python3 "$skill_dir/scripts/build_index.py" transcripts -o transcripts/INDEX.md
```

## fill_sources.py

段末标记模式。把 `[[03@1:24]]` 直接写在「今天学」或「想深入」（`details.deep`）的段落或列表项文本里。一处可放多条标记。标记编号对应唯一的 `transcripts/03_*.txt`，字幕头提供标题、网址和视频时长。链接使用字幕头的 URL，B 站按平台说明添加秒数并保留分 P 参数。结果写到另一个文件；修订原稿后重复执行即可。

同一段有多处出处时，把标记连写在段末，例如 `[[08@3:51]][[08@5:02]]`。

```sh
python3 "$skill_dir/scripts/fill_sources.py" body.html --markers --transcripts transcripts -o body_sourced.html
```

两种模式都支持 `--dry-run` 检查映射和待补出处，成功时显示「将填 N 处」。实跑成功时显示「已填 N 处出处」。每个标记或匹配成功的映射条目计一处。标记格式错误、视频编号缺失或重复、超出时长，以及把标记写在热身、补充框、小测等其他位置都会报错，保留原稿和上一份生成结果。

旧版前缀模式。按折叠空白后的文字前缀匹配整个 body 里的唯一段落或列表项。匹配时跳过出处文字。多个候选时输出完整文本，可加长前缀消除冲突。已有出处只更新链接属性，成功后写回 `body.html`。

```json
{
  "videos": {
    "01_intro": {"url": "https://example.org/intro", "label": "Introduction"}
  },
  "map": [["第一个段落的开头", "01_intro", "0:44"]]
}
```

```sh
python3 "$skill_dir/scripts/fill_sources.py" body.html --map sources.json --dry-run
python3 "$skill_dir/scripts/fill_sources.py" body.html --map sources.json
```

## assemble.py

套用模板并根据正文的数字天面板生成标签。用 `{{FIG:diagram.svg}}` 引用 SVG，脚本将图片内联到单文件 HTML。`--internal` 接收说明的 HTML 片段。模板含 `{{TITLE}}`、`{{DAY_TABS}}`、`{{BODY}}` 和 `{{INTERNAL}}`。每章使用独立标题，因为浏览器用标题保存进度、答题和笔记。

```sh
python3 "$skill_dir/scripts/assemble.py" --body body_sourced.html --template "$skill_dir/assets/template.html" \
  --title "示例课程 · 第一章" --figs figs --internal internal.html -o page.html
```

兼容面板 `home`、`test` 和 `mist`。使用数字 `data-pane` 标记每日面板。完成按钮用 `class="finish"` 和 `data-day`。小测的 `data-id` 与练习的 `data-note` 在同一章内应各自唯一。各面板和互动组件的完整写法见 `formats/page.md`。`{{FIG:…}}` 只替换成 data URI，要写在 `<img src="…">` 里。

## check_structure.py

检查四步顺序、每日用时、课程段落出处和补充标注。给出 `--transcripts` 后，脚本会验证 `data-v` 指向同名的字幕文件，并检查 `data-t` 未超出视频时长。加 `data-illustrative` 标出使用示例数字的表或图，并在内容或图注里写「示意数据」。写作者和核对者还需检查示例数据是否都已标注。页面没有任何 `img`、`svg`、`picture`、`object`、`canvas`，正文却出现“这幅图”“图里”“上图”这类指图的说法时，报警告 W3。页面正文里残留 `[[03@1:24]]` 这类没转换的出处标记时，报错误 S8。

零错误时打印「通过：0 错误，N 警告」，有警告时仍需逐条查看。加 `--stats` 会在通过摘要前逐天打印总用时和「今天学」汉字数，每天一行。

- `--min` 和 `--max` 控制每日总用时，默认分别为 18 和 20 分钟。
- `--min-chars` 和 `--max-chars` 控制每日「今天学」的汉字数，默认下限为 1200 字，默认上限为 2500 字。两端均计入允许范围。`--max-chars` 可传入不小于 `--min-chars` 的整数替换默认上限。课程段落和列表计入字数，出处、补充框、「想深入」、小标题和回顾等不计。超出范围时按天报 W4，显示实际字数。

```sh
python3 "$skill_dir/scripts/check_structure.py" page.html --transcripts transcripts \
  --min 18 --max 20 --min-chars 1200 --max-chars 2500 --stats
```

## extract_claims.py

按页面顺序输出 Markdown 核对报告骨架（自动创建 `-o` 的上级目录），预填段首、视频和时间，并附「其他发现」。段首取去除出处文字、折叠空白后的前 20 字符。多条出处时，表格预填第一条。旧页面缺少 `data-v` 时，表格预填视频标题，核对者需要填写相应字幕的文件名（不含扩展名）。

`--full` 另外生成 `<报告文件名>-full.md`。按同一行号列出段落和各列表项的全文、全部出处、段内 `data-def`、图片 `alt`、图注和 SVG 文字。支持内联 SVG 和页面嵌入的 SVG 数据。外链图像的视觉内容需查看成品。

「表外内容」按页面面板、学习日和步骤排列。清单包含首页、热身与折叠答案、小节标题、一句话回顾、当日和章末小测的题干、选项、正确答案键和题解、「用到你身上」的说明、练习提示和复制提问、「想深入」的正文、出处与术语、补充框、预告和错题本说明。练习提示读取 `placeholder`，复制提问读取 `data-prompt`。面板、题解和预告的折叠文字也会收录。

```sh
python3 "$skill_dir/scripts/extract_claims.py" page.html -o audit.md --auditor <你的名字> --full
```

## check_hedges.py

按核对报告编号筛查「今天学」的分寸词，另列出有出处的「想深入」段落和列表项。按每条出处的 `data-v` 和 `data-t` 取字幕。从出处前 10 秒起，最多取到出处后 60 秒。同一视频有下一个不同的出处时间时，窗口在该时间之前结束。多个窗口重叠时，同一条字幕只计一次。

中英文词表在脚本顶部的 `ENGLISH_HEDGES` 和 `CHINESE_HEDGES`，可直接增删。英文按词边界、不分大小写，在每行字幕里匹配词和短语。中文匹配正文里的词，不计出处文字。同一单位有英文命中且没有中文命中时标「待查」。有中文命中且英文比中文多至少两次时标「可能缺」。清单保留命中位置、字幕原行及其时间，供核对者判断语义和作用范围。汇总包含「今天学」和「想深入」两节。

```sh
python3 "$skill_dir/scripts/check_hedges.py" page.html --transcripts transcripts -o audit/hedges.md
```

省略 `-o` 时把 Markdown 清单和汇总都打印到终端。指定 `-o` 时写清单文件，在终端保留汇总。无法读取的输入会通过标准错误给出提示。

## check_audit.py

检查段落覆盖、判定、引文及时间。`--page` 要用核对时的页面：写作者修订后段落开头可能变了，阶段 6 用 `audit/page_audited.html`。引文可以跨越连续字幕行。匹配忽略标点、空白、大小写和全半角差异。时间按引文首次出现字的位置计算，重复引文以离报告所填时间最近的一次为准。核对者仍需逐段判断课程表述是否准确。

「其他发现」缺失、为空或只有模板注释时，提示 A6 警告。查完没有发现时，填写「未发现问题（已扫：……）」。零错误时打印「通过：0 错误，N 警告」。

```sh
python3 "$skill_dir/scripts/check_audit.py" audit.md --page page.html --transcripts transcripts --tolerance 15
```

## score_seeded.py

按答案表输出 JSON 得分与明细。答案格式为 `[{"start": "段落开头", "type": "例子错位"}]`。每条答案最多命中一次。无有效分母的比例输出 `0.0`。

```sh
python3 "$skill_dir/scripts/score_seeded.py" audit.md --answers answers.json
```

## 回归测试

维护者在技能目录运行：

```sh
python3 -m unittest discover -s scripts/tests -v
python3 scripts/check_structure.py scripts/tests/fixtures/page_v05.html
```

`scripts/tests/fixtures/` 内的样章和字幕均为自编的纸样档案室测试素材。视频和链接是虚构占位。
