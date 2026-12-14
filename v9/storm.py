"""Lungmen, act 2. All times below are local frames. The effects sample the same
world-space trajectories as the animated skeleton, before camera projection."""
import sys
import moderngl as gl
from .kinetic import *
from .stage import Stage,D,source,cv
from . import chen,amiya
from .forms import Forms

class Rabbit:
    background=staticmethod(chen.background)
    composite=chen.composite
    @staticmethod
    def build():return amiya.build(True)
def window(j,a,b,c,d):return ease(j,a,b)*(1.-ease(j,c,d))
def project(p,cam):
    return (p[:2]-cam[:2])*cam[2]/(1-p[2]/4800.)/[1672,940.5]+.5

def lift(actor,s,vector,bend):
    a=actor.shoulder(s)
    target=a+unit(vector)*min(911.,np.linalg.norm(vector))
    actor.target(s,target,np.array(bend,float))

def stepin(j):
    land=ease(j,0,33)
    coil=ease(j,29,67)
    up=ease(j,86,134)
    dive=ease(j,128,184)
    h=.53+.34*up+.24*dive
    blink=1-window(j,110,114,115,122)
    yaw=.92-.73*up+.46*dive
    x=-442+318*land+100*coil+396*dive
    pitch=-.35+.32*up-.19*dive
    actor=Body(j,(x,1280+314*coil-59*up-226*dive,0),h,
        .22+.39*coil-.36*up+.36*dive,-.3+.54*up-.64*dive,(pitch,yaw,.11-.29*up+.12*dive),
        (-98,2501,.98),.17+.65*up+.3*dive,(-.84+1.99*ease(j,87,101),.25-.81*up,(.78+.21*up)*blink,-.48),(.02+.27*window(j,102,116,121,136),-.38))
    for s in [-1,1]:
        if s<0:
            p=np.array([142.-420.*(1-land),floor-119.-554.*(1-land),224.])
            angle=-.24*(1.-land)+.73*dive
        else:
            p=np.array([-528.,floor-119.-212*dive,-276.])
            angle=.13+.83*dive
        pt=actor.view.T@(p-[x,0,0])
        pt[1]=floor-max((R(-angle)@[0,119,268])[1],(R(-angle)@[0,119,-76])[1])-(554.*(1-land) if s<0 else 212*dive)
        actor.leg(s,pt,angle)
        lift(actor,s,actor.view@[s*(97+165*dive),634-290*dive,271+324*dive*s],actor.view@[s*.6,1.,-1.])
    if j>=80:actor.uniforms.update(camera=(actor.center[0]+189-122*up,actor.center[1]+64+.22*(j-112),.807+.42*up-.33*dive))
    return actor

