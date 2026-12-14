"""Check the encoded shot including its actual timebase. A visual review is still necessary."""
from .sequence import *
import json
def inspect(target,n,ids):
    cap=cv.VideoCapture(str(target))
    w,h,fps=(cap.get(i) for i in [3,4,5])
    assert fps==60
    prev=None
    differences=[]
    drift=0
    j=0
    while cap.grab():
        drift=max(drift,abs(cap.get(cv.CAP_PROP_POS_MSEC)-j*1000/fps))
        if j in ids or w==1920:
            ok,im=cap.retrieve()
            assert ok
            if j in ids:
                cv.imwrite(str(review/f'{target.stem}_{j}.jpg'),im,[1,96])
            if w==1920:
                small=cv.resize(im,(320,180),interpolation=cv.INTER_AREA)
                if prev is not None:differences.append(float(cv.absdiff(small,prev).mean()))
                prev=small
        j+=1
    cap.release()
    assert j==n and drift<.05,(j,drift)
    y=sp.check_output([FF,'-v','error','-xerror','-i',target,'-map','0:a:0','-ac','2','-ar','48000','-f','f32le','-'])
    assert len(y)//8==n*800,(len(y)//8,n*800)
    stats=dict(width=w,height=h,fps=fps,frames=j,drift=drift,samples=len(y)//8)
    if differences:
        stats.update(peak_deltas=[int(k+1) for k in np.argsort(differences)[-6:]],min_delta=min(differences))
    print(stats)
    (review/f'{target.stem}.json').write_text(json.dumps(stats,indent=2))
if __name__=='__main__':
    ids=[0,42,66,97,125,155,170,202,240,265,302,338,366,399]
    inspect(out/'Muelsyse_1080p.mp4',400,ids)
    inspect(out/'Muelsyse_4K.mp4',400,[240])
    expr='+'.join(f'eq(n,{i})' for i in ids[:12])
    sp.run([FF,'-v','error','-y','-i',out/'Muelsyse_1080p.mp4','-vf',f"select='{expr}',scale=512:288:flags=lanczos,tile=3x4",'-frames:v','1','-q:v','2',review/'S21.jpg'],check=True)


