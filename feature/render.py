from feature.stage import *
from film import SHOTS
import subprocess,imageio_ffmpeg,os,sys
from concurrent.futures import ProcessPoolExecutor
OUT=Path('out/feature')
def process(k,preview=False):
    cv.setNumThreads(2)
    shot=SHOTS[f'S{k:02}']
    cap=cv.VideoCapture(str(D/f'{shot.id}.mp4'))
    n=shot.frames
    if preview:
        f={8:63,10:50,11:65,12:54,13:91,17:151,18:105,19:158,21:103,24:108,26:82,27:215}.get(k,int(n*.44))
        cap.set(1,f)
        ok,im=cap.read()
        assert ok
        a=composition(im,k,f,n)
        cv.imwrite(str(OUT/f'{shot.id}.jpg'),a)
        cap.release()
        return cv.resize(a,(420,236),interpolation=cv.INTER_AREA)
    temp=OUT/f'{shot.id}.part.mp4'
    cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-threads','3','-crf','15','-pix_fmt','yuv420p',str(temp)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as enc:
        with enc.stdin:
            for f in range(n):
                ok,im=cap.read()
                assert ok,(shot.id,f)
                enc.stdin.write(composition(im,k,f,n).tobytes())
        if enc.wait():raise RuntimeError(k)
    cap.release()
    os.replace(temp,OUT/f'{shot.id}.mp4')
    print(shot.id,flush=True)
if __name__=='__main__':
    if 'study' in sys.argv:
        a=[process(k,True) for k in CAST]
        a.append(np.zeros_like(a[0]))
        cv.imwrite(str(OUT/'casting.jpg'),np.vstack([np.hstack(a[i:i+3]) for i in range(0,18,3)]))
    else:
        with ProcessPoolExecutor(3) as pool:
            list(pool.map(process,list(map(int,sys.argv[1:])) or list(CAST)))
