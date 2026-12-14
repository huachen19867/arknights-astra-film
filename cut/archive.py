"""Copy the video without another generation of compression, verify lossless stereo."""
import subprocess as sp
from pathlib import Path
import imageio_ffmpeg,cv2 as cv
from scipy.io import wavfile
import numpy as np

ff=imageio_ffmpeg.get_ffmpeg_exe()
src=Path('out/The_Long_Night_environment.mp4')
dst=src.with_suffix('.mov')
track='out/audio/master.wav'
sp.run([ff,'-v','error','-xerror','-y','-i',str(src),'-i',track,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','pcm_s24le','-movflags','+faststart',str(dst)],check=True)
data=sp.check_output([ff,'-v','error','-xerror','-i',str(dst),'-map','0:a:0','-f','s32le','-'])
sr,wav=wavfile.read(track)
pcm=np.frombuffer(data,'<i4').reshape(-1,2)
assert sr==48000 and len(pcm)==sr*240 and np.array_equal(pcm,wav)
assert not np.any(pcm[1758*2000:1760*2000])
def video_digest(path):
    return sp.check_output([ff,'-v','error','-i',str(path),'-map','0:v:0','-c','copy','-f','hash','-'])
assert video_digest(src)==video_digest(dst)
v=cv.VideoCapture(str(dst))
assert [v.get(i) for i in (3,4,5,7)]==[1920,1080,24,5760]
print(dst,len(pcm),video_digest(dst).decode())