def strike(j,sister=False):
    start=635 if sister else 375
    q=j-start
    windup=ease(q,-54,13)
    whip=ease(q,10,47)
    settle=ease(q,46,108)
    relay=ease(q,90,149)
    before=ease(q,-113,-25)
    sign=-1 if sister else 1
    yaw=sign*(.69-.87*windup+1.18*whip-.58*settle-.68*relay)
    yawHead=sign*(.63-.44*windup+.49*whip-.39*settle-.89*relay)
    tilt=.16+.32*windup-.35*whip+.34*settle-.25*relay
    roll=sign*(-.13-.21*windup+.55*whip-.31*settle+.22*relay)
    pitch=-.25+.23*before-.23*windup+.38*whip-.33*settle+.31*relay
    draw=window(q,-28,-16,-14,2)
    blink=1-window(q,4,9,10,17)-.94*window(q,77,81,82,90)
    if sister:
        draw=.42*window(q,-63,-39,-26,-19)+.67*window(q,14,24,31,46)
        yawHead+=1.05*(1-ease(q,-106,-52))
        pitch+=.31*(1-ease(q,-105,-39))
        # Amiya rises into the arc while Ch'en drives across it.
        pitch+=.21*whip-.19*settle
        tilt-=.17*whip-.11*settle
        roll+=.21*windup-.12*whip
        yaw+=.27*windup-.16*whip
        yawHead+=.21*whip
    actor=Body(j,(sign*(-341+686*whip-174*relay),1745+101*windup-146*whip+164*settle-93*relay,0),
        yaw,tilt,sign*(-.57*windup+1.07*whip-.49*settle-.42*relay),(pitch,yawHead,roll),
        (0,760,.36),sign*(.59+.77*whip-.53*settle+.44*relay),
        (sign*(.99-.61*windup+.74*whip-1.89*relay),-.28+.72*settle-.94*relay,blink*(.95-.21*windup+.19*draw),-.69),(.06+draw*1.15,-.4+.68*draw),3 if sister else 2)
    for s in [-1,1]:
        sg=s*sign
        toe=sign*(712*sg-actor.hip[0]*sign)
        pt=actor.view.T@[toe,2651.,73.*sg]
        if sg==1:pt[1]-=329*(1.-ease(q,13,42))
        actor.leg(s,pt,.19*(1.-whip))
        if sg<0:
            v=np.array([-561.-231*windup+1616*whip-523*settle-1054*relay,
                129.-538*windup+582*whip+378*settle-1310*relay,
                424.+349*sin(whip*pi)-267*settle+345*relay])
            if sister:
                v=blend(np.array([-627.,-592.,316.]),[-293.,471.,416.],ease(q,-95,3))
                v=blend(v,[741.,-114.,365.],ease(q,7,43))
                v=blend(v,[2.,-811.,316.],ease(q,43,87))
                v=blend(v,[-634.,61.,577.],ease(q,94,151))
            v[0]*=sign
            lift(actor,s,v,[s,1.,-.83])
        else:
            v=[sign*(590.-1051*whip+914*settle),389-169*windup+224*settle,475.-707*whip+453*settle]
            if sister:v=blend([186.,76.,499.],[-331.,288.,433.],whip)
            lift(actor,s,v,[s,1.,-.95])
    if q<0:
        actor.uniforms['camera']=(actor.center[0]+sign*(74+66*windup),actor.center[1]+42,.844+.46*windup)
        if sister:
            actor.uniforms['camera']=(actor.center[0]+117-165*before,actor.center[1]+103-207*before,.604+.387*before)
    else:
        actor.uniforms['camera']=(sign*(-229+416*whip-326*relay),901+224*whip-331*relay,.389-.114*whip+.17*settle-.086*relay)
    return actor

def position(j):
    if j<180:return stepin(j)
    if j<328:
        actor=jog(j)
        actor.uniforms['camera']=(517-612*ease(j,179,324),1399-316*ease(j,203,314),.217+.089*ease(j,219,310))
        if 236<=j<281:
            u=ease(j,236,281)
            actor.uniforms['camera']=(223.-318*u,2183+169*u,.459-.063*u)
        elif j>=281:
            u=ease(j,281,328)
            actor.uniforms['camera']=(319-529*u,898-456*u,.314+.178*u)
        return actor
    return strike(j,j>=525)

@lru_cache(900)
def tip(j,sister):
    a=strike(j,sister)
    s=1 if sister else -1
    v=a.hands[s]
    return v+unit(v-a.shoulder(s))*344.
def contact(j,actor):
    travel=0.
    info=[0,0,0,0]
    if 30<=j<80:info=[206.,260.,(j-30)/60.,1-ease(j,49,76)]
    if 180<=j<328:
        u=phase(j)
        travel=rootZ(u)
        for name,start,end,anchor in contacts:
            if u<start:continue
            sign=1 if name=='l' else -1
            p,_=runleg(start,sign)
            p[2]+=rootZ(start)-travel+92.
            world=actor.view@p
            info=[world[0],world[2],(u-start)/65.,1.-ease(u,start+13,start+38)]
    return travel,info
def focus(j,a):
    if j<328:
        scale=window(j,103,127,139,175)
        return np.array([.61,.56,scale*.55])
    sister=j>=525
    q=j-(635 if sister else 375)
    s=1 if sister else -1
    p=project(tip(j,sister),a.uniforms['camera'])
    if q<0 and not sister:p=np.array([.96-.007*(q+47),.61])
    if sister and q<0:p=blend([-0.12,.25],p,ease(q,-110,-68))
    if 476<j<525:p=blend(p,[1.3,.08],ease(j,476,525))
    return np.array([*p,.28+.65*window(q,-32,15,53,77)+.48*ease(q,79,137)])

