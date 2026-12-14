"""Environment assembly. Never invokes a cast renderer."""
from pathlib import Path
from functools import lru_cache
import numpy as np, cv2 as cv
from PIL import Image, ImageFont, ImageDraw
from eng import W,H
from eng.draw import poly,line,oval,particles,MangaLayout,ribbon,draw_ink_slash
from eng.camera import ease,rng,Camera3D
from eng.fx import glow,god_rays,impact_frame,sky,bloom
from eng.palette import color
from plates.locations import street,abyss
from plates.orbit import heavens,clouds
from plates.spillway import box,blend
from math import pi,sin,cos
D=Path('out/cut')
SIZE=(W,H)
PALETTE=['63dbff','fb284b','ffd57a','fff4b5','86beff','ee244a','f2bd70','66d2ad','a1fff9','edffff','4f94fc','ff4247']
def tint(im,c,amount):
    return cv.LUT(im,np.uint8(np.clip(np.arange(256)[:,None,None]*(1-amount)+np.array(color(c))*amount,0,255)))
def mix(a,b,q):
    return cv.addWeighted(a,1-q,b,q,0)
def lens(im,z=1,roll=0,pan=0,lift=0):
    m=cv.getRotationMatrix2D((960,540),roll,float(z))
    m[:,2]+=[pan,lift]
    return cv.warpAffine(im,m,SIZE,borderMode=cv.BORDER_REFLECT_101)
@lru_cache(16)
def lettering(words,size):
    font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',size)
    im=Image.new('L',(W,H))
    d=ImageDraw.Draw(im)
    d.text((960,540),words,font=font,fill=255,anchor='mm')
    return np.array(im)
def caption(im,words,y,size,alpha,ink='fff5dd'):
    mask=lettering(words,size)[540-size:540+size]
    patch=im[y-size:y+size]
    patch[:]=blend(patch,color(ink),mask.astype('f')*(alpha/255))
def flash(im,t,scale=1):
    if 0<=t<13:cv.addWeighted(im,1,im,0,scale*183*(1-t/13)**3,dst=im)
def drift(im,f,hue,seed=87,num=350,speed=3):
    a,b,z=rng(seed).random((3,num))
    u=(a*W+z*150*np.sin(f*.021+12*b)-f*.86)%W
    v=(b*H+f*speed*(z+.26))%H
    for x,y,k in zip(u,v,z):
        oval(im,(x,y),(1+k**6*6,1+k**6*2),hue,angle=sin(k*42+f*.041)*65)
def wave(im,f,base,ink,width=5,offset=0):
    x=np.arange(-50,1991,6)
    y=base+np.sin(x*.0043+f*.024+offset)*129+np.sin(x*.002-f*.033)*73
    ribbon(im,np.c_[x,y],width*(1.2+np.sin(x*.006+offset)),ink)
def burst(im,f,at,ink,center=(960,540),power=1):
    t=f-at
    if not 0<=t<110:return
    a,b,c=rng(at+992).random((3,280))
    u=np.c_[np.sin(a*2*pi),np.cos(a*2*pi)]
    length=power*(t+1)**.78*(14+62*b)
    v=center+u*length[:,None]
    ends=v-u*((3+69*c**3)*(1-t/110))[:,None]
    cv.polylines(im,list(np.int32(np.stack([v,ends],1))),False,color(ink),2,cv.LINE_AA)
    if t<47:
        for z in [.78,1.1]:oval(im,center,(t*52*z,t*14*z),ink,max(1,int(7-t/6)),angle=-9)
    flash(im,t)
def crystals(im,f,count=48,ice=False,scale=1):
    r=rng(4)
    org=r.uniform((-1300,-850,230),(1300,850,2300),(count,3))
    org[:,2]=((org[:,2]-f*9)%2050)+150
    a=r.random(count)*pi*2+f*.012
    shape=np.array([[0,-1.7,0],[.48,-.21,0],[0,1.4,0],[-.38,.25,0],[.09,.06,-.45]])
    pts=np.repeat(shape[None],count,axis=0)*r.uniform(25,164,(count,1,1))*scale
    for i,j in [(0,2),(0,1)]:
        p,q=pts[:,:,i].copy(),pts[:,:,j].copy()
        pts[:,:,i]=p*np.cos(a[:,None])-q*np.sin(a[:,None])
        pts[:,:,j]=p*np.sin(a[:,None])+q*np.cos(a[:,None])
    projected,_=Camera3D(fov=62,roll=.04*sin(f*.023)).project(pts+org[:,None])
    inks=('b3f8ff','93b8ca','4a788f','d6ffff') if ice else ('241c2b','493044','0e1121','492032')
    for i in np.argsort(-org[:,2]):
        p=projected[i]
        for j in range(4):poly(im,p[[j,(j+1)%4,4]],inks[j])
        line(im,p[[0,1,2]],'f0ffff' if ice else 'ff743a',1)
