"""Timing utilities for the common 60 Hz stage, including the dialogue stem."""
from .storm import *
from .cast import Actor,palette,rgb
from .stage import tex
from scipy.ndimage import gaussian_filter1d
import soundfile as sf
@lru_cache(None)
def levels():
    x,s=sf.read('v4/master/dialogue.wav',dtype='float32')
    assert s==48000
    a=np.sqrt(np.mean(x.reshape(-1,800,2)**2,axis=(1,2)))
    return gaussian_filter1d(np.clip((a-.006)*5.5,0,1.15),1.29)
def lips(frame):
    return float(levels()[int(frame)])
def blink(j,*times):
    return 1.-max([window(j,p-5,p,p+1,p+9) for p in times]+[0.])
def limbs(a,feet=2590.,width=242.,slope=0):
    for s in [-1,1]:
        a.leg(s,[s*width,feet+61,s*slope],0.)
def handto(a,s,p,pole=None):
    v=np.array(p)-a.shoulder(s)
    lift(a,s,v,pole if pole is not None else [s*.54,1.,-.89])
def costume(a,color,flash=0.,impact=0.,power=(.63,.32,0.),pulse=0.,offset=(0.,0.)):
    st=a.finish()
    st.update(accent=color,irisTone=tuple(rgb(palette[st['style']][4])),
        flash=flash,impact=impact,power=power,pulse=pulse,offset=offset)
    return st

class Effects:
    def __init__(self,g):
        self.g=g
        self.program=g.program(vertex_shader=source('atmos.vert'),fragment_shader=source('weather.frag'))
        seed=g.buffer(np.random.default_rng(611).random((16000,4)).astype('f'))
        self.drops=g.vertex_array(self.program,[(seed,'4f /i','seed')])
        self.light=g.program(vertex_shader=source('arc.vert'),fragment_shader=source('arc.frag'))
        self.arc=g.vertex_array(self.light,[])
    def air(self,time,kind,amt,tint,count=8300,push=0.):
        self.g.enable_only(gl.BLEND)
        self.g.blend_func=gl.SRC_ALPHA,gl.ONE
        for k,v in dict(time=time,kind=kind,amt=amt,accent=tint,push=push).items():self.program[k].value=v
        self.drops.render(gl.TRIANGLE_STRIP,vertices=4,instances=count)
        self.g.disable(gl.BLEND)
    def ribbon(self,points,cam,accent,intensity,t):
        self.g.enable_only(gl.BLEND)
        self.g.blend_func=gl.SRC_ALPHA,gl.ONE
        self.light['points'].write(np.array(points,'f').tobytes())
        for k,v in dict(cam=cam,intensity=intensity,tm=t,accent=accent).items():self.light[k].value=v
        self.arc.render(gl.TRIANGLE_STRIP,vertices=80)
        self.g.disable(gl.BLEND)
def proof(scene,start,args,name):
    inst=scene(1280,720)
    for arg in args:
        a=np.frombuffer(inst.frame(int(arg)+start),np.uint8).reshape(720,1280,3)
        cv.imwrite(str(D/'review'/'drafts'/f'{name}{arg}.jpg'),a[:,:,::-1],[1,96])

