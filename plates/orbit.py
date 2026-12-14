"""Independent environment pass. Run from project root with python -m plates.orbit."""
from functools import cache
from pathlib import Path
import subprocess
import cv2 as cv
import imageio_ffmpeg
import numpy as np
from scipy.spatial import Delaunay
from eng import W,H
from eng.draw import line,poly,oval,particles
from eng.fx import sky,glow,finish
from eng.camera import Camera3D,ease,rng
from eng.palette import color

OUT=Path('out/plates')
OUT.mkdir(exist_ok=True,parents=True)
X,Y=960,400
def clouds(seed):
    r=rng(seed)
    field=np.zeros((H,W),np.float32)
    for k in [4,8,16,32,64,128,256,512]:
        field+=cv.resize(r.standard_normal((k,k),dtype=np.float32),(W,H),interpolation=cv.INTER_CUBIC)/k**.57
    return field

@cache
def heavens():
    y,x=np.ogrid[:H,:W]
    dust=clouds(63)
    nebula=np.exp(-((y-760+.41*x+100*dust)/175)**2)*np.clip(dust+.76,0,2)
    im=sky('040520','28458a')
    cv.add(im,np.uint8(nebula[...,None]*[68,27,29]),dst=im)
    particles(im,'stars',0,4600,'8197ca')
    particles(im,'stars',0,420,'fff6ec',29)
    for a,b in rng(302).integers([0,0],[W,H],(27,2)):
        line(im,[(a-7,b),(a+7,b)],'a2d3ff')
        line(im,[(a,b-11),(a,b+11)],'defaff')
    # Limb of a planet beyond the shell
    d=np.hypot(x-1310,y-2000)-1330
    im[d<0]=np.array([53,23,12])+np.clip((dust[d<0]+1.2)[:,None]*[49,35,14],0,155)
    for scale,ink in [(88,[85,48,18]),(17,[145,140,66]),(3,[200,210,211])]:
        cv.add(im,np.uint8(np.exp(-np.abs(d[...,None])/scale)*ink),dst=im)
    veil=sky('0d1a46','e9ad97')
    cv.add(veil,np.uint8(np.clip(.5+dust,0,2)[...,None]*[52,23,17]),dst=veil)
    for radius in range(180,1350,180):
        oval(veil,(X,Y),(radius,radius*.78),'627eae',1)
    for a in np.arange(0,2*np.pi,.09817477):
        line(veil,[(X,Y),(X+1400*np.cos(a),Y+1120*np.sin(a))],'6685ae')
    glow(veil,(960,750),(920,190),'4e4637')
    return im,veil

@cache
def shell():
    r=rng(51)
    p=r.uniform((-220,-220),(2140,1300),(1320,2))
    p=np.vstack((p,r.normal((X,Y),(158,99),(750,2)),[[-300,-300],[2220,-300],[2220,1400],[-300,1400]]))
    triangles=p[Delaunay(p).simplices]
    centers=triangles.mean(1)
    direction=centers-[X,Y]
    dist=np.linalg.norm(direction,axis=1)
    delay=np.maximum(0,dist*.048+r.uniform(-3,3,len(dist)))
    speed=r.uniform(.4,2.6,len(dist))
    return triangles,centers,direction,delay,speed,r.uniform(-.13,.13,len(dist))

def rupture(im,frame):
    triangles,centers,direction,delay,speed,spin=shell()
    t=frame-200
    if t<0: return
    cosmos=heavens()[0]
    age=t-delay
    mask=np.zeros((H,W),np.uint8)
    for tri in np.int32(triangles[age>=0]):
        cv.fillConvexPoly(mask,tri,255)
    cv.copyTo(cosmos,mask,im)
    # Rotating facets move toward the camera at different depths.
    z=1000-age*speed*5.3
    active=np.where((age>=0)&(z>100))[0]
    a=age[active,None]
    theta=a*spin[active,None]
    dx,dy=np.moveaxis(triangles[active]-centers[active,None,:],2,0)
    scale=np.exp(-a*.011)
    u=(dx*np.cos(theta)-dy*np.sin(theta))*scale
    v=(dx*np.sin(theta)+dy*np.cos(theta))*scale
    px,py=(centers[active]-[960,540]+direction[active]*a*.003).T
    xyz=np.stack((px[:,None]+u,py[:,None]+v*np.cos(theta*1.7)+.012*a*a,z[active,None]+v*np.sin(theta*1.7)),2)
    screen,_=Camera3D(fov=56.74).project(xyz)
    valid=np.all((screen.mean(1)>-130)&(screen.mean(1)<[2050,1210]),axis=1)
    inks=['162956','294780','5e77a8','87c2de','ecffff']
    for j in np.argsort(-z[active]):
        if not valid[j]: continue
        k=active[j]
        c=int(4.99*abs(np.cos(spin[k]*age[k]))**6)
        poly(im,screen[j],inks[c],'c1faff' if c>2 else '5782be',1)

