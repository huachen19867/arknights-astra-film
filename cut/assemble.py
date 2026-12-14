"""Join and validate the environment cut, retaining a frame-accurate edit list."""
from pathlib import Path
import json,subprocess
import cv2 as cv,numpy as np,imageio_ffmpeg
from scipy.io import wavfile
from film import SHOTS
from scripts.export_timing import build
D=Path('out/cut')
ff=imageio_ffmpeg.get_ffmpeg_exe()
out=Path('out/The_Long_Night_environment.mp4')
clock=build()
files={'S22':'../plates/S22_orbit.mp4'}
assert clock==json.loads(Path('out/timing.json').read_text(encoding='utf8'))
track='out/audio/master.wav'
sr,a=wavfile.read(track)
assert sr==48000 and a.shape==(11520000,2)
assert np.all(a[3516000:3520000]==0)
assert len(json.loads(Path('audio/score.json').read_text()))==144
assert all(abs(a[i*80000:(i+1)*80000].astype('f')).mean()>1e4 for i in range(144))
manifest=['ffconcat version 1.0']
frames=[]
for key,s in SHOTS.items():
    file=files.get(key,key+'.mp4')
    assert clock['shots'][key]==dict(start=s.start,end=s.end)
    v=cv.VideoCapture(str(D/file))
    assert [v.get(i) for i in [3,4,5,7]]==[1920,1080,24,s.frames],(key,v.get(7))
    v.release()
    manifest.extend([f"file '{file}'",f'duration {(round(s.end*1e6/24)-round(s.start*1e6/24))/1e6:.6f}'])
    frames.append(s.start+int(s.frames*(.71 if key in ('S22','S28') else .48)))
(D/'shots.ffconcat').write_text('\n'.join(manifest)+'\n',encoding='ascii')
subprocess.run([ff,'-v','error','-y','-f','concat','-safe','0','-i',str(D/'shots.ffconcat'),'-i',track,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','-metadata','title=The Long Night | Environment cut',str(out)],check=True)
v=cv.VideoCapture(str(out))
assert [v.get(i) for i in (3,4,5,7)]==[1920,1080,24,5760], [v.get(i) for i in (3,4,5,7)]
sheets=[]
for j,f in enumerate(frames):
    v.set(1,f)
    ok,im=v.read()
    assert ok
    im=cv.resize(im,(336,189),interpolation=cv.INTER_AREA)
    cv.putText(im,f'S{j+1:02}',(12,178),cv.FONT_HERSHEY_DUPLEX,.54,(248,248,245),1,cv.LINE_AA)
    sheets.append(im)
cv.imwrite('out/cut/overview.jpg',np.vstack([np.hstack(sheets[i:i+4]) for i in range(0,28,4)]))
v.release()
print(out,out.stat().st_size)
