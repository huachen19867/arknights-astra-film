"""S19 • Late spillway. Pure procedural plate, no file inputs."""
from functools import cache
import numpy as np
import cv2 as cv
from eng import W,H
from eng.draw import line,oval,poly,ribbon
from eng.palette import color
from eng.camera import rng
from .orbit import OUT

Y,X=np.indices((H,W),dtype=np.float32)
def noise(r,w,h):
    return cv.resize(r.standard_normal((h,w),dtype='f'),(W,H),interpolation=cv.INTER_CUBIC)

def blend(a,b,m):
    q=np.clip(m,0,1).astype('f')[...,None]
    return np.uint8(a*(1-q)+b*q)

def box(im,x,y,w,h,ink):
    cv.rectangle(im,(int(x),int(y)),(int(x+w),int(y+h)),color(ink),-1)

@cache
def land():
    r=rng(198)
    wash=sum(noise(r,k,2*k)*(6/k)**.59 for k in (6,12,24,48,96,192,384))
    strokes=noise(r,182,23)+.42*noise(r,517,87)
    grain=noise(r,W,H)
    sky=blend(color('62849a'),color('f3e8ce'),Y/437+wash*.047)
    mass=wash*.75+np.sin((X+Y*.9)/290)*.39
    sky=blend(sky,color('fff3da'),(mass+.26)*2)
    sky=blend(sky,color('8894a0'),(mass-.63)*1.1)
    sky=blend(sky,color('fff4d9'),np.exp(-((X-1350)/430)**2-((Y-226)/245)**2)*.92)
    im=sky.copy()
    for j,(nodes,shade,lit) in enumerate([
        ([145,97,210,180,302,146,250,334,397,357,224,160,100],'8190a0','c6c7bf'),
        ([73,175,205,280,204,367,330,433,421,365,289,216,254],'4b6571','8e9c92'),
        ([43,86,201,155,353,386,472,451,487,434,379,283,184],'1e373d','4e6657')]):
        ridge=np.interp(X[0],np.linspace(0,W,len(nodes)),nodes)
        for k in [28,63,135,360,830]:
            ridge+=np.interp(X[0],np.linspace(0,W,k),r.normal(0,22*(28/k)**.71,k))
        slope=np.gradient(cv.GaussianBlur(ridge[None,:],(71,1),15)[0])
        faces=strokes*.15+wash*.23+np.clip(slope,-2,2)*.25+.32
        cliff=blend(color(shade),color(lit),faces)
        cliff=blend(cliff,color('dddaca'),((Y-210-j*60)/280+wash*.08)*.81)
        im=np.where((Y>=ridge)[...,None],cliff,im)
    # Stepped concrete aqueduct. Project each span toward a vanishing point on the right.
    for i in range(15,0,-1):
        z=.8**(i-1)
        a=1240-1320*z
        b=1240-1056*z
        h=468-206*z
        k=468-165*z
        for w,c in [(85,'262e31'),(61,'576161'),(12,'a6a698')]:
            poly(im,[(a,h),(b,k),(b,k+w*z*.8),(a,h+w*z)],c)
        poly(im,[(a,h),(a+100*z,h+15*z),(a+58*z,h+113*z),(a+51*z,580),(a-4*z,580)],'404a4c')
        poly(im,[(a+85*z,h+16*z),(a+104*z,h+15*z),(a+67*z,h+120*z),(a+67*z,580),(a+38*z,580),(a+48*z,h+104*z)],'adab98')
        for off in [0,6,22,59]:
            line(im,[(a,h+off*z),(b,k+off*z*.8)],'b2b4a7' if off==6 else '373b3e',2*z)
        for x in np.linspace(a,b,12):
            y=468-(1240-x)*.156
            line(im,[(x,y),(x,y-23*z)],'414542',2*z)
        line(im,[(a,h-23*z),(b,k-18*z)],'383f41',2*z)
        if i in (2,3,5):
            for x in np.arange(a+112*z,b-23*z,2):
                line(im,[(x,h+98*z),(x-14*z,r.uniform(497,560))],r.choice(['abbfc3','a0b1b1','81979c','ccdad7']),2)
    for a,h,w in [(210,178,132),(593,277,68)]:
        s=w/130
        poly(im,[(a,h),(a+w,h+23*s),(a+w*1.1,547),(a-16*s,547)],'3a4346')
        poly(im,[(a+w,h+23*s),(a+w+51*s,h+4*s),(a+w+63*s,548),(a+w,547)],'858479')
        for x in [12,24,113]:
            line(im,[(a+x*s,h+23*s),(a+x*s,510)],'242c31',6*s)
        for y in [h-5*s,h+12*s,h+48*s]:
            line(im,[(a-14*s,y),(a+w,y+21*s),(a+w+68*s,y)],'272f32',10*s)
        for n in range(5):
            box(im,a+37*s+n*13*s,h+35*s,7*s,11*s,'c4bb9a')
        for n in range(3):
            line(im,[(a+n*20*s,h),(a+n*20*s,h-(90-26*n)*s)],'303637',2)
        cv.putText(im,'0'+str(int(a/100)),(a+int(33*s),int(h+129*s)),cv.FONT_HERSHEY_DUPLEX,1.5*s,color('b5aa8b'),max(1,int(s*2)),cv.LINE_AA)
    for a in range(W):
        h=int(508+33*np.sin(a*.004)+11*wash[500,a])
        line(im,[(a,h),(a,620)],'2d412e')
        for _ in range(3):
            oval(im,(a,h+r.normal()*10),(r.uniform(2,14),r.uniform(3,13)),r.choice(['233735','44543a','556040','313f2b']))
    # Atmospheric wash on distant structures
    im=blend(im,color('d7d6bd'),.6*np.exp(-((Y-482)/83)**2)+.28*np.exp(-((X-1275)/490)**2))
    rip=noise(r,59,484)+noise(r,24,237)
    water=cv.remap(im,X+rip*5,1130-Y+rip*9,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
    water=blend(water,color('394b49'),.34+.04*rip)
    water=blend(water,color('ffecba'),np.exp(-((X-1330+75*rip)/163)**2)*.71)
    im[563:]=water[563:]
    # Oblique plots leave a narrow canal. Project the rice rows along the banks.
    depth=np.maximum(0,Y-563)
    axis=1390-1.69*depth
    d=X-axis
    margin=8+depth*.56
    field=(np.abs(d)>margin)&(Y>=563)
    texture=noise(r,492,464)+noise(r,962,195)*.8
    wav=wash*.3+.34*texture+.11*grain+np.sin(Y*.056+X*.009)*.15
    light=.67+.4*np.sin(X*.004+Y*.018)-.7*depth/550
    crop=blend(color('3b401e'),color('9a812c'),wav+light)
    crop=blend(crop,color('f6cd6c'),wav+light-.51)
    crop=blend(crop,color('c5bfa1'),.48*np.exp(-depth/55))
    im[field]=crop[field]
    for h in [585,625,714,863]:
        for a,b in [(-80,1390-2.25*(h-563)-9),(1390-1.13*(h-563)+9,2020)]:
            y=h+(X[0]-b)*.046 if a<0 else h+(X[0]-a)*.062
            ix=(X[0]>=a)&(X[0]<=b)
            for off,ink in [(0,'373c29'),(-3,'b3a05d')]:
                line(im,np.c_[X[0,ix],y[ix]+off],ink,(h-510)/48)
    for sign in (-1,1):
        slope=-1.69+sign*.56
        for offset,w,c in [(0,.15,'2d3330'),(.16,.28 if sign>0 else .1,'898364'),(.43,.04,'e5cf8f')]:
            if sign<0 and offset>.2:continue
            a=1390+sign*8
            q=a+525*(slope+sign*offset)
            poly(im,[(a,562),(q,1088),(q+525*sign*w,1088)],c)
    for j in range(14):
        dy=18*1.3**j
        a=1398-dy*1.13
        h=563+dy
        line(im,[(a,h),(a+dy*.43,h)],'343930',1+dy/130)
        line(im,[(a,h),(a,h-dy*.42)],'282e29',1+dy/50)
        line(im,[(a,h-dy*.42),(a,h-dy*.36)],'e6d5ac',1+dy/48)
    for _ in range(6800):
        a,h=r.uniform((0,579),(W,H))
        z=(h-563)/517
        if abs(a-1390+1.69*(h-563))<14+(h-563)*.99:continue
        line(im,[(a,h),(a+z*r.uniform(4,17),h-12*z)],r.choice(['a7893b','e9c066','534920','c7a94b']),1+z)
    shafts=np.exp(-((X+Y*.83-1570)/200)**2)+.53*np.exp(-((X+Y*.83-1920)/85)**2)
    im=blend(im,color('ffe4a1'),shafts*.20)
    im=np.uint8(np.clip(im.astype('f')+(grain*3+strokes*2+wash*4)[...,None],0,255))
    return im,field,grain

@cache
def stems():
    r=rng(100)
    return r.uniform([1120,1098,130,.08,0],[2040,1250,426,.54,6.28],(165,5))

def render(f,n=320,ground=None):
    t=f/24
    im,field,grain=land()
    wind=np.sin(X*.009+Y*.017-t*2)+.33*np.sin(X*.021+Y*.028-t*3.6)
    bank=np.abs(X-1390+1.69*(Y-563))-8-(Y-563)*np.where(X>1390-1.69*(Y-563),1.05,.86).astype("f")
    dx=wind*np.maximum(0,Y-563)*.016*field*np.clip(bank*.05,0,1)
    water=(Y>=563)&(np.abs(X-1390+1.69*(Y-563))<(Y-563)*.54)
    dy=water*np.sin(Y*.53+t*3+X*.054)*2
    image=cv.remap(im,X+dx,Y+dy,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
    s=np.linspace(0,1,15)
    for x,y,w in [(361,302,82),(485,338,68),(718,390,41)]:
        for u,v in rng(x).uniform((0,0),(w,180),(40,2)):
            py=y+(v+t*160)%(493-y)
            if py>y+8 and py<479:
                line(image,[(x+u,py),(x+u-.5,py+8)],'b9c2bb')
    if ground is not None:
        ground(image,f)
    for a,b,h,k,seed in stems():
        if ground is not None:
            v=np.clip((f-41-(a-1120)*.041)/39,0,1)
            if v==0:continue
            h*=v*v*(3-2*v)
        lean=k+.1*np.sin(a*.009-t*2)+.044*np.sin(seed+t*4.2)
        u=a-h*lean*s**1.6
        v=b-h*s
        line(image,np.c_[u,v],'625324',3)
        for sign in (1,-1):
            spine=np.c_[u+sign*h*s*s*.39,b-h*(s*1.24-.52*s*s)]
            ribbon(image,spine,10*np.sin(s*np.pi),'45461c' if sign==1 else '807125')
            line(image,spine,'b0983d')
        z=h/330
        axis=np.arange(17)
        line(image,np.c_[u[-1]-axis*6.3*z,v[-1]+z*(.355*axis*axis-4*axis)],'b38934',2)
        for j in range(17):
            p=u[-1]-j*6.3*z
            q=v[-1]+z*(.355*j*j-4*j)
            for m in range(2+int(2.2+2*np.sin(j*4+seed))):
                oval(image,(p-(3*m+3*np.sin(seed+j))*z,q+(m*5+3*np.cos(j))*z),(5.9*z,2.3*z),['f9d883','cc973c','936529','daa745','bb852e','e5b555'][m],angle=-20-3*j+9*m)
    for a,b,k in rng(48).uniform([0,0,0],[1920,1080,1],(120,3)):
        oval(image,((a-48*t*k)%W,(b+15*t+25*np.sin(k*12+t))%H),(k*4,1),'ffe6a0',angle=-32)
    return blend(image,color('0c1922'),np.maximum(0,((X-940)/1220)**2+((Y-455)/750)**2-.42)*.38)

if __name__=='__main__':
    im=render(126)
    cv.imwrite(str(OUT/'spillway.jpg'),cv.resize(im,(1024,576),interpolation=cv.INTER_AREA))

