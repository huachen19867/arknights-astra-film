"""Parametric character meshes. Millimetre-like drawing units, y down, z towards camera."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.spatial.transform import Rotation
from math import sin,cos,pi

def R(x=0,y=0,z=0):
    return Rotation.from_euler('xyz',[x,y,z]).as_matrix()
def unit(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1.e-9)
def curve(rows,t,soft=True):
    rows=np.array(rows,float)
    return (CubicSpline if soft else PchipInterpolator)(np.linspace(0,1,len(rows)),rows)(t)

def rgb(s):
    if isinstance(s,str):return np.array([int(s[i:i+2],16) for i in (0,2,4)])/255.
    return np.array(s)

@lru_cache(None)
def tris(h,w):
    q=np.arange(h*w).reshape(h,w)[:-1,:-1].ravel()
    return (q[:,None]+[0,1,w,1,w+1,w]).ravel()

class Forms:
    def __init__(self):
        self.parts=[]
        self.index=[]
        self.v=0
        self.serial=0
    def patch(self,pos,uv,kind,tone,bone,norm=None,seed=None):
        p=np.asarray(pos)
        h,w,_=p.shape
        if norm is None:
            norm=unit(np.cross(np.gradient(p,axis=1),np.gradient(p,axis=0)))
        a=np.empty((h,w,14),'f')
        a[:,:,:3]=p
        a[:,:,3:6]=norm
        a[:,:,6:8]=uv
        a[:,:,8:11]=rgb(tone)
        a[:,:,11:]=[kind,bone,self.serial if seed is None else seed]
        self.parts.append(a.reshape(-1,14))
        self.index.append(tris(h,w)+self.v)
        self.v+=h*w
        self.serial+=1
    def loft(self,rows,kind,tone,bone=0,count=64,sides=96,power=1.,offset=(0,0,0),rot=None):
        # Horizontal cross sections, y, half-width, front/back radius, depth offset, lateral offset.
        data=np.array(rows,float)
        y=np.linspace(data[0,0],data[-1,0],count)
        z=PchipInterpolator(data[:,0],data[:,1:])(y)
        u=np.linspace(-pi,pi,sides+1)
        ca=np.cos(u)[None,:]
        sa=np.sin(u)[None,:]
        x=z[:,0:1]*sa+(z[:,3:4] if z.shape[1]>3 else 0)
        depth=z[:,1:2]*np.sign(ca)*abs(ca)**power+z[:,2:3]
        if kind==1:
            # Deliberately shallow orbital sockets, a small sculpted nose and underlip.
            bump=lambda xc,yc,sx,sy: np.exp(-((abs(x)-xc)/sx)**2-((y[:,None]-yc)/sy)**2)
            depth+=(16*bump(0,62,16,17)+6*bump(0,35,13,38)-4*bump(91,17,52,30)+4*bump(0,137,53,24))*(ca>0)
        p=np.stack((x,np.broadcast_to(y[:,None],x.shape),depth),-1)
        if rot is not None:p=p@rot.T
        uv=np.stack(np.broadcast_arrays(u[None,:]/pi,np.linspace(0,1,count)[:,None]),-1)
        self.patch(p+offset,uv,kind,tone,bone)
    def oval(self,center,size,kind,tone,bone=0,rot=None,res=24):
        r=np.linspace(-pi/2,pi/2,res)
        sx,sy,sz=size
        self.loft([(sin(a)*sy,max(.01,sx*cos(a)),max(.01,sz*cos(a)),0) for a in r],kind,tone,bone,res,2*res,offset=center,rot=rot)
    def lock(self,rows,kind,tone,bone=1,axis=(0,0,1),steps=48,sides=16,spin=0):
        # Sweep an elliptical section around a 3D spline. Positive z is its face.
        t=np.linspace(0,1,steps)
        p=curve(np.array(rows)[:,:3],t)
        wh=curve(np.array(rows)[:,3:],t,False)
        direction=unit(np.gradient(p,axis=0))
        side=unit(np.cross(direction,np.array(axis)))
        face=unit(np.cross(side,direction))
        angle=np.linspace(-pi,pi,sides+1)[None,:]+t[:,None]*spin
        across=side[:,None,:]*np.sin(angle)[:,:,None]
        facing=face[:,None,:]*np.cos(angle)[:,:,None]
        pts=p[:,None,:]+across*wh[:,0:1,None]+facing*wh[:,1:2,None]
        uv=np.stack(np.broadcast_arrays(np.linspace(-1,1,sides+1)[None,:],t[:,None]),-1)
        self.patch(pts,uv,kind,tone,bone)
    def band(self,left,right,kind,tone,bone=0,steps=22,bulge=0):
        t=np.linspace(0,1,steps)
        u=np.linspace(0,1,11)[None,:,None]
        pos=(1-u)*curve(left,t)[:,None,:]+u*curve(right,t)[:,None,:]
        pos[:,:,2]+=np.sin(u[:,:,0]*pi)*bulge
        uv=np.stack(np.broadcast_arrays(2*u[:,:,0]-1,t[:,None]),-1)
        self.patch(pos,uv,kind,tone,bone)
    def buffers(self):
        return np.concatenate(self.parts).astype('f'),np.concatenate(self.index).astype('u4')

