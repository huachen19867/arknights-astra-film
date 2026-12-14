"""Inspect the actual encoded movie, including each shot, each act and each cast beat."""
from .assemble import *
from scipy.io import wavfile
from scipy.signal import correlate
from pathlib import Path
import re,hashlib

def ff(path,*args):
    return sp.check_output([FF,'-v','error','-xerror','-i',str(path),*args])
def verify():
    sr,mix=wavfile.read('out/audio/master.wav')
    assert sr==48000 and mix.shape==(11520000,2)
    stats={}
    for src in (OUT,OUT.with_suffix('.mov')):
        meta=ff(src,'-f','ffmetadata','-').decode('utf8')
        assert meta.count('[CHAPTER]')==8,meta
        for i,ch in enumerate(meta.split('[CHAPTER]')[1:],1):
            base,start,end=map(int,re.search(r'TIMEBASE=1/(\d+)\s+START=(\d+)\s+END=(\d+)',ch).groups())
            shots=[s for s in SHOTS.values() if s.act==i]
            assert abs(start/base-shots[0].start/24)<.002 and abs(end/base-shots[-1].end/24)<.002
        sub=ff(src,'-map','0:s:0','-f','srt','-').decode('utf8')
        assert sub.count('-->')==6
        assert [s for s in (D/'dialogue.srt').read_text(encoding='utf8').splitlines() if s and not s.isdigit() and s not in sub]==[],sub
        video=ff(src,'-map','0:v','-c','copy','-f','hash','-').decode().strip()
        stats[src.suffix]=dict(video=video,chapters=8,subtitles=6)
        pcm=np.frombuffer(ff(src,'-map','0:a:0','-f','s32le','-'),'<i4').reshape(-1,2)
        if src.suffix=='.mov':
            assert np.array_equal(pcm,mix) and not pcm[3516000:3520000].any()
            stats['lossless_audio_samples']=len(pcm)
        else:
            assert 0<=len(pcm)-len(mix)<1024
            lags=[]
            for s in SHOTS.values():
                start=s.start*2000
                for ch in (0,1):
                    x=mix[start:start+48000,ch].astype('f')/2**31
                    y=pcm[start:start+48000,ch].astype('f')/2**31
                    lags.append(int(np.argmax(correlate(y,x,method='fft'))-len(x)+1))
            stats['max_start_lag_samples']=max(map(abs,lags))
            assert stats['max_start_lag_samples']<=1
        del pcm
    assert stats['.mov']['video']==stats['.mp4']['video']
    v=cv.VideoCapture(str(OUT))
    assert [v.get(i) for i in (3,4,5,7)]==[1920,1080,24,5760]
    targets=[s.start+int((.68 if s.id in ('S28','S22') else .46)*s.frames) for s in SHOTS.values()]
    beats=[4965+i*10 for i in range(24)]
    strips=[s.start+int((j+.5)*s.frames/6) for s in SHOTS.values() for j in range(6)]
    spikes=[1759,1760,1761,1762,1763,1764,4119,4120,4180,5285,5570,5759]
    grabs=set(targets+beats+strips+spikes)
    thumbs={}
    errors=[]
    samples=[]
    while v.grab():
        f=len(errors)
        errors.append(abs(v.get(cv.CAP_PROP_POS_MSEC)-f*1000/24))
        if f in grabs:
            ok,img=v.retrieve()
            assert ok
            thumbs[f]=cv.resize(img,(336,189),interpolation=cv.INTER_AREA)
            if f in targets:samples.append(float(img.std()))
            if f==targets[2]:cv.imwrite(str(D/'poster.jpg'),img,[cv.IMWRITE_JPEG_QUALITY,96])
    v.release()
    assert len(errors)==5760 and max(errors)<.1 and min(samples)>9
    assert thumbs[5759].mean()<2 and thumbs[4120].mean()>thumbs[4119].mean()+22
    def sheet(indices,cols,path,width,labels=None):
        tiles=[]
        for i,f in enumerate(indices):
            im=cv.resize(thumbs[f],(width,round(width*9/16)),interpolation=cv.INTER_AREA)
            if labels:
                cv.putText(im,labels[i],(9,len(im)-9),cv.FONT_HERSHEY_DUPLEX,.46,(12,12,12),3,cv.LINE_AA)
                cv.putText(im,labels[i],(9,len(im)-9),cv.FONT_HERSHEY_DUPLEX,.46,(240,240,240),1,cv.LINE_AA)
            tiles.append(im)
        cv.imwrite(str(D/path),np.vstack([np.hstack(tiles[j:j+cols]) for j in range(0,len(tiles),cols)]),[cv.IMWRITE_JPEG_QUALITY,94])
    sheet(targets,4,'overview.jpg',320,list(SHOTS))
    sheet(beats,4,'montage.jpg',252)
    sheet(spikes,4,'cues.jpg',244,list(map(str,spikes)))
    for act in range(1,9):
        picks=[f for f in strips if any(s.act==act and s.start<=f<s.end for s in SHOTS.values())]
        sheet(picks,6,f'act{act}.jpg',208,list(map(str,picks)))
    stats.update(frames=len(errors),duration_seconds=240,clock_error_ms=max(errors),unique_cast=len(set(ORDER)),cast_shots=len(CAST),beats=beats)
    (D/'verification.json').write_text(json.dumps(stats,indent=2))
    print(stats)
if __name__=='__main__':verify()
