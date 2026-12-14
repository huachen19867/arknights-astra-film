"""Read back the actual portrait mesh at one source pixel per pixel."""
from .company import Character,planes,measure,bind,keys
from .stage import Stage,D,np,cv,gl
from .registration import verify
import json
def all_heads():
    verify()
    report=json.loads((D/'review/mlynar_registration.json').read_text())
    rows={keys[4]:report['eyes_nose_mouth']}
    ctx=gl.create_standalone_context()
    for i,(x,y,scale,_,chin,*_) in measure.items():
        src,a=planes(i)
        x0,y0=x-256,y-144
        st=bind({},i,0.,(0,0,0),(0,0,0),(0,0,0),(0,0,1672/(512*scale)))
        st.update(exact=True)
        scene=Stage(512,288,Character(i,'inserts2'),ctx)
        scene.render(0.,state=st,read=False)
        raw=np.frombuffer(scene.face.read(components=4),np.uint8).reshape(288,512,4)
        rect=np.s_[144-40:144+chin-y,256-62:256+62]
        alpha=cv.resize(a,src.shape[:2])[y0:y0+288,x0:x0+512][rect]
        valid=alpha>=250
        delta=cv.absdiff(raw[rect][:,:,2::-1],src[y0:y0+288,x0:x0+512][rect])[valid].astype(float)
        rows[keys[i]]=dict(pixels=len(delta),exact=int((delta.max(1)==0).sum()),max_abs=float(delta.max()),mean_abs=float(delta.mean()))
        print(keys[i],rows[keys[i]],flush=True)
        del scene
    (D/'review/company_registration.json').write_text(json.dumps(rows,indent=2),'utf-8')
if __name__=='__main__':all_heads()
