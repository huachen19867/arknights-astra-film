import sys,subprocess,os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import cv2 as cv,numpy as np,imageio_ffmpeg
from film import SHOTS
from .common import D
ff=imageio_ffmpeg.get_ffmpeg_exe()
def frame(k,f,n):
    if k<=8:
        from .common import first
        return first(k,f,n)
    if k==19:
        from plates.regrowth import field_frame
        return field_frame(f)
    if k<=18:
        from .middle import middle
        return middle(k,f,n)
    from .last import last
    return last(k,f,n)
def do(k):
    cv.setNumThreads(2)
    shot=SHOTS[f'S{k:02}']
    dest=D/f'{shot.id}.mp4'
    temp=D/f'{shot.id}.part.mp4'
    if k==22:
        return k
    cmd=[ff,'-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-threads','3','-crf','16','-pix_fmt','yuv420p',str(temp)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as enc:
        with enc.stdin:
            for f in range(shot.frames):
                im=frame(k,f,shot.frames)
                enc.stdin.write(im.tobytes())
        if enc.wait():raise RuntimeError(shot.id)
    os.replace(temp,dest)
    return k
if __name__=='__main__':
    with ProcessPoolExecutor(3) as pool:
        for k in pool.map(do,map(int,sys.argv[1:])):print('encoded',k,flush=True)
