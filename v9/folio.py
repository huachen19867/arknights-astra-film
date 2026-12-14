"""Character colour from the local game art. Film space uses Y down and Z toward the lens."""
from pathlib import Path
import cv2 as cv
import numpy as np
from .forms import Forms,R
from .kinetic import ease,bone
from . import body
from v3.stage import tex

assets=Path('refs/local')
key='char_4064_mlynar'
def load(path):
    a=cv.imread(str(path))
    if a is None:raise FileNotFoundError(path)
    return a
def artwork(name=key):
    return assets/name/(name+'--'+name+'_1.png')

def maps(g):
    source=artwork()
    albedo=tex(g,load(source))
    matte=tex(g,load(source.with_name(source.stem+'[alpha].png')))
    atlas=[load(source.parent/f'avg_4064_mlynar_1--{n}$1.png') for n in range(1,12)]
    atlas=tex(g,np.vstack(atlas))
    return albedo,matte,atlas

def surface(m):
    # Sculpt in the coordinate system of the original drawing. The bind pose
    # projects one-to-one at unit scale. Torso, skull, lapels and armour have
    # separate depth profiles; the depth does not come from colour or alpha.
    x,y=np.meshgrid(np.arange(552,1529,3.),np.arange(0,2050,3.))
    bell=lambda cx,cy,rx,ry:np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)
    def dome(cx,cy,rx,ry):
        return np.sqrt(np.maximum(.01,1.-((x-cx)/rx)**2-((y-cy)/ry)**2))
    z=173*dome(1001,641,238,448)+58*bell(981,403,94,153)
    z+=128*bell(841,556,72,207)+82*bell(1216,667,69,230)
    z+=87*bell(1000,1125,217,388)-118*bell(813,1231,118,478)
    z+=61*bell(957,303,83,41)+36*bell(1083,312,67,62)
    face=85+92*bell(1034,170,94,137)
    face+=24*bell(1065,200,9,21)-7*bell(1029,171,17,10)
    face+=33*bell(1009,162,18,84)+39*bell(1101,142,23,69)
    face-=69*bell(960,233,31,56)
    neck=np.clip((308.-y-1.3*np.maximum(0,abs(x-1032)-32))/57,0,1)
    z+=neck*(face-z)
    z+=35*bell(960,425,181,211)
    # UV coordinates are intrinsic to the surface, never inferred from the current screen position.
    points=np.stack([(x-1008)*1.52,(y-170)*1.52,z],-1)
    m.patch(points,np.stack([x/2048.,y/2048.],-1),15,'ffffff',44)

def model(with_paper):
    m=Forms()
    surface(m)
    if with_paper:
        from .cast import broadsheet
        broadsheet(m)
        for s in (-1,1):
            b=16 if s<0 else 22
            m.loft([(-71,23,32,0),(-38,84,80,0),(11,102,101,0),(91,107,108,2),
                 (132,93,96,5),(214,105,97,0),(318,92,85,1),(389,79,81,1),
                 (433,64,62,1)],16 if s<0 else 17,'28262b',b,count=51)
            body.cuff(m,b,396,31,95,92,'3b3330')
            body.cuff(m,b,401,5,96,93,'bc955d',4)
            body.glove(m,b+1,s,'4f3f36' if s<0 else '25232b')
    return m.buffers()

class Reader:
    i=4
    folio=True
    composite='theatre.frag'
    def background(self):
        from v2.cinema import asset
        return asset('inserts2')
    def build(self):return model(True)

def acting(st,j,reprise=False):
    # Bone rotations are offsets from the painted three-quarter pose.
    low=ease(j,180,297)
    up=ease(j,405,487)
    over=ease(j,489,528)
    fold=ease(j,583,687)
    let=ease(j,682,772)
    coil=ease(j,783,927)
    arc=ease(j,929,1012)
    settle=ease(j,1026,1141)
    breath=np.sin(j*.042)
    tilt=-.286-.13*low+.493*up-.075*over-.11*fold-.074*let+.181*coil-.121*arc+.094*settle
    yaw=-.097-.104*low+.28*up-.077*over-.11*fold-.101*let+.23*coil+.095*arc-.11*settle
    roll=.065+.089*low-.24*up+.089*over+.05*fold-.075*let-.17*coil+.27*arc-.079*settle
    rib=-.075-.035*low+.115*up-.08*fold-.09*let+.134*coil+.21*arc-.17*settle
    lift=46.+34*low-79*up+44*fold+131*let-91*coil+68*arc-141*settle
    drift=-51+65*low-13*up-50*fold-94*let+161*coil+138*arc-69*settle
    # Torso responds later than the head. No independent scaling at the collar.
    st.update(artSkull=R(tilt+.009*breath,yaw,roll),
              artChest=R(.64*rib,.52*rib,-.012*breath+.04*let-.118*arc+.066*settle),
              artRoot=(drift,lift+4*breath,38*low+35*let),
              artTime=float(j),exact=False,hasPaper=not reprise)
    if not reprise and j<741:
        # Bind the elbows to the coat mesh. Arm bones use perspective, while
        # the printed garment uses the drawing's orthographic coordinates.
        for s,x,y,z in [(-1,824.,606.,206.),(1,1210.,628.,122.)]:
            b=4 if s<0 else 10
            raw=np.array([(x-1008)*1.52,(y-170)*1.52,z])
            elbow=st['artChest']@(raw-[0,702,0])+[0,702,0]+st['artRoot']
            wrist=st['joints'][b+1,:,3].copy()
            elbow[:2]+=(wrist[:2]-elbow[:2])*.033
            elbow[:2]=np.array(st['camera'][:2])+(elbow[:2]-st['camera'][:2])*(1.-elbow[2]/4800.)
            st['joints'][b]=bone(elbow,wrist,np.array([.94,.06,.33]),436.)
    if reprise:st['camera']=(drift+175,lift+102,1.09)
    elif 160<=j<312:st['camera']=(-178+349*low,617+75*low,.427+.098*low)
    elif 399<=j<598:
        u=ease(j,399,597)
        st['camera']=(106+119*u,224-111*up-23*u,.968+.169*u)
    elif 598<=j<695:st['camera']=(-193-17*fold,707-83*fold,.521+.089*fold)
    elif 695<=j<741:
        p=st['joints'][13,:,3]
        u=ease(j,695,741)
        st['camera']=(p[0]-98+161*u,p[1]-29-58*u,.741+.086*u)
    elif 741<=j<793:st['camera']=(-339+130*let,497-111*let,.487+.095*let)
    elif 793<=j<884:st['camera']=(drift-109+128*coil,lift+154-67*coil,.722+.46*coil)
    elif 884<=j<950:
        v=ease(j,884,949)
        st['camera']=(drift+12+53*v,lift+22-19*v,1.56+.32*v)
    return st
