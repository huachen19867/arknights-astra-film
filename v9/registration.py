"""Check texel registration before weather or colour grading. Also sample the actual film frames."""
from .stage import D,Stage,cv,np
from . import folio
from .sun import reader
import json

class Rest(folio.Reader):
    def build(self):return folio.model(False)

def verify():
    # One unposed character through the same shader; no camera oversampling.
    rig=Stage(2048,1152,Rest())
    st=folio.acting(reader(531),531,True)
    st.update(camera=(16*1.52,406*1.52,1672/(2048*1.52)),exact=True,artSkull=np.eye(3),
              artChest=np.eye(3),artRoot=(0,0,0),wind=0.,artTime=0.)
    rig.render(0,read=False,state=st)
    render=np.frombuffer(rig.face.read(components=4),np.uint8).reshape(1152,2048,4)
    p=folio.artwork()
    src=folio.load(p)[:1152]
    alpha=folio.load(p.with_name(p.stem+'[alpha].png'))[:,:,0]
    alpha=cv.resize(alpha,(2048,2048),interpolation=cv.INTER_LINEAR)[:1152]
    raw=render[:,:,2::-1]
    delta=cv.absdiff(src,raw)
    result={}
    for desc,x0,y0,x1,y1 in [('eyes_nose_mouth',1008,147,1098,244),('hair_ears_neck',905,12,1155,317),('bust',700,10,1315,646)]:
        box=np.s_[y0:y1,x0:x1]
        valid=alpha[box]>=250
        e=delta[box][valid].astype(float)
        result[desc]=dict(pixels=len(e),exact=int((e.max(axis=1)==0).sum()),max_abs=float(e.max()),mean_abs=float(e.mean()))
    result['source']=str(p)
    result['pass']='Neutral camera at source scale, material only, alpha >= 250. Does not measure posed or compressed frames.'
    report=D/'review'/'mlynar_registration.json'
    print(result,flush=True)
    report.write_text(json.dumps(result,indent=2),'utf-8')
    def panel(img,mask):
        u=mask[:,:,None]/255.
        return (img*u+(1.-u)*[45,36,29]).astype('uint8')[0:476,763:1239]
    a=panel(src,alpha)
    b=panel(raw,render[:,:,3])
    cv.imwrite(str(D/'review'/'mlynar_bind.png'),np.hstack([a,b]))

if __name__=='__main__':verify()

