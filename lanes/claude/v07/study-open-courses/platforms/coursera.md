# Coursera

状态：2026-11-25 在 Learning How to Learn 第 1 模块实测（已登录，未注册课程，第 1 模块为预览）。

## 拿字幕

字幕不用从页面上复制，走 Coursera 自己的接口最稳。下面的请求都要在**已登录的浏览器页面里**发（同源、带 cookies），比如用开发者工具的控制台，或者通过云电脑 Chrome 的调试端口执行。

1. 查课程结构，拿到课程 ID 和每个视频的 item ID：

   ```
   /api/onDemandCourseMaterials.v2/?q=slug&slug=<课程 slug>&includes=modules,lessons,items
     &fields=moduleIds,onDemandCourseMaterialModules.v1(name,slug,lessonIds),
             onDemandCourseMaterialLessons.v1(name,itemIds),
             onDemandCourseMaterialItems.v2(name,slug,timeCommitment,contentSummary,isLocked)
   ```

   `contentSummary.typeName == "lecture"` 的是视频；`timeCommitment` 是毫秒。
2. 查每个视频的字幕地址：

   ```
   /api/onDemandLectureVideos.v1/<课程ID>~<itemID>?includes=video
     &fields=onDemandVideos.v1(sources,subtitles,subtitlesVtt,subtitlesTxt)
   ```

   `linked["onDemandVideos.v1"][0].subtitlesVtt.en` 是英文 VTT 的相对地址（`/api/subtitleAssetProxy.v1/...?expiry=...&hmac=...`）。常见课程有 28–46 种语言。
3. 这个地址**带签名**，有效期内不登录也能下载（实测本机 curl 可以直接下）。拿到地址后可以在任何机器上下载，再交给 `normalize_transcript.py`（VTT 格式）。

注意：
- `subtitlesTxt` 是不带时间的纯文本，不能当依据。
- VTT 末尾可能有 `[BLANK_AUDIO]` 这类标记，转换时去掉。
- 平台字幕是人工字幕，`source: manual`。
- 不要索要或保存用户的密码、cookies。签名地址也有时效，不要写进交付物。

## 出处链接

- 视频页 URL：`https://www.coursera.org/learn/<课程 slug>/lecture/<itemID>/<视频 slug>`。
- **没注册的账号打开视频页会被跳回课程首页**。学习者要先注册（旁听即可），出处链接才能打开。
- 带时间跳转：未能验证（需要注册后的账号）。验证前按“不支持”处理：只显示时间。
- 2026-11-25 实测：点 “Enroll now” 会要求绑定银行卡（走付费试用），旁听入口不一定露出。不要替用户绑卡；没注册也能按上面的接口拿到预览模块的字幕。

## 注意

- 课程内容版权属于课程方，产物仅供内部使用。
