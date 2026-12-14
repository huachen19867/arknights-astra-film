"""Shared character rigs and registration tools for Act VII."""
from .folio import assets,artwork
from .forms import Forms,R
from v3.stage import tex
import cv2 as cv
import numpy as np
from pathlib import Path
from functools import lru_cache
keys={0:'249_mlyss',2:'010_chen',3:'002_amiya',4:'4064_mlynar',5:'1014_nearl2',6:'1028_texas2',7:'1012_skadi2',
      8:'245_cello',9:'2025_shu',10:'003_kalts',11:'4133_logos',12:'1035_wisdel'}
@lru_cache(3)
def planes(i):
    path=artwork('char_'+keys[i])
    src=cv.imread(str(path),-1)
    matte=path.with_name(path.stem+'[alpha].png')
    a=cv.imread(str(matte),0) if matte.exists() else src[:,:,3]
    assert a.min()==0 and a.max()==255
    return np.ascontiguousarray(src[:,:,:3]),np.ascontiguousarray(a)
def guide():
    views=[]
    for i in keys:
        img,a=planes(i)
        n=img.shape[0]
        m=cv.resize(a,(n,n))[:,:,None]/255.
        tile=cv.resize((img*m+(1.-m)*[49,36,31]).astype('uint8'),(420,420),interpolation=cv.INTER_AREA)
        cv.putText(tile,str(i)+' / '+str(n),(5,18),0,.46,(225,230,210))
        for k in range(20,420,20):
            tile[k,:]+=12
            tile[:,k]+=12
        views.append(tile)
    cv.imwrite('v9/review/drafts/coordinates.jpg',np.vstack([np.hstack(views[j:j+3]) for j in range(0,12,3)]),[1,97])
if __name__=='__main__':guide()
anchors={0:(215,50),2:(208,65),3:(216,99),4:(216,40),5:(251,72),6:(224,48),7:(207,76),8:(223,68),9:(216,65),10:(206,63),11:(204,56),12:(221,134)}
def inspect_heads():
    heads=[]
    for i,(x,y) in anchors.items():
        im,a=planes(i)
        k=len(im)/420
        x,y=round(x*k),round(y*k)
        print(i,x,y)
        u=cv.resize(a,im.shape[:2])[y-132:y+192,x-162:x+162,None]/255
        heads.append((im[y-132:y+192,x-162:x+162]*u+(1-u)*[52,36,36]).astype(np.uint8))
    cv.imwrite('v9/review/drafts/heads.png',np.vstack([np.hstack(heads[j:j+4]) for j in range(0,12,4)]))
# Eye midpoint, scale, nose offset, chin, shoulder centre, shoulder breadth,
# hair length and fall direction. Measurements in each painting's native units.
measure={
 0:(1045,249,1.32,-4,327,1035,419,398,912,-1),
 2:(590,186,2.48,-13,233,586,288,211,280,-1),
 3:(692,315,1.97,8,375,696,442,228,444,1),
 5:(1225,346,1.73,-7,424,1247,501,392,638,-1),
 6:(1089,242,1.5,-13,333,1083,418,379,800,-1),
 7:(995,371,1.73,-7,451,1032,560,394,651,1),
 8:(741,225,2.29,13,278,722,337,239,863,1),
 9:(745,220,1.95,0,278,746,348,293,651,1),
 10:(1006,307,1.65,26,383,976,490,323,245,-1),
 11:(738,198,2.54,-6,252,731,322,257,246,1),
 12:(849,518,2.09,5,575,877,658,281,306,1)}
# Individual expression windows (x,y,size,open,blink,smile,spoken).
faces={3:(631,261,132,1,10,9,6),11:(674,126,132,1,3,2,5),0:(922,79,259,2,4,9,7),5:(1165,298,113,1,2,6,4),
       6:(1007,174,155,1,2,9,4),8:(696,195,93,1,2,11,5),
       9:(644,90,207,1,3,9,7),10:(861,176,249,1,2,11,10),12:(807,475,95,1,3,12,5)}
def sheets(g,i):
    img,a=planes(i)
    k=keys[i]
    if i in faces:
        def sample(n):
            path=f'char_{k}_1--char_{k}_{n}.png' if i==3 else f'avg_{k}_1--{n}$1.png'
            tile=cv.imread(str(assets/('char_'+k)/path))
            if i==3:return cv.resize(tile[222:310,470:560],(132,132),interpolation=cv.INTER_CUBIC)
            if i==11:return cv.resize(tile[83:171,427:517],(132,132),interpolation=cv.INTER_CUBIC)
            return tile
        samples=[sample(n) for n in (1,*faces[i][3:])]
        strip=np.vstack(samples)
    else:strip=np.zeros((5,1,3),np.uint8)
    return tex(g,img),tex(g,cv.cvtColor(a,cv.COLOR_GRAY2BGR)),tex(g,strip)

