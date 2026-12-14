# 大地长夜与微光 · v9 人物审片

[原画与成片对照 · 十二人](review/source_vs_film.jpg) · [玛恩纳](review/mlynar_vs_film.png)。每组左边是本机精一原画，右边是视频解码帧，按相近视野裁切。十二人取群像镜头各自第 13 帧，玛恩纳单人取第三幕 4K 第 536 帧（从零计数）。

[完整第三幕 1080p 国语字幕](render/Act03_Sun_1080p.mp4) · [4K 可关字幕](render/Act03_Sun_4K.mp4) · [玛恩纳与耀骑士临光动作抽帧](review/sun_pair.jpg)

[玛恩纳雨街 1080p 国语字幕](render/Mlynar_1080p.mp4) · [4K 可关字幕](render/Mlynar_4K.mp4) · [转头与离手](review/mlynar_action.jpg) · [第 536 帧](review/Mlynar_1080p_536.jpg)

[十二人快切 1080p](render/Ensemble_1080p.mp4) · [4K](render/Ensemble_4K.mp4) · [逐人抽帧](review/twelve.jpg) · [各镜头首尾动作](review/twelve_motion.jpg)

[第六幕 1080p](render/Act06_Orbit_1080p.mp4) · [4K](render/Act06_Orbit_4K.mp4) · [缪尔赛思与升空](review/Act06_Orbit.jpg)

第三、六幕含短时强光。这些段落来自原 120 秒时间线，沿用国语混音。旧版 [v8](../v8/README.md) 保留。第七幕的五秒快切独立导出，其余长镜头尚未全部统一。

## 如何看对照

[玛恩纳左原图右中性姿态](review/mlynar_bind.png)和[十二人颜色回读](review/company_registration.json)只用于检查模型坐标与材质。在关闭动作、灯光及表情差分的原尺寸下，取各人脸部矩形内遮罩值至少 250 的像素比对。十二人共 150529 个样本，RGB 均一致。表情、透视、光照和视频压缩会改变成片像素。实际动作请看视频，4K 输出不会增加原画本身的细节。

## 本机复现

在项目根用 .venv 的 Python 分别运行 `-m v9.register_company`、`-m v9.reader_cut`、`-m v9.reader_cut full`、`-m v9.ensemble_cut`、`-m v9.reels 6`。完成后用 `-m v9.match_review` 回读对照。依赖 refs/local、前版场景素材、国语混音以及 Intel Quick Sync。角色素材只在本地使用。
