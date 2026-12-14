"""Anatomical rig for action scenes. Y down, actor faces +Z, floor y = 2770.
CMU 02_03 drives the running cycle. Keep ankle/toe/hip contacts separate from camera motion.
"""
import numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
from math import sin, cos, atan2, pi
from functools import lru_cache
from .forms import R,unit
from .motion import sample

floor=2770.
thigh,calf=752.,730.
upper,lower=479.,436.
axis=np.eye(3)
def ease(t,a,b):
    q=min(1.,max(0.,(t-a)/(b-a)))
    return q*q*(3-2*q)
def blend(a,b,t):
    return (1.-t)*np.asarray(a)+t*np.asarray(b)
def bone(a,b,normal,length):
    # Translate and align a y-axis bone. A separate pole vector sets twist.
    y=unit(b-a)
    z=unit(np.cross(normal,y))
    x=unit(np.cross(y,z))
    return np.column_stack([x,(b-a)/length,z,a])
def link(a,b,hint,ab,bc):
    ray=b-a
    length=np.clip(np.linalg.norm(ray),abs(ab-bc)+1,ab+bc-.15)
    y=unit(ray)
    z=unit(hint-y*np.dot(y,hint))
    k=(length**2+ab**2-bc**2)/(2*length)
    return a+y*k+z*np.sqrt(max(.01,ab**2-k*k))
@lru_cache(None)
def track():
    data,rot=sample(3)
    # Remove gradual drift in the capture floor over the short take.
    n=len(data['root'])
    times=np.arange(n)
    return {k:CubicSpline(times,v) for k,v in data.items()}
def phase(j):
    return float(clock(np.clip(j,180,328)))
clock=PchipInterpolator([180,203,235,268,290,328],[3.,27.,59.,98.,116.,165.])
contacts=[('r',12.,39.,-25.72),('l',58.,81.,-9.06),('r',105.,128.,10.05),('l',151.,177.,28.8)]
def rootZ(u):return track()['root'](u)[2]*96.
def runleg(u,s):
    side='l' if s>0 else 'r'
    data=track()
    hip=data['root'](u)
    ankle=data[side+'tibia'](u)
    toe=data[side+'toes'](u)
    lift=min(ankle[1]-1.08,toe[1]-.004*u)
    raw=np.arctan2(ankle[1]-toe[1],toe[2]-ankle[2])
    pitch=np.clip(raw-.299,-.31,1.42)
    reach=R(-pitch,0,0)@np.array([0.,119.,268.])
    heel=R(-pitch,0,0)@np.array([0.,119.,-76.])
    motion=ankle[2]*96.
    # At foot plant, lock a point on the sole to the world, then roll the heel.
    for name,start,end,anchor in contacts:
        if side!=name:continue
        contact=ease(u,start-8,start)*(1.-ease(u,end,end+9))
        motion=float(blend(motion,anchor*96.-(reach[2] if pitch>=0 else heel[2]+344.),contact))
        lift*=1.-contact
    pt=np.array([s*118.+(ankle[0]-hip[0])*37.,floor-max(reach[1],heel[1])-max(lift,0.)*105.,
                   motion-hip[2]*96.])
    return pt,float(pitch)
def runarm(u,s):
    key='l' if s>0 else 'r'
    data=track()
    a,b,c=[data[key+i](u) for i in ('clavicle','humerus','wrist')]
    direction=np.array([1.,-1.,1.])
    # Enlarge the swing from an easy jog, and give the upper body a forward drive.
    e=unit((b-a)*direction*np.array([1.,1.,1.4]))
    d=unit((c-b)*direction)
    return e*upper,d*lower
def affine(r,p):return np.column_stack((r,p))
class Body:
    def __init__(self,j,hip,heading,tilt,twist,face,camera,wind,expr,jaw,style=2):
        self.hip=np.array(hip,float)
        self.j=j
        self.view=R(0,heading,0)
        self.spine=self.view@R(-tilt,twist,0.)
        self.head=R(*face)
        self.heart=self.hip+self.spine@[0.,-579.,0.]
        pivot=np.array([0.,155.,-11.])
        self.center=self.heart+self.spine@(pivot-[0,593,0])-self.head@pivot
        self.bones=np.zeros((15,3,4),'f')
        self.feet={}
        self.hands={}
        self.bones[12]=affine(self.view,self.hip)
        self.uniforms=dict(t=j/60,wind=wind,skull=self.head,spine=self.spine,
             cranial=self.center,body=self.heart-[0,593,0],style=style,camera=camera,
             expression=expr,acting=jaw)
    def leg(self,s,ankle,pitch):
        off=0 if s<0 else 6
        a=self.hip+self.view@[s*144.,16.,0.]
        c=self.view@ankle+np.array([self.hip[0],0.,self.hip[2]])
        b=link(a,c,self.view@[s*.09,0.,1.],thigh,calf)
        self.bones[off]=bone(a,b,self.view[:,0],thigh)
        self.bones[off+1]=bone(b,c,self.view[:,0],calf)
        self.bones[off+2]=affine(self.view@R(-pitch),c)
        self.feet[s]=c
    def shoulder(self,s):
        return self.heart+self.spine@[s*328.,-168.,0.]
    def arm(self,s,elbow,hand,spread=0.):
        off=3 if s<0 else 9
        a=self.shoulder(s)
        b,c=elbow,hand
        self.bones[off]=bone(a,b,self.view[:,0],upper)
        self.bones[off+1]=bone(b,c,self.view[:,0],lower)
        fist=bone(b,c,self.view[:,0],max(1.,np.linalg.norm(c-b)))[:,:3]
        self.bones[off+2]=affine(fist@R(0,spread,0),c)
        self.hands[s]=c
    def target(self,s,hand,elbowDir):
        a=self.shoulder(s)
        b=link(a,hand,elbowDir,upper,lower)
        self.arm(s,b,hand)
    def finish(self):
        self.uniforms['joints']=self.bones
        return self.uniforms
def jog(j,cam=None):
    u=phase(j)
    data=track()
    h=data['root'](u)
    hipY=floor-1560.-(h[1]-17.-u*.0054)*97.
    heading=1.32-.31*ease(j,217,322)
    tilt=.41+.08*cos(u*.134)
    twist=.29*sin((u-17.)*.065)
    actor=Body(j,(0.,hipY,0.),heading,tilt,twist,(-.12+.036*cos(.14*u),heading-.21,-.095),
        cam or (275.,1230.,.251),1.14,(1.22,-.19,.88,-.45),(.11,-.25))
    for side in (-1,1):
        actor.leg(side,*runleg(u,side))
        a=actor.shoulder(side)
        e,d=runarm(u,side)
        b=a+actor.view@e
        c=b+actor.view@d
        actor.arm(side,b,c)
    return actor
if __name__=='__main__':
    for name,start,end,_ in contacts:
        s=1 if name=='l' else -1
        pos=[]
        for u in np.linspace(start,min(172,end),25):
            p,r=runleg(u,s)
            pos.append(p+R(-r)@[0.,119.,268. if r>=0 else -76.]+[0,0,rootZ(u)+(344 if r<0 else 0)])
        print(name,start,'toe z span',np.ptp(pos,axis=0)[2],'Y',np.min(pos,axis=0)[1],np.max(pos,axis=0)[1])
    rows=np.array([np.linalg.norm(jog(j).bones[:12,:,1],axis=-1) for j in range(180,329)])
    print('max leg lengths',rows[:,[0,1,6,7]].max(axis=0))


