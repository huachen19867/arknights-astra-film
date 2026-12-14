import argparse
import importlib
import subprocess
import warnings
from dataclasses import dataclass
from functools import cache
from pathlib import Path

import imageio_ffmpeg
import numpy as np

from eng import W, H
from eng.palette import ACTS, OPERATORS

FPS, BPM, FPB, BAR_FRAMES, TOTAL_BARS, TOTAL_FRAMES = 24, 144, 10, 40, 144, 5760


@dataclass(frozen=True)
class Shot:
    id: str
    act: int
    title: str
    start: int
    end: int
    operators: tuple
    palette: str

    @property
    def frames(self):
        return self.end - self.start


SHOTS = {}
for number, row in enumerate('''1 0 160 切城雪灰
1 160 320 巴别塔残响
1 320 480 火中抬眸 amiya
1 480 640 晶脉化雨
2 640 800 霜星余烬 frostnova
2 800 960 高台拔剑 chen
2 960 1120 赤霄 chen
2 1120 1280 双剑传承 chen amiya
3 1280 1440 霓虹旧报
3 1440 1600 黄铜拆信刀 mlynar
3 1600 1760 雨停 mlynar
3 1760 1920 未照耀的荣光 mlynar
3 1920 2080 耀骑士 nearl2
4 2080 2240 叙拉古狼雨
4 2240 2400 银蓝剑雨 texas2
4 2400 2560 深渊暗影
4 2560 2880 绯红歌姬 skadi2
5 2880 3120 金色弦音 virtuosa
5 3120 3440 怀黍离 shu
5 3440 3680 逆流露珠
6 3680 3920 水形分身 muelsyse
6 3920 4320 孤星破穹
7 4320 4480 维多利亚风暴
7 4480 4640 醒过来 kaltsit Mon3tr
7 4640 4800 青金骨笔 logos
7 4800 4960 裂空 wisadel
7 4960 5280 慈悲灯塔
8 5280 5760 罗德岛破晓'''.splitlines(), 1):
    act, start, end, title, *cast = row.split()
    key = f'S{number:02d}'
    SHOTS[key] = Shot(key, int(act), title, int(start), int(end),
                      tuple(OPERATORS if number == 27 else cast), tuple(ACTS)[int(act)-1])


@cache
def loader(key):
    name = 'shots.' + key.lower()
    try:
        return importlib.import_module(name).render
    except ModuleNotFoundError as error:
        if error.name != name:
            raise
        warnings.warn(f'{key} not implemented; rendering black')
        return lambda frame, count: np.zeros((H, W, 3), np.uint8)


def render(frame):
    if not 0 <= frame < TOTAL_FRAMES:
        raise ValueError(frame)
    shot = next(item for item in SHOTS.values() if item.end > frame)
    return loader(shot.id)(frame-shot.start, shot.frames)


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--shot', type=str.upper, choices=SHOTS)
    mode.add_argument('--range', nargs=2, type=int, metavar=('START', 'END'))
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if args.shot:
        shot = SHOTS[args.shot]
        start, end = shot.start, shot.end
    else:
        start, end = args.range
    if not 0 <= start < end <= TOTAL_FRAMES:
        parser.error('Expected 0 <= start < end <= 5760')
    args.out.parent.mkdir(parents=True, exist_ok=True)
    command = [imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-n', '-f', 'rawvideo',
               '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', str(args.out)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        with encoder.stdin:
            for frame in range(start, end):
                encoder.stdin.write(render(frame).tobytes())
        if encoder.wait():
            raise SystemExit(encoder.returncode)


if __name__ == '__main__':
    main()
