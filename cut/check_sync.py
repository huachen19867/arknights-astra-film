"""Inspect video frame cadence and compare the encoded audio against the mix."""
from pathlib import Path
import json, subprocess
import cv2 as cv, imageio_ffmpeg, numpy as np
from scipy.io import wavfile
from scipy.signal import correlate
from film import SHOTS

ff=imageio_ffmpeg.get_ffmpeg_exe()
video='out/The_Long_Night_environment.mp4'
def decode(*args):
    return subprocess.check_output([ff,'-v','error','-xerror','-i',video,*args])
pcm=np.frombuffer(decode('-vn','-f','f32le','-'),'<f4').reshape(-1,2)
sr,source=wavfile.read('out/audio/master.wav')
assert sr==48000 and 0<=len(pcm)-len(source)<1024
lags=[]
for s in SHOTS.values():
    start=s.start*2000
    x=source[start:start+48000,0].astype('f')/(2**31)
    y=pcm[start:start+48000,0]
    lags.append(int(np.argmax(correlate(y,x,method='fft'))-len(x)+1))
assert max(map(abs,lags))<=1,lags
def peak(x):
    return round(float(20*np.log10(max(1e-10,np.max(abs(x))))),2)
pause=pcm[3516000:3520000]
summary=dict(shot_audio_offset_samples=lags,aac_pause_peak_dbfs=peak(pause),aac_inner_pause_dbfs=peak(pause[512:-512]))
v=cv.VideoCapture(video)
times=[]
strip=[]
indices=[3103,3120,3153,3177,3206,3286]
while v.grab():
    f=len(times)
    times.append(v.get(cv.CAP_PROP_POS_MSEC))
    if f in indices:
        ok,frame=v.retrieve()
        assert ok
        strip.append(cv.resize(frame,(400,225),interpolation=cv.INTER_AREA))
v.release()
assert len(times)==5760
errors=np.abs(np.asarray(times)-np.arange(len(times))*1000/24)
summary.update(decoded_frames=len(times),max_clock_error_ms=round(float(errors.max()),5))
assert errors.max()<.1,summary
print(summary)
cv.imwrite('out/cut/regrowth.jpg',np.vstack([np.hstack(strip[:3]),np.hstack(strip[3:])]))
Path('out/cut/sync.json').write_text(json.dumps(summary,indent=2))