class Storm:
    def __init__(self,w=1920,h=1080):
        from .performance import Acrobat
        self.a=Stage(w,h,Acrobat(2))
        self.g=g=self.a.g
        self.b=Stage(w,h,Acrobat(3),g)
        self.size=w,h
        self.spray=g.program(vertex_shader=source('spray.vert'),fragment_shader=source('weather.frag'))
        seed=g.buffer(np.random.default_rng(200).uniform(0.,1.,(14500,4)).astype('f'))
        self.drops=g.vertex_array(self.spray,[(seed,'4f /i','seed')])
        self.light=g.program(vertex_shader=source('arc.vert'),fragment_shader=source('arc.frag'))
        self.arc=g.vertex_array(self.light,[])
        self.split=g.program(vertex_shader="""#version 330
        out vec2 uv;
        void main(){uv=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(uv*2.-1.,0.,1.);}""",fragment_shader=source('split.frag'))
        self.end=g.vertex_array(self.split,[])
        self.layers=[g.texture((w,h),3) for _ in range(2)]
        self.a.final,self.b.final=[g.framebuffer([x]) for x in self.layers]
        self.final=g.simple_framebuffer((w,h))
        self.split['red'].value=0
        self.split['blue'].value=1
    def draw(self,j,sister,reprise=False):
        a=position(j)
        if reprise:
            x,y,z=a.uniforms['camera']
            u=ease(j,375,457)
            a.uniforms['camera']=(x*.72+120,y-167+201*u,z*(1.49-.48*u))
        cam=a.uniforms['camera']
        stage=self.b if sister else self.a
        travel,splash=contact(j,a)
        glow=focus(j,a)
        flash=glow[2]
        accent=(.031,.601,1.) if sister else (1.,.053,.037)
        st=a.finish()
        st.update(flash=flash,splash=splash,travel=travel,power=glow,angle=atan2(a.view[0,2],a.view[0,0]))
        from .performance import driven
        st=driven(st,3 if sister else 2,j,accent)
        cam=st['camera']
        stage.render(j/60,state=st,read=False)
        g=self.g
        g.enable(gl.BLEND)
        g.blend_func=gl.SRC_ALPHA,gl.ONE
        for k,v in dict(splash=splash,travel=travel,camera=cam,time=j/60,flash=flash,accent=accent).items():
            self.spray[k].value=v
        self.drops.render(gl.TRIANGLE_STRIP,vertices=4,instances=14500)
        if j>=375:
            q=j-(635 if sister else 375)
            intensity=window(q,-5,21,51,87)+.7*window(q,86,127,140,161)
            if intensity>0:
                path=[]
                for u in np.linspace(0,1,40):
                    v=tip(round(j-31*u,2),sister).copy()
                    v[0]-=(-1 if sister else 1)*(1118.*u**1.5)
                    v[1]-=726*sin(pi*u)+123*u
                    path.append(v)
                eye=project(st['cranial']+st['skull']@[0,23,184],cam)*self.size
                self.light['faceCenter'].value=(*eye,cam[2]*self.size[0]*.157)
                self.light['points'].write(np.array(path,'f').tobytes())
                for k,v in dict(cam=cam,intensity=intensity,tm=j/60,accent=accent).items():self.light[k].value=v
                self.arc.render(gl.TRIANGLE_STRIP,vertices=80)
        g.disable(gl.BLEND)
    def frame(self,frame):
        j=frame-800
        if j<525:self.draw(j,False)
        else:
            self.draw(j,True)
            if j>=635:self.draw(375+(j-635)*.904,False,True)
        if j<635:return (self.a if j<525 else self.b).final.read(components=3)
        self.final.use()
        for i,b in enumerate(self.layers):b.use(i)
        self.split['f'].value=j
        self.end.render(gl.TRIANGLE_STRIP,vertices=4)
        return self.final.read(components=3)
if __name__=='__main__':
    app=Storm(1280,720)
    for arg in sys.argv[1:]:
        a=np.frombuffer(app.frame(int(arg)+800),np.uint8).reshape(720,1280,3)
        cv.imwrite(str(D/'review'/'drafts'/f'rain{arg}.jpg'),a[:,:,::-1],[1,97])
