# 大地长夜与微光 · GPT-6.3-Astra 纯代码动画能力边界实测归档

> **项目定位**：围绕《明日方舟》主题，对标 [noroi-iwai](https://github.com/ChetasLua/noroi-iwai)，系统性压测本机 **GPT-6.3-Astra** 在不借助外部 AI 视频生成模型时，仅靠纯代码（Python + ModernGL + GLSL + pycairo + numba + Node.js 音频合成）制作二次元动画的真实能力边界。  
> **仓库说明**：本仓库收录全部纯代码工程（`eng/`、`shots/`、`cut/`、`feature/`、`plates/`、`audio/`、`v7/`、`v9/`、`v12/`）、编导与音乐文档（`docs/`）、各阶段提示词（`prompts/`）、完整技术日志（[技术日志.md](技术日志.md)）及关键抽帧审片图；大体积 `.mp4/.wav/.npy` 与第三方游戏提取资源已通过 `.gitignore` 排除。

## 一眼看穿能力边界：四组实测对照

1. **无人物的纯代码 3D 场景、水波与巨舰（极强，接近电影预告质感）**  
   `v9/Act08_Dawn` 仅靠程序化几何、水面折射、尘埃与体积光就能做出很稳的罗德岛破晓空镜：  
   ![v9 破晓巨舰纯代码空镜](v9/review/Act08_Dawn.jpg)

2. **纯代码 3D 人物建模 + 动捕 + NiloToon（`v7`，撞上“塑料娃”骨相硬墙）**  
   工程上能跑通 4K 60fps、CMU 动捕与音画零偏移，但靠代码数学放样捏二次元人头与肩肘，画面不可避免出现模型畸变：  
   ![v7 纯代码 3D 人物审片](v7/review/Act03_Sun.jpg)

3. **纯代码复用 `noroi-iwai` 骨架投射 2D 赛璐璐（`v12`，真动态但自带“抽象独立矢量风”）**  
   直接复用 `noroi-iwai` 的 `jj/` 骨架 + `pycairo`/`numba` 24fps 真关节运动，彻底摆脱了 PPT 与 3D 塑料娃，12 位干员均可多角度转头、迈步与挥剑，但精细作画张力与官方商业番剧仍有本质代差：  
   ![v12 十二干员纯代码定妆](v12/review/v12_cast_12_sheet.jpg)  
   ![v12 前四幕纯代码抽帧总览](v12/review/v12_acts1_4_overview.jpg)

4. **从游戏包解包立绘贴片（`v9`，脸救回来了，动作锁死成纸片人）**  
   脸部像素与官方精一原画对齐，但受限于单视角站桩立绘，挥剑、收报、降落全部变成硬贴在 3D 街道上的静态立牌：  
   ![v9 立绘贴片与原画对照](v9/review/sun_pair.jpg)

## 核心能力边界定论

- **强项（已跨过工程实用门槛）**：多模块渲染管线架构、ModernGL/GLSL 体积光与水面/碎裂特效、无人物纯场景与机械建模、48 kHz 多轨配乐/音效/对白零采样偏移总装，以及**看审片图自主定位穿帮并多轮返工**的闭环工程力。
- **硬上限（纯代码当前无法突破）**：脱离外部视频生成模型或专业现成骨骼/原画资产时，纯代码在“高精度二次元人体造型”与“流畅连续商业级作画”之间存在不可调和的剪刀差——手捏 3D 模型必现畸变，静态贴图必成纸片人/PPT，纯 2D 矢量骨架虽能真实运动但视觉精度止步于抽象独立动画区间。

---

## 目录速览（保留版本）

- **Phase 1 原始纯 2D 程序化基线**：[film.py](film.py)、`eng/`、`shots/`、[六镜定调图](out/lookdev/lookdev_6_sheet.jpg)
- **`v7` 纯代码 3D 人物与全长管线**：[v7/README.md](v7/README.md) · [总览图](v7/review/Act03_Sun.jpg)
- **`v9` 纯代码空镜 + 立绘对齐审片**：[v9/README.md](v9/README.md) · [原画对照](v9/review/source_vs_film.jpg) · [玛恩纳与临光](v9/review/sun_pair.jpg)
- **`v12` 纯代码 `noroi-iwai` 骨架全员扩展（止步于 Sprint 2）**：[v12/README.md](v12/README.md) · [12 人定妆](v12/review/v12_cast_12_sheet.jpg) · [转头验证](v12/review/v12_head_turns.jpg)
- **编导、配乐指导与完整过程日志**：[编导方案](docs/director-bible.md) · [音乐音效指导](docs/music-and-sound-guide.md) · [完整技术日志](技术日志.md)

---

## 历史版本详细记录

### v9 人物审片

[原画和视频对照](v9/review/source_vs_film.jpg) · [玛恩纳与临光](v9/render/Act03_Sun_1080p.mp4) · [十二人快切](v9/render/Ensemble_1080p.mp4) · [第六幕](v9/render/Act06_Orbit_1080p.mp4) · [4K 与重建记录](v9/README.md)

## v8 两分钟全长审片版

[24 秒左右对照，左 v7 右 v8](v8/review/v7-left_v8-right.mp4) · [1080p 国语字幕，110 MB](v8/The_Long_Night_1080p.mp4) · [4K 双音轨，510 MB](v8/The_Long_Night_4K.mp4)

[分幕回看、抽帧与重建](v8/README.md) · [技术日志](技术日志.md)。旧版保留。第三、六、七幕含短时强光。

## v7 两分钟全长审片版

[20 秒对照，左旧右新](v7/review/v6-left_v7-right.mp4) · [1080p 国语字幕版，110 MB](v7/The_Long_Night_1080p.mp4) · [4K 双音轨版，516 MB](v7/The_Long_Night_4K.mp4)

八幕均已重渲染，第三、六、七幕含短时强光。旧版保留，画面仍有模型感。

[重制记录](v7/README.md) · [技术日志](技术日志.md)

## v6 对照版（未通过画面验收）

[播放 1080p 国语字幕版](v6/The_Long_Night_1080p.mp4) · [播放 4K 双音轨版](v6/The_Long_Night_4K.mp4) · [画面总览](v6/review/The_Long_Night_4K_overview.jpg) · [八幕分段视频与重建说明](v6/README.md)

以[缪尔赛思截图](v6/assets/style.png)统一人物画风。两版均为 60 fps，使用原有国语对白、配乐和音效。第三幕和第六幕有短暂强光。参见[技术日志](技术日志.md)。

## 旧版存档 · 两分钟国语版 v5

[播放 1080p 字幕版](v5/The_Long_Night_1080p.mp4) · [4K 主片](v5/The_Long_Night_4K.mp4) · [动作抽帧](v5/review/sequence.jpg) · [全片总览](v5/review/The_Long_Night_4K_overview.jpg) · [字幕文件](v5/master/Mandarin.srt)

120 秒，60 fps。4K HEVC 主片约 506 MB，默认国语，另含配乐和音效轨、可关闭的中文字幕。1080p H.264 预览约 110 MB，字幕压入画面。片中有短时强光。除保留第三幕读报和飞报外，本次补绘了阿米娅抬头和陈起跑的动作，增加了雨巷、运弓特写与结尾的晶片群像。人物采用有限动画，多处合成使用 1080p 底层，原画尺寸各异。游戏原声和角色用于本机同人制作，公开发布前需核对授权。

[4K 回读记录](v5/review/The_Long_Night_4K_verify.json) · [预览回读记录](v5/review/The_Long_Night_1080p_verify.json) · [技术日志](技术日志.md)

保留已有 v3 分幕与混音、v4 第三、六、八幕和国语素材，从项目根运行以下命令可重建 v5。需要原有 Python 环境、ModernGL 和 Intel Quick Sync。重建会替换 v5 同名输出。

~~~powershell
$python = '.\.venv\Scripts\python.exe'
& $python -X utf8 -m v5.reel render 1 2 4 5 7
& $python -X utf8 -m v5.reel mux preview check small
& $python -X utf8 -m v5.contact
~~~

## 上一版 · 两分钟国语版 v4

[4K 主片](v4/The_Long_Night_4K.mp4) · [1080p 预览](v4/The_Long_Night_1080p.mp4) · [00:44 成片帧](v4/review/The_Long_Night_4K_2640.jpg) · [画面总览](v4/review/The_Long_Night_4K_overview.jpg) · [中文字幕](v4/master/Mandarin.srt) · [技术日志](技术日志.md)

全片 120 秒，八幕，12 位干员，60 fps。主片为 HEVC，约 506 MB，默认国语，可切换到只有器乐与音效的第二轨，可关闭字幕。预览为 H.264，约 110 MB，字幕已压入画面。片中有短时强光。读报、飞报和街道动作在 4K 下渲染，其余多幕复用 1080p 绘画合成层并在 4K 下添加光效和粒子。人物为有限动画。游戏原声仅用于本机同人制作，公开传播前需核对素材授权。

[4K 回读记录](v4/review/The_Long_Night_4K_verify.json) · [预览回读记录](v4/review/The_Long_Night_1080p_verify.json) · [对白剪点](v4/master/dialogue.json) · [72 小节时轴](v3/master/timing.json) · [上一版 1080p 无对白成片](v3/The_Long_Night_120s.mp4)

现有环境可用下列命令重建。v3.voices 依赖本机离线游戏的中文音频包，v4.finish 依赖 Intel Quick Sync 和 ModernGL。渲染器会替换同名输出。

~~~powershell
$python = '.\.venv\Scripts\python.exe'
& $python -X utf8 -m v3.score
& $python -X utf8 -m v3.cut 1 2 4 5 6 7 8
& $python -X utf8 -m v3.voices
& $python -X utf8 -m v4.dialogue
& $python -X utf8 -m v4.finish 1 2 3 4 5 6 7 8
& $python -X utf8 -m v4.deliver mux preview check small
~~~

## 历史样片 · 雨中飞报

[播放 10 秒有声修订版](v3/out/Paper_Flight_v3_1.mp4) · [校验记录](v3/out/check.json) · [技术日志](技术日志.md) · [调整视线前的版本](v3/out/Paper_Flight.mp4)

玛恩纳循声抬头、合报。风卷走其中一页，镜头随它穿过三座高架，雨夜亮起金光。第 6.67 秒有一次短促的亮光。样片采用 1080p60，头部八张原画分姿势切换，手臂按关节运动，纸和街道用三维渲染。四分钟工作版保留原样，尚未换入这个段落。

在项目根使用现有 Python 环境，先运行 `.\.venv\Scripts\python.exe -X utf8 -m v3.audio`，再运行 `.\.venv\Scripts\python.exe -X utf8 -m v3.render`。依赖 OpenGL 3.3、ModernGL、v3/assets、v2/film/mix.wav、v2/frames/inserts.png 与 refs/vsco。音频复用主时间轴第 1600 帧起的 24 拍。

## 历史首版

[观看四分钟成片 MP4](out/The_Long_Night.mp4) · [无损音轨 MOV](out/The_Long_Night.mov) · [28 镜总览](out/feature/overview.jpg) · [十二人蒙太奇](out/feature/montage.jpg)

八幕、28 镜、12 位干员。1920×1080，24 fps，共 5,760 帧。两版都有章节和六句可关闭的中文字幕，声音为器乐、合成吟唱与音效，无对白配音。画面有短暂强闪光和黑白反转。

## 成片工程

本片采用二维程序绘制与分层合成，角色参考来自用户上传的十二人拼图。角色由代码逐帧绘制。原 Astra 工程提供基础工具与部分人物绘制，接续工程完成新场景、角色表演、编排、音效、合成及校验。评测单次 Astra 产出时请单独看 [原始六张定帧](out/lookdev/lookdev_6_sheet.jpg)。

在项目根目录执行以下命令即可从已有环境镜头及总混重建成片。需要单独重绘某镜时，可以给 feature.render 追加镜号，例如 8 10 26。

```powershell
$python = '.\.venv\Scripts\python.exe'
& $python -X utf8 -m feature.render
& $python -X utf8 -m feature.assemble
& $python -X utf8 -m feature.verify
```

[分幕动作抽帧](out/feature/strips.jpg) · [冲击帧与片尾](out/feature/cues.jpg) · [检查记录](out/feature/verification.json) · [对白字幕](out/feature/dialogue.srt)

## 环境与音频工程

[无损音轨环境版 MOV](out/The_Long_Night_environment.mov) · [四分钟环境剪辑](out/The_Long_Night_environment.mp4) · [28 镜总览](out/cut/overview.jpg) · [节拍抽帧](out/cut/cues.jpg) · [配乐与音效试听](out/audio/The_Long_Night.mp3)

[Astra 原始定帧](out/lookdev/lookdev_6_sheet.jpg) 由 film.py 与 tools/still.py 管理。独立环境层使用 cut/ 和 plates/，保留 28 个原始区间。音频由 audio/compose.mjs、audio/sound.mjs 与工作区 ../.references/noroi-iwai/audio 的合成模块生成。导出目录 out/audio 中的 music.wav 和 effects.wav 是混音前分轨，master.wav 包含总线动态、两帧静音和片尾淡出。

在项目根目录运行以下 PowerShell 命令可重新渲染。S19 已改用 plates/regrowth.py 的 [复苏转场](out/cut/regrowth.jpg)，旧版 S19_wind.mp4 只保留作过程对照。S22 复用 out/plates/S22_orbit.mp4，源文件为 plates/orbit.py。重建 S22 前需先保留原输出，该脚本禁止覆盖。

```powershell
$python = '.\.venv\Scripts\python.exe'
& $python scripts/export_timing.py
node audio/compose.mjs
& $python -m cut.render (1..28)
& $python -m cut.assemble
& $python -m cut.check_sync
& $python -m cut.archive
```

[编导稿](docs/director-bible.md) · [声音指导](docs/music-and-sound-guide.md) · [日志](技术日志.md)

## 2026-12-12 · 画质优先重制

[《孤星》26.67 秒](v2/Lone_Trail.mp4) · [全片重配乐工作版](v2/Music_Review.mp4) · [四分钟纯音乐](v2/music.wav) · [缪尔赛思定稿参考](v2/mumu.png) · [本机十二人纹理索引](refs/local/index.json)

画面仅替换 S21、S22。其余章节沿用首版。角色以新绘静态关键帧叙事，水珠分层运动，破穹为三维碎片投影。重建时从项目根目录用 .venv 的 Python 以 -X utf8 依次运行 v2/score.py、v2/light.py 和 v2/review.py。已保留采样及绘制素材。参考素材提取和音乐采样的来源见技术日志。

## 12 月 12 日重制进度

[先看 22 秒《长夜临光》视频](v2/preview/Nearl_22s.mp4) · [四分钟重制工作版](v2/The_Long_Night_v2.mp4) · [总览](v2/film/overview.jpg) · [新配乐](v2/film/music.wav) · [技术记录](技术日志.md)

样片先加入收报姿势，工作版待回填。含短暂黑白反闪。项目根目录执行以下命令可从现有画稿、深度和采样重建。Python 环境还使用 soundfile 和 onnxruntime，已有深度文件可直接复用。

~~~powershell
$python = '.\.venv\Scripts\python.exe'
g++.exe -O3 -std=c++17 -static -shared v2/project.cpp -o v2/project.dll
& $python -X utf8 -m v2.depth
& $python -X utf8 -m v2.orchestra
& $python -X utf8 -m v2.render (1..28)
& $python -X utf8 -m v2.finish
& $python -X utf8 -m v2.verify
& $python -X utf8 -m v2.preview
~~~




