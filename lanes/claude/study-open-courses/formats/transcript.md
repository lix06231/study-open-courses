# 统一字幕格式

每段视频一个文件 `transcripts/NN_<slug>.txt`，NN 是课程里的顺序号，slug 用小写英文和连字符。

```
---
platform: youtube
course: <课程名>
video: <视频名>
url: <视频页 URL>
duration: 8:30
language: en
source: manual
fetched: 2026-11-25
---
[0:03] Welcome to AI for everyone.
[0:05] AI is changing the way we work and live.
```

| 字段 | 说明 |
| --- | --- |
| platform | `deeplearning-ai`、`coursera`、`youtube`、`bilibili` |
| duration | 视频时长，`m:ss` 或 `h:mm:ss` |
| language | 字幕语言，如 `en`、`zh` |
| source | `manual`（人工字幕或平台讲稿）或 `auto`（自动生成） |
| fetched | 抓取日期 |

- 正文每行一个字幕片段：`[时间] 文本`。不到 1 小时写 `m:ss`，1 小时以上写 `h:mm:ss`。
- 不要手改正文；有问题就修转换脚本或重新抓取。
- `transcripts/INDEX.md` 是写作者整理的要点索引，不是字幕本身，核对时以 `.txt` 为准。

转换：`python3 scripts/normalize_transcript.py <原始字幕> -o transcripts/NN_<slug>.txt --platform … --course … --video … --url … [--source auto]`