@cache
def port():
    im=np.zeros((H,W,3),np.uint8)
    r=rng(48)
    for level,ink in enumerate(['55507a','302d54','131833','080f22']):
        for x in range(-60,W,38+level*10):
            y=int(920+level*68-r.uniform(12,124)-.00016*(x-X)**2)
            w=int(r.uniform(30,115))
            cv.rectangle(im,(x,y),(x+w,H),color(ink),-1)
            line(im,[(x,y),(x+w,y)],'baa6ab')
            for _ in range(4):
                u=x+int(r.integers(w))
                line(im,[(u,y),(u,y-int(r.integers(5,85)))],ink,2)
            for h in range(y+8,H,11):
                if r.random()<.42:line(im,[(x+4,h),(x+w//2,h)],'efac70' if level>1 else 'cdc1bc',2)
    for x,top,w in [(70,310,58),(375,650,19),(1690,530,33),(1870,204,49),(855,723,12),(1065,723,12)]:
        for s in [-1,1]:
            line(im,[(x+s*w,top),(x+s*w,H)],'080e21',9)
            line(im,[(x+s*w,top),(x,top-110)],'0b142b',4)
            for h in range(top,H,2*w):
                line(im,[(x+s*w,h),(x-s*w,h+2*w)],'101831',5)
                line(im,[(x-w-9,h),(x+w+9,h)],'10132a',7)
                line(im,[(x-w,h-4),(x+w,h-4)],'bd8980')
        line(im,[(x,top),(x,top-180)],'12172a',3)
        oval(im,(x,top-180),(4,4),'ff6446')
        line(im,[(x,top),(x+int((X-x)*.53),1000)],'131731',2)
    return im,cv.inRange(im,(1,1,1),(255,255,255))

def render(f,n=400):
    im=heavens()[1].copy()
    rupture(im,f)
    t=f-200
    power=ease((f-55)/125)*(1-ease((t-24)/105))
    tip=int(966-566*ease((f-92)/108)-570*ease(t/14))
    if power>.001:
        w=1+int(power*(9+28*np.exp(-abs(t)/15)))
        layer=im.copy()
        glow(im,(X,tip+360),(w*6,470),'498acc')
        for m,c in [(2,'75dcff'),(1,'ffffff')]:
            poly(im,[(X,tip-5),(X+w*m,1000),(X-w*m,1000)],c)
        for i in range(16):
            x=int(X+np.sin(i*85)*w*2.4)
            y=tip+int((i*127-f*14)%680)
            line(im,[(x,y),(x,y+60)],'caffff')
        glow(im,(X,tip),(185,39),'99faff')
        glow(im,(X,tip),(54,60),'ffffff')
        mix=ease(power*3)
        cv.addWeighted(im,mix,layer,1-mix,0,dst=im)
    if 0<=t<90:
        for q in (1,.94,.73):
            radius=int(q*25*t)
            oval(im,(X,Y),(radius,radius*.57),'a9f7ff',2,angle=-12)
        glow(im,(X,Y),(490,130),'397fc2')
    front,mask=port()
    cv.copyTo(front,mask,im)
    glow(im,(X,977),(140+power*120,100),'db704a')
    zoom=1.11-.105*ease(f/399)
    mat=cv.getRotationMatrix2D((X,Y),-3*(1-ease(f/250)),zoom)
    mat[:,2]+=rng(f).normal(0,5*np.exp(-abs(t)/9),2)
    im=cv.warpAffine(im,mat,(W,H),borderMode=cv.BORDER_REFLECT)
    if 0<=t<12:
        im=cv.addWeighted(im,1,im,0,175*(1-t/12)**3)
    return finish(im,f)

if __name__=='__main__':
    path=OUT/'S22_orbit.mp4'
    args=[imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(path)]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as enc:
        with enc.stdin:
            for f in range(400):
                frame=render(f)
                if f in (0,175,200,233,270,399): cv.imwrite(str(OUT/f'S22_{f}.jpg'),frame)
                enc.stdin.write(frame.tobytes())
        raise SystemExit(enc.wait())


