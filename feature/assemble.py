"""Mux the final feature with chapter marks and a switchable dialogue track."""
from pathlib import Path
import json,subprocess as sp
import cv2 as cv,numpy as np,imageio_ffmpeg
from film import SHOTS
from scripts.export_timing import build
from .stage import CAST,ORDER
D=Path('out/feature')
OUT=Path('out/The_Long_Night.mp4')
FF=imageio_ffmpeg.get_ffmpeg_exe()
def timecode(f):
    ms=round(f*1000/24)
    return f'00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}'

def assemble():
    clock=build()
    assert clock==json.loads(Path('out/timing.json').read_text(encoding='utf8'))
    assert len(ORDER)==len(set(ORDER))==12
    cuts=['ffconcat version 1.0']
    for key,shot in SHOTS.items():
        k=int(key[1:])
        file=key+'.mp4' if k in CAST else '../plates/S22_orbit.mp4' if k==22 else '../cut/'+key+'.mp4'
        v=cv.VideoCapture(str(D/file))
        assert [v.get(i) for i in [3,4,5,7]]==[1920,1080,24,shot.frames],file
        v.release()
        assert clock['shots'][key]==dict(start=shot.start,end=shot.end)
        cuts.extend([f"file '{file}'",f'duration {(round(shot.end*1e6/24)-round(shot.start*1e6/24))/1e6:.6f}'])
    (D/'shots.ffconcat').write_text('\n'.join(cuts)+'\n',encoding='ascii')
    meta=[';FFMETADATA1','title=大地长夜与微光','comment=明日方舟同人短片 · 纯代码动画']
    titles=['雪灰与残响','龙门暴雨','未照耀的荣光','狼雨与深海','弦音与稻浪','孤星','慈悲灯塔','破晓']
    for i,title in enumerate(titles,1):
        s=[x for x in SHOTS.values() if x.act==i]
        meta.extend(['[CHAPTER]','TIMEBASE=1/24',f'START={s[0].start}',f'END={s[-1].end}',f'title={title}'])
    (D/'chapters.txt').write_text('\n'.join(meta)+'\n',encoding='utf8')
    quotes=[(968,996,'斩！'),(1672,1747,'……下雨了。'),(1926,1999,'太阳啊，请为我颔首吧！'),
            (4484,4541,'Mon3tr，醒过来。'),(4650,4740,'有我在，预言便无从奴役我们。'),(4804,4850,'抬头看看怎么样？')]
    sub=D/'dialogue.srt'
    sub.write_text(''.join(f'{i}\n{timecode(a)} --> {timecode(b)}\n{line}\n\n' for i,(a,b,line) in enumerate(quotes,1)),encoding='utf8')
    cmd=[FF,'-v','error','-xerror','-y','-f','concat','-safe','0','-i',str(D/'shots.ffconcat'),'-i','out/audio/master.wav','-f','ffmetadata','-i',str(D/'chapters.txt'),'-i',str(sub),'-map','0:v:0','-map','1:a:0','-map','3:s:0','-map_metadata','2','-map_chapters','2','-c:v','copy','-c:s','mov_text','-metadata:s:s:0','language=zho','-disposition:s:0','default','-movie_timescale','24000','-movflags','+faststart']
    for out,codec in [(OUT,['-c:a','aac','-b:a','256k']),(OUT.with_suffix('.mov'),['-c:a','pcm_s24le'])]:
        tmp=out.with_suffix('.building'+out.suffix)
        sp.run(cmd+codec+[str(tmp)],check=True)
        tmp.replace(out)
        print(out,out.stat().st_size)
if __name__=='__main__':assemble()


