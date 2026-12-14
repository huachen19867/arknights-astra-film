"""An irrigation wave travels over cracked earth before the grain ripens."""
from functools import cache
import cv2 as cv
import numpy as np
from scipy.spatial import cKDTree
from eng.camera import ease,rng
from eng.draw import line,ribbon
from eng.palette import color
from .spillway import X,Y,land,noise,blend,render
from eng import W,H

@cache
def layers():
    r=rng(741)
    im,field,grain=land()
    h=563
    y,x=Y[h:]-h,X[h:]
    d=x-1390+1.69*y
    soil=(np.abs(d)>10+y*np.where(d>0,1.014,.852))
    # Perspective compresses polygon edges at the far end of the field.
    brush=noise(r,69,101)[h:]+.46*noise(r,335,280)[h:]
    scale=1/(.47+y*.0021)
    u=(x-1390)*scale+brush*2.2
    v=725*np.log(.47+y*.0021)+brush*1.7
    sites=r.uniform((-3320,-680),(1470,460),(3470,2))
    distances,ids=cKDTree(sites).query(np.dstack((u,v)),2)
    edge=(distances[:,:,1]-distances[:,:,0])/scale
    tone=r.uniform(-.18,.17,len(sites))[ids[:,:,0]]
    soil_rgb=blend(color('624835'),color('caa371'),.54+tone+.068*brush+.047*grain[h:])
    soil_rgb=blend(soil_rgb,color('291f1d'),np.clip(1-edge*.34,0,1)**1.4)
    soil_rgb=blend(soil_rgb,color('fcde99'),.25*np.exp(-((edge-3.6)/1.2)**2))
    soil_rgb=blend(soil_rgb,color('ccb992'),np.exp(-y/80)*.86)
    green=cv.transform(im[h:],np.float32([[.6,.19,.06],[.03,.99,.03],[.03,.34,.23]]))
    alpha=np.float32(soil)*np.clip((y-4)/15,0,1)
    # Single contact point shared with the last five gold strands of S18.
    distance=np.hypot(x-780,(y-205)*2.4)+brush*10+noise(r,16,8)[h:]*26
    return soil_rgb,green,alpha,distance

def onset(im,f):
    if f>=143:return im
    dry,young,mask,dist=layers()
    area=im[563:]
    water=dist-max(0,f-5)*19
    ripe=dist-max(0,f-53)*18
    m=np.clip((water+32)/67,0,1)
    a=np.clip((ripe+62)/119,0,1)
    fresh=blend(young,dry,m)
    fresh=blend(fresh,color('91ffd7'),.64*np.exp(-((water+56)/27)**2))
    fresh=blend(fresh,color('fff1a2'),.62*np.exp(-((ripe+5)/31)**2))
    area[:]=blend(area,fresh,mask*a)
    return im

def threads(im,f):
    # f=0 is the contact. The wind carries the strands on to the right.
    q=ease((f+49)/54)
    s=np.linspace(-1,1,310)
    for j in range(5):
        x=643+1360*s+max(f,0)*11
        y=(1-q)*(501+np.sin(s*4+f*.037)*117+j*21)+q*(770-496*s*s+j*3)
        y+=max(0,f)*(-3.4+1.75*j)
        w=(2+3*np.cos(s*3)**2)*(1-ease((f-7)/37))
        if f<44:ribbon(im,np.c_[x,y],w,'ffe3a1')
    return im

@cache
def initial():
    return render(0,ground=onset)

def field_frame(f):
    im=render(f,ground=onset)
    if f<44:threads(im,f)
    return im
