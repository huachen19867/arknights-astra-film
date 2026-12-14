# v12 · Sprint 1 技术日志 | 2026-12-13

从项目根目录运行 `.venv/Scripts/python.exe -B v12/qa_cast.py`，重建 [全员图](review/v12_cast_12_sheet.jpg) 和 [转头图](review/v12_head_turns.jpg)。每张 3864 × 2178，转头按行从 −0.45 到 +0.45 弧度。渲染不读取图片；复用本机已有的只读 ../.references/noroi-iwai/jj，Numba 缓存放在 v12/cache。旧版 engine 会变更工作目录，因此未直接导入。

时间轴 timeline.py 读取 v3 的采样点、幕节拍与 v4 对白 JSON，区间左闭右开。19 个 SFX 保留同名三连斩及 2725 帧半拍；核对 960、1160、2200 与六个对白起点。speech_envelope() 按 24 位小端符号扩展，双声道合算 RMS、三帧平滑，按角色发声区间将对应帧传给 open，不能让多人同时套整个混音。

cast.py 的 OperatorFig(name).draw(cel, frame, center, size, yaw) 以眼线为锚，size 为眼至下巴像素，pose 可替换 jj 姿态，guard=True 切阿米娅剑形态。props.py 负责局部道具。satsuei.py 接收 BGR uint8；particles 原地绘制 rain/snow/ash/embers/bokeh，beams 与 grade_and_finish 返回新画面，impact 按局部帧取四相。

目检两图后修正远眼遮挡、过曝、赤霄挡眼与副手残光、琴身和护手出框。1080p 热态每人一帧，优化后两轮均值 0.390、0.316 秒，单独摄影六帧约 0.033 秒，未稳定达到预算。校样不是连续动作验证；几何手型、衣褶、发根与角色动作差异仍需分镜细修。未渲染八幕或混音。
