import os
from pathlib import Path
import cv2
import numpy as np

os.environ.setdefault('NUMBA_CACHE_DIR', str(Path(__file__).parent/'cache'))
from numba import njit

MOODS = dict(rain=(182,211,249), fire=(255,127,114), gold=(255,215,148),
             abyss=(92,190,233), autumn=(253,182,127), jade=(139,244,205),
             cosmos=(175,161,250), storm=(150,172,226), dawn=(255,228,198))


@njit(cache=True,fastmath=True)
def _finish(img, glow, tint, amount, seed, flash):
    height, width = img.shape[:2]
    out = np.empty_like(img)
    state = (seed+1)*2654435761 & 0xffffffff
    gain = .78+.23*tint
    spill = amount*(.45+.55*tint)
    for row in range(height):
        vertical = row/height-.5
        for col in range(width):
            horizontal = col/width-.5
            light = 1.05-.48*(horizontal**2+vertical**2)-.14*vertical+.08*horizontal
            state = (1664525*state+1013904223) & 0xffffffff
            grain = ((state >> 24)-127.5)*.027
            lum = .072*img[row,col,0]+.715*img[row,col,1]+.213*img[row,col,2]
            for channel in range(3):
                value = (.81*img[row,col,channel]+.19*lum)*light
                value *= gain[channel]
                value += (17-6*channel)*max(0.,1-lum/160)+grain
                value += glow[row,col,channel]*spill[channel]
                out[row,col,channel] = min(255,max(0,value+(255-value)*flash))
    return out


def grade_and_finish(img, mood='rain', bloom_tint=None, bloom_amt=.85, grain_seed=0, flash=0.):
    '''Input/output BGR uint8; tint is RGB 0..255.'''
    height, width = img.shape[:2]
    small = cv2.resize(img, (max(1,width//4),max(1,height//4)), interpolation=cv2.INTER_AREA)
    bright = cv2.subtract(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY), 184)
    core = cv2.multiply(small, cv2.cvtColor(bright, cv2.COLOR_GRAY2BGR), scale=1/75)
    if bloom_tint is not None:
        core = cv2.multiply(core, tuple(float(val)/255 for val in bloom_tint[::-1]))
    glow = cv2.addWeighted(cv2.GaussianBlur(core,(0,0),2.2,sigmaY=1.4),.65,
                           cv2.GaussianBlur(core,(0,0),11,sigmaY=5),.72,0)
    return _finish(img,cv2.resize(glow,(width,height)),np.array(MOODS[mood][::-1])/255,
                   float(bloom_amt)*.34,int(grain_seed),float(flash))


def particles(img, frame, kind='rain', count=80, seed=7):
    height,width = img.shape[:2]
    rng = np.random.default_rng(seed)
    for depth in (1,2,4):
        layer = img.copy()
        for start, top, phase in rng.random((count//depth,3)):
            speed = dict(rain=12, snow=1, ash=.65, embers=-1.6, bokeh=.3)[kind]
            drift = -frame*depth*3 if kind=='rain' else 19*np.sin(frame*.04+phase*7)
            pos = int((start*width+drift)%width),int((top*height+frame*speed*depth)%height)
            if kind=='rain':
                cv2.line(layer,pos,(pos[0]-4*depth,pos[1]+16*depth),(238,211,187),1,cv2.LINE_AA)
            else:
                color = dict(snow=(255,250,243),ash=(150,155,160),embers=(95,202,255),bokeh=(255,230,195))[kind]
                cv2.circle(layer,pos,depth*(6 if kind=='bokeh' else 1),color,-1,cv2.LINE_AA)
        if depth==4 or kind=='bokeh':
            layer = cv2.GaussianBlur(layer,(0,0),2 if kind!='bokeh' else 5)
        cv2.addWeighted(layer,.12*depth if kind!='bokeh' else .08,img,1-(.12*depth if kind!='bokeh' else .08),0,img)
    return img


def beams(img, frame, color=(255,232,204)):
    height,width = img.shape[:2]
    rows,cols = np.mgrid[:90,:160]
    phase = cols+rows*.62+3*np.sin(frame*.025)
    mask = np.maximum(0,np.cos(phase*.14))**5*(1-rows/90)*.22
    return cv2.add(img,cv2.resize((mask[:,:,None]*color).astype('uint8'),(width,height)))


def impact(frame, width=1920, height=1080, seed=17):
    phase = frame%4
    rng = np.random.default_rng(seed+phase)
    out = np.full((height,width,3),255*(phase%2),np.uint8)
    center = np.array([width*.5,height*.5])
    for angle in rng.uniform(0,2*np.pi,155):
        axis = np.array([np.cos(angle),np.sin(angle)])*width
        edge = axis[::-1]*[-1,1]*rng.uniform(.001,.04)
        base = center+axis*rng.uniform(.02,.16)*(1+phase*.38)
        cv2.fillConvexPoly(out,np.int32([base,center+axis+edge,center+axis-edge]),(255*(1-phase%2),)*3)
    return out
