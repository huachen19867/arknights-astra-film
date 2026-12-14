import sys, os
from functools import lru_cache
from math import sin, cos, pi
import numpy as np
import cv2
from cast import OperatorHead, OperatorFig, ink, fig_pose, fx_act, fx_break, sumi, manga, cam
from props import Pen, prop, ellipse
from timeline import ROOT, speech_envelope
from satsuei import grade_and_finish, beams, particles

BASE = ROOT/'v12'
sys.path.append(str(ROOT/'v11'))
previous = os.getcwd()
import unshone_glory as old
os.chdir(previous)
os.environ['NUMBA_CACHE_DIR'] = str(BASE/'cache')
V = np.array
gold, white, blue, red, black = '#ffc45c','#fff9e8','#52ddff','#ff183c','#09091a'


@lru_cache(None)
def avenue():
    path = BASE/'cache/avenue.npy'
    if not path.exists():
        bake(path,5,0,.78,2.85,0)
    return np.load(path,mmap_mode='r')


old.plate = avenue


def bake(path,seed,offset,height,target,damage):
    view = cam.Camera3D((offset,-5,height),(0,5,target),focal=1220.)
    scene = old.fig_street.street(view,seed=seed,lit=.09,damage=damage,stripes=False,side_fire=0)
    np.save(path,np.clip(scene[:,:,::-1]*[240,206,165],0,255).astype('uint8'))


shots = {0:(18,-.6,.52,3.5,1),120:(18,0,1,4,1),200:(18,.6,1,3,1),
         320:(9,-1,1.4,3,0),410:(9,1,.62,4.3,0),580:(9,0,1,3,1),
         1060:(5,0,.8,7,0),1160:(5,0,.78,2.85,0),1280:(27,.4,1.4,2,0)}


@lru_cache(None)
def plate(start):
    path = BASE/f'cache/shot_{start:04}.npy'
    if not path.exists():
        bake(path,*shots[start])
    return np.load(path,mmap_mode='r')


def unit(value):
    return max(0,min(1,value))


def stage(frame,kind='city',zoom=1.2):
    cel = ink.Cel(ss=1)
    data = old.pixels(cel)
    matrix = cv2.getRotationMatrix2D((960,540),3*sin(frame*.039),zoom+.04*sin(frame*.052))
    matrix[:,2] += [90*sin(frame*.026),48*cos(frame*.034)]
    source = old.city(True) if kind=='neon' else plate(max(start for start in shots if start<=frame))
    data[:,:,:3] = cv2.warpAffine(source,matrix,(1920,1080),borderMode=cv2.BORDER_REFLECT)
    data[:,:,3] = 255
    return cel


def finish(cel,frame,mood='rain',weather='rain',flash=0):
    image = old.pixels(cel)[:,:,:3].copy()
    if weather:
        particles(image,frame,weather,260)
    return grade_and_finish(image,mood,grain_seed=frame,flash=flash)


def arc(cel,frame,center,angle,color,width=95):
    axis = V([cos(angle),sin(angle)])
    normal = V([-axis[1],axis[0]])
    along = np.linspace(-1540,1540,60)[:,None]
    path = V(center)+axis*along+normal*.00015*along**2
    for idx,offset in enumerate(sumi.brush_hairs(width,seed=48,n=33)['B']):
        cel.line(path[idx%9:59-idx%7]+normal*(offset*width*1.6+5*sin(idx+frame)),2+idx%8,color,seed=idx,tremor=3)
    for weight,tone,alpha in [(2,color,.17),(.76,color,1),(.23,white,1)]:
        cel.line(path,width*weight,tone,alpha=alpha,taper=(.01,.02))


def actor(cel,name,frame,center,size,**kwargs):
    voice = {'chen':(460,490),'nearl2':(1119,1190)}.get(name,(0,0))
    mouth = speech_envelope()[frame] if voice[0]<=frame<voice[1] else 0
    OperatorFig(name).draw(cel,frame,center,size,open=mouth,**kwargs)
