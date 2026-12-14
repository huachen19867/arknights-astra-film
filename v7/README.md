# 大地长夜与微光 · v7 全长审片版

[20 秒新旧对照，左 v6 右 v7](review/v6-left_v7-right.mp4) · [国语字幕版](The_Long_Night_1080p.mp4) · [4K 双音轨版](The_Long_Night_4K.mp4) · [独立字幕](master/Mandarin.srt)

全片 120 秒，60 fps，八幕十二人。1080p AVC 版约 110 MB，字幕压入画面。4K HEVC 版约 516 MB，默认国语混音，第二轨是配乐与音效，可关闭中文字幕。第三、六、七幕有短时强光。旧版均保留。

## 分幕回看

[雪灰与残响](render/Act01_Snow_1080p.mp4) · [龙门暴雨](render/Act02_Rain_1080p.mp4) · [未照耀的荣光](render/Act03_Sun_1080p.mp4) · [狼雨与深海](render/Act04_Sea_1080p.mp4) · [弦音与稻浪](render/Act05_Duet_1080p.mp4) · [孤星](render/Act06_Orbit_1080p.mp4) · [慈悲灯塔](render/Act07_Beacon_1080p.mp4) · [破晓](render/Act08_Dawn_1080p.mp4)

分幕视频含国语混音，首尾有短淡入淡出，字幕见全长版。每一幕在 [render](render) 另有 4K 文件。

## 造型、动作与复核

[人物参考板](../refs/operator_ref_board_12.jpg) · [画风参考](../v6/assets/style.png) · [新旧对照抽帧](review/compare.jpg) · [全片总览](review/The_Long_Night_4K_overview.jpg) · [六句字幕](review/subtitles.jpg)

[玛恩纳](courier.py)单独制作头面和衣装，五官由 [features.glsl](features.glsl) 绘制。对比[旧版抬头](review/v6_turn.jpg)与[新版抬头](review/turn_v7.jpg)，观察视线、头和肩膀是否同时起停。前期的 [6.5 秒有声试片](review/rain_dialogue.mp4) 早于手腕调整，最终折报动作以第三幕为准。其他八人的前发和面部轮廓在 [portrait.py](portrait.py) 分开设置。阿米娅、陈、缪尔赛思分别使用独立造型。检查了[运弓连续姿态](review/hands_v7.jpg)。[逻各斯](signal.py)的光迹追踪笔尖过去的空间位置。

[4K 解码数据](review/The_Long_Night_4K_verify.json) · [1080p 解码数据](review/The_Long_Night_1080p_verify.json) · [项目日志](../技术日志.md)

本轮复用既有国语、音乐和音效。人物和近景效果以程序化三维动画为主，多幕沿用绘制的环境底图，雨街使用 1080p 环境缓冲。手指握持、肩肘弯曲和发片边缘仍能看到模型感。口型用声强和手调音节控制。完成全片解码、抽帧和部分镜头连续姿态复核，未全程人工听审或逐帧目视。游戏素材与录音仅在本机使用，公开发布前需核对授权。

## 在项目根目录重建

使用项目的 Python 虚拟环境和 Intel Quick Sync。分幕执行以释放图形资源。可单独重渲染变动的幕，重新合片后再生成对照视频。对照视频依赖 v6 的 1080p 文件。

~~~powershell
$python = '.\.venv\Scripts\python.exe'
foreach ($i in 1..8) {
    & $python -X utf8 -m v7.reels $i
    if ($LASTEXITCODE -ne 0) { throw "第 $i 幕渲染失败" }
}
& $python -X utf8 -m v7.release
if ($LASTEXITCODE -eq 0) { & $python -X utf8 -m v7.compare }
~~~