@lru_cache(8)
def bg(k):
    if k in (3,7,12):return street(k)
    if k==17:return abyss()
    if k==22:return heavens()[0]
    if k==2:
        a=sky('16132a','644337')
        glow(a,(660,418),(605,496),'966434')
        particles(a,'stars',0,2350,'edcd97')
        return a
    raise ValueError(k)
def constellation(im,f):
    stars=rng(323).normal((0,0,1300),(830,480,290),(104,3))
    cam=Camera3D(position=(f*.96,0,1.7*f),target=(0,0,1300),roll=f*.002)
    p,z=cam.project(stars)
    for i,u in enumerate(p):
        for j in np.argsort(np.linalg.norm(p-u,axis=1))[1:3]:
            if np.linalg.norm(p[j]-u)<151:line(im,[u,p[j]],'d4ab6c')
        oval(im,u,(3,3),'ffebaf')
    for j in range(3):
        oval(im,(960,540),(310+j*89,268+j*72),'cf9b5c',2,f*.48+j*15)
    for x,y,k in rng(199).uniform([0,0,0],[W,H,1],(78,3)):
        oval(im,((x-f*(2+3*k))%W,(y+f*(1+k)+43*sin(f*.027+x))%H),(4+18*k,1+7*k*abs(cos(f*.06+x))),'fff3d5',angle=sin(x+f*.023)*56)
def arc(im,f,at,ink,flip=1):
    q=(f-at)/44
    if not -.2<=q<1.35:return
    x=-640+3430*ease(q)
    y=694-134*q
    spine=[(x+flip*s,y+.00014*s*s-.36*s) for s in (-1600,-870,-440,0,550,1200)]
    w=5+100*sin(pi*ease((q+.2)/1.55))
    draw_ink_slash(im,spine,w,ink,'fff8e1',at+225)
    glow(im,(x,y),(339,118),ink)
    burst(im,f,at+20,ink,(960,590),.72)
def first(k,f,n):
    t=f/(n-1)
    if k==1:
        im=lens(bg(3),1.43-.33*t,-4+3*t,167*t-102,32)
        im=tint(im,'27303c',.46)
        crystals(im,f,24,False,.54)
        for x in (475,1450):
            if sin(f*pi/20)>0:glow(im,(x,303),(96,47),'b71100')
        drift(im,f,'e7dbca')
        im=tint(im,'060914',1-ease(f/32))
    elif k==2:
        im=lens(bg(2),1.23,-3+t*6)
        constellation(im,f)
        q=ease(f/25)*ease((n-f)/25)
        im=tint(im,'131124',q*.52)
        caption(im,'大 地 长 夜 与 微 光',532,92,q)
        caption(im,'T H E    L O N G    N I G H T',652,23,q*.8)
    elif k==3:
        im=lens(bg(3),1.08+t*.45,1.5,60-230*t,24-148*t)
        drift(im,f,'ff924b',319,473,-6)
        for j in range(6):
            a=f*.026+j*pi/3
            x=952+374*cos(a);y=603+103*sin(a)
            oval(im,(x,y),(27+9*sin(a),37),'49ceff',3,34*sin(a))
            glow(im,(x,y),(73,73),'156d96')
    elif k in (4,5):
        im=mix(bg(3),bg(7),ease((f-31)/87)) if k==4 else bg(7).copy()
        im=lens(im,1.14+.29*t,5-9*t)
        crystals(im,2*f,65,k==5 or f>79,.34+.83*sin(t*pi))
        if k==4:flash(im,f-78,.65)
        if k==5:
            glow(im,(int(2430-2980*t),585),(355,479),'ef3412')
            drift(im,f,'ff9c59',718,260,-7)
        rain=im.copy()
        particles(rain,'rain',f,1400,'8999a7')
        im=mix(im,rain,ease((f-49)/103) if k==4 else 1)
    elif k in (6,7):
        im=lens(bg(7),1.54-.33*t,-8+10*t,221-382*t,93-145*t)
        particles(im,'rain',f,1860,'828095')
        if k==6:
            if f>=40:
                line(im,[(110,975),(int(130+1630*ease((f-40)/56)),int(966-690*ease((f-40)/56)))],'fe4843',5)
                glow(im,(132+1500*ease((f-40)/56),965-638*ease((f-40)/56)),(210,92),'cc1708')
        else:
            for at,d in [(0,1),(54,-1),(112,1)]:arc(im,f,at,'ee1236',d)
    else:
        panes=[]
        for j,ink in enumerate(['ff3146','56ceff','ffe4ac']):
            base=lens(bg([7,3,7][j]),1.52,8*sin(f*.049),(-1)**j*(145-f*2))
            if f<j*20:base[:]=12
            else:
                particles(base,'rain',f,470,'826f86')
                arc(base,f,j*20-5,ink,(-1)**j)
                if f>=65:arc(base,f,72+j*9,ink,(-1)**j)
            panes.append(base)
        im=MangaLayout(tilt=-410).compose(panes)
        for a in (0,20,40,120):flash(im,f-a,.78)
    return im