def sculpture(i):
    cx,cy,scale,nx,chin,sx,sy,span,locks,direction=measure[i]
    img,a=planes(i)
    size=len(img)
    # Use dense sampling for the face. Outer cloth can use longer triangles.
    def samples(start,end):
        return np.unique(np.clip(np.r_[0:start:7,start:end:2,end:size:6,size],0,size))
    x,y=np.meshgrid(samples(cx-175,cx+175),samples(cy-182,cy+148))
    x=x.astype(float)
    def g(u,v,w,h):return np.exp(-((x-u)/w)**2-((y-v)/h)**2)
    def s(t):
        t=np.clip(t,0,1)
        return t*t*(3.-2.*t)
    h=chin-cy
    hw=1.16*h
    trunk=span*.35*g(sx,sy+span*.47,span*.42,span*1.21)+span*.16*g(sx,sy,span*.62,span*.28)
    trunk+=span*.12*g(sx,sy+span*1.5,span*.52,span*.97)
    skull=h*(.65+.83*g(cx,cy-h*.21,hw,h*1.39)+.35*g(cx+nx,cy+.32*h,h*.14,h*.23))
    for side in (-1,1):
        skull+=h*.29*g(cx+side*hw*.95,cy-h*.15,h*.21,h*.89)
        skull-=h*.11*g(cx+side*h*.56,cy,.32*h,.18*h)
        trunk+=span*.23*g(sx+side*.48*span,sy+span*.54,span*.168,span*.66)
    # Keep a continuous neck and weight the two collars independently.
    head=1.-s((y-chin+np.maximum(0,np.abs(x-cx)-hw)*.48)/(sy-chin+.1*h))
    chest=1.-s((y-sy-.71*span)/(1.52*span))
    flow=s((np.abs(x-sx)-span*.27)/(.385*span))*s((y-cy+30)/(.76*locks))
    flow*=1.-s((y-cy-locks)/(.42*locks))
    if i==0: # Saluting hand and staff are rigid. Strands beneath the wrist remain loose.
        flow*=s((y-cy-55)/130)
    if i in (2,6,8):flow*=1.-.8*s((x-sx-.24*span)/(.23*span))
    z=(skull*head+trunk*(1.-head))*scale
    z+=26.*flow*np.cos((x-cx)/span*16.3+(y-cy)*.0027)
    p=np.stack([(x-cx)*scale,(y-cy)*scale,z],-1)
    m=Forms()
    m.patch(p,np.stack([x/size,y/size],-1),18,'ffffff',45)
    m.parts[-1][:,8:11]=np.stack([head,chest,flow*direction],-1).reshape(-1,3)
    return m.buffers()

class Character:
    composite='theatre.frag'
    def __init__(self,i,back):
        self.i=i
        self.back=back
    def textures(self,g):return sheets(g,self.i)
    def background(self):
        from v2.cinema import asset
        return cv.imread('v6/assets/trimount.png') if self.i==0 else asset(self.back)
    def build(self):return sculpture(self.i)

def bind(st,i,time,pose,chest,root,cam,face=(0.,0.,0.)):
    cx,cy,scale,nx,chin,sx,sy,span,*_=measure[i]
    st.update(artSkull=R(*pose),artChest=R(*chest),artRoot=root,artTime=float(time),style=i,
        artNeck=((sx-cx)*scale*.38,(chin-cy)*scale,39.),artFace=faces.get(i,(-100.,-100.,1.))[:3],
        artMood=face,exact=False,hasPaper=False,camera=cam)
    st['cranial']=np.array(root,dtype=float)
    st['skull']=st['artSkull']
    return st

# Each cut starts before a change of direction and ends on the next downbeat.
# Heading, chin, roll, camera bias, magnification, arc and wind impulse.
beats={2:(.27,-.22,.09,-215,1.07,-.28,1.04),3:(-.15,.25,-.08,142,1.15,.19,1.24),
       5:(.21,.21,-.24,175,.89,.26,1.33),6:(-.24,-.13,.07,-172,.94,-.17,.81),
       7:(.16,.12,.21,-154,.91,-.15,.62),8:(-.25,.13,.14,208,.96,.24,.83),
       9:(.17,-.12,-.1,121,.87,-.31,1.02),0:(.14,.22,.13,203,.99,-.24,1.04),
       10:(-.21,.08,-.07,185,1.12,-.13,.51),11:(.17,.11,-.09,-215,1.13,.23,.72),
       12:(-.17,-.18,.19,-202,1.02,.31,1.25)}
def beat(st,i,q):
    from .kinetic import ease
    y,h,r,x,size,arc,w=beats[i]
    u=ease(q,-6,26)
    v=ease(q,-1,32)
    b=ease(q,0,9)
    flutter=(1.-b) if i in (5,8,10) else 0.
    pose=(h*(u-.77),y*(u-.76),r*(u-.53))
    chest=(.06*(v-.5),.57*y*(v-.59),.54*r*(v-.62))
    root=(arc*(v-.5)*297,43*(1.-v)-16.*u,0.)
    cam=(x*(1.21-.57*u),86+56*(1.-u),size+arc*(u-.52))
    st['wind']=w*(.36+.76*u)
    return bind(st,i,q,pose,chest,root,cam,(flutter,b if i==0 else 0.,0.))

class Botanist(Character):
    composite='compose.frag'
    def __init__(self):super().__init__(0,'')
    def pose(self,t):
        from .stage import pose
        from .kinetic import ease
        j=t*60
        u=ease(j,5,81)
        shift=ease(j,54,133)
        up=ease(j,124,212)
        release=ease(j,195,280)
        blink=max(np.exp(-((j-37.)/4.1)**2),np.exp(-((j-137.)/5.9)**2))
        smile=ease(j,59,105)*(1.-ease(j,164,250))
        rot=(-.234+.283*u-.078*shift+.193*up-.123*release,
             -.19+.28*u-.044*shift+.134*up-.07*release,.074-.128*u+.087*shift-.113*up)
        chest=(.04-.071*u,-.092+.153*shift,.033-.068*up)
        root=(-61+64*u+16*shift-72*release,42.-43*u-32*up+14*release,0.)
        cam=(103+105*u+58*release,59-74*u+38*up-14*release,.933+.177*u-.324*release)
        st=pose(t)
        st.update(accent=(.99,.77,.38),wind=.18+.3*u+.15*shift+.53*up-.61*release)
        return bind(st,0,j,rot,chest,root,cam,(blink,smile,0.))
