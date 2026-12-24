# yt-auto

- 来源：YouTube 页面的讲稿面板（Show transcript），2026-11-25 经云电脑 Chrome 抓取；旧格式（`# 标题 · 时长`、`# URL`、`m:ss 文本`）。
- 本机和服务器 IP 会触发 YouTube 人机校验，yt-dlp 拿不到；云电脑浏览器可以。直接请求字幕 baseUrl 返回空（需要 PoToken），所以走页面讲稿面板。
- 版权：仅供本项目内部测试，不得外传。
- 课程：Codebasics · Deep Learning Tutorials 第 1、2、3、4、6 集（Mubj_fqiAv8、yfsTZbwgMSE、VhRtaziEWd4、ER2It2mIagI、z-ZR_8BZ1wQ），只有自动字幕（asr），约 39 分钟。第 5 集是安装教程，不选。
- 注意：Corey Schafer 的 OOP 系列其实有人工英文字幕，不符合 yt-auto 条件，已替换。
