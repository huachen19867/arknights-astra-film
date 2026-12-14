"""Skin selected meshes from the action rig together with the painted costume."""
import numpy as np
from .company import Character,bind
from .kinetic import ease,R
from .forms import Forms
from math import sin,cos

def combine(base,extra,bones):
    pts,cells=base
    a,b=extra
    tris=b.reshape(-1,3)
    chosen=np.isin(a[tris[:,0],12],bones)
    return np.vstack([pts,a]),np.r_[cells,tris[chosen].ravel()+np.uint32(len(pts))]
class Cellist(Character):
    def build(self):
        from .music import instrument
        from .cast import tailoring
        m=Forms()
        tailoring(m,8)
        instrument(m)
        return combine(super().build(),m.buffers(),[15,16,17,21,22,23,25,26,*range(33,42)])
def play(st,j):
    from .music import bow_curve
    from .play import blink
    v=float(bow_curve(j))
    delay=float(bow_curve(max(0,j-12)))
    lift=ease(j,222,338)
    return_to_bow=ease(j,307,398)
    lean=ease(j,127,211)
    # Upper body follows the ironed-in shoulder line. The bow is still in
    # world space so the left fingertips and the string crossings stay coupled.
    left,right=st['joints'][[3,9],:,3]
    mid=.5*(left+right)
    root=mid+[-3.-42*delay,-351.+21*v+46*lean-54*lift,-79.]
    st['wind']=.16+.14*v+.43*lift
    if j<96:cam=st['camera']
    elif j<152:
        p=st['joints'][11,:,3]
        cam=(p[0]-67+97*ease(j,96,151),p[1]+66,1.06)
    elif j<204:cam=(root[0]+151,root[1]+521-311*lean,.58+.207*lean)
    elif j<305:cam=(root[0]+107+119*lift,root[1]+48-86*lift,.88+.263*lift)
    elif j<352:cam=(root[0]+188,root[1]+429+66*return_to_bow,.594-.046*return_to_bow)
    else:
        # Match the bow's departing hair to the gold of the grain.
        c=ease(j,352,400)
        cam=(-79+176*c,1368+93*c,1.24+.49*c)
    shut=max(1.-blink(j,33,269),ease(j,83,146)*(1.-ease(j,251,294)))
    return bind(st,8,50+j,(-.208+.077*v-.104*lean+.39*lift,.117+.137*delay-.209*lift,.116*delay-.098*lift),
        (.034*v,.068*delay,.051*v),root,cam,(shut,0.,0.))
def rice(st,j):
    from .play import blink,window
    u=ease(j,31,153)
    dip=window(j,129,191,218,282)
    wind=ease(j,215,319)
    wide=ease(j,325,396)
    root=(-366+369*u+139*wind,264+186*dip-238*wind+18*sin(.041*j),0.)
    tilt=-.074-.164*dip+.19*wind-.131*wide
    st['wind']=.13+.17*sin(.031*j)+.58*wind
    if j<245:cam=(124+170*dip,732+156*dip,.478-.093*dip)
    elif j<339:cam=(206-245*wind,root[1]+97-61*wind,.788+.226*wind)
    else:cam=(26,788+324*wide,.334-.109*wide)
    return bind(st,9,j,(tilt,.138-.265*wind,.059+.072*dip-.133*wind),
        (.082*dip,.117-.166*wind,-.092*dip+.041*wind),root,cam,(1.-blink(j,195,334),0.,0.))

class Acrobat(Character):
    def __init__(self,i):
        super().__init__(i,'terrain0' if i==6 else 'inserts1')
        if i in (2,3):self.composite='rain.frag'
    def build(self):
        from . import body
        from .cast import tailoring,dress
        m=Forms()
        if self.i==6:
            tailoring(m,6)
        else:body.outfit(m,'chen' if self.i==2 else 'amiya')
        # The coat overlaps the trouser waistband under compression.
        if self.i in (3,6):
            for n in range(18):
                def panel(v):
                    a=(n+v)*np.pi/9
                    return [(sin(a)*x,y,cos(a)*z) for x,y,z in [(264,-183,219),(326,55,269),(398,245+20*cos(a*3),306)]]
                m.band(panel(0),panel(1),6,'1b293d' if self.i==3 else '282431',24,bulge=12)
        # Under the jacket, the yoke follows the thorax, including when arms go behind it.
        m.loft([(168,56,31,-70),(234,181,77,-61),(308,249,121,-59),
                (416,237,114,-67),(837,184,98,-51),(983,201,103,-24)],
                6,'1c223c' if self.i==2 else '1a293d',47,count=47,offset=(-27,0,0))
        if self.i==2:
            m.lock([(-24,114,-33,54,30),(-63,166,-46,95,62),(-138,231,-37,104,72),(-233,319,-33,89,74),(-248,394,-31,58,61)],6,'1c2035',47)
            for q in range(7):
                m.lock([(-42,-85,-147,26,16),(-87-22*q,84,-158,42,27),(-172-31*q,149,-186,39,26),(-212-41*q,367,-165,.2,.4)],3,'272138',46,steps=31,sides=10)
        if self.i in (2,6):
            rng=np.random.default_rng(379+self.i)
            for k in range(26):
                chen=self.i==2
                v=(k-13.)/13
                x=-35. if chen else 133*v
                end=(-542+174*v if chen else -288+368*v)+rng.normal()*67.
                y=(638 if chen else 1210)+223*v+rng.normal()*91
                r=rng.uniform(7,31)
                colors=['25213a','191b32','302846','2c2440'] if chen else ['19283b','26334d','283756','353854']
                m.lock([(x,-105,-83,r*.86,16),(x-49+51*v,76,-114,r*1.48,26),
                    (.63*end,367+73*v,-176,r*1.54,21),(end+61,y*.81,-199-76*v,r*.86,12),
                    (end,y,-242,.1,.1)],3,colors[k%4],46,steps=41,sides=9)
        data,ids=m.buffers()
        b=data[:,12].astype(int)
        size=np.where(np.isin(b,[15,16,17,21,22,23]),.756,np.where(b==24,.89,np.where(b<25,.914,1.)))
        data[:,0]*=size
        data[:,2]*=size
        pts,tri=super().build()
        pts[:,:3]*=1.115
        return combine((pts,tri),(data,ids),[*range(12,25),*range(33,42),46,47])
def driven(st,i,j,accent):
    from scipy.spatial.transform import Rotation
    from .kinetic import bone
    from .play import blink
    bones=st['joints'].copy()
    hip=bones[12,:,3]
    rx,ry,rz=Rotation.from_matrix(st['skull']).as_euler('xyz')
    # Sample the thorax from the current motion track. Upper arms and legs keep
    # the motion-captured elbows and contact positions in world coordinates.
    tilt,yaw,roll=Rotation.from_matrix(st['spine']).as_euler('xyz')
    pivot=np.array((0.,690.,0.))
    sec=(j>179 and j<328 and i==2)
    if sec:roll=-.294+.04*sin(j*.185)
    if i==6:roll+=.154*sin(.023*j)
    chest=(.32*tilt,.24*yaw,.62*roll-.051*ry)
    if i==2 and j>=328:chest=(.33*tilt,.33*yaw,.37*rz-.137*ry)
    body=R(*chest)
    # x / y of hips, measured relative to the eye centres in scene units.
    base,span,height={2:((-79.,974.,0.),233,263.),3:((0.,914.,0.),212,235.),6:((-64.,992.,0.),229,274.)}[i]
    base=np.asarray(base)*1.115
    root=hip-body@(base-pivot)-pivot
    root[2]=-44.
    camera=list(st['camera'])
    if (i==2 and (80<=j<180 or 328<=j<375)) or (i==3 and j<635) or (i==6 and j<97):
        camera[0]=root[0]+np.clip(camera[0]-st['cranial'][0],-238,240)
        camera[1]=root[1]+np.clip(camera[1]-st['cranial'][1],-26,146)
    if i==2 and 180<=j<236:camera[0]=np.interp(j,[180,236],[338,37])
    if i==2 and 281<=j<328:camera[1]+=122
    if i==6 and j>=310:camera[1]=max(root[1]+242,camera[1])
    for side,k in [(-1,3),(1,9)]:
        p=body@(np.array([side*span*.915+base[0]*.43,height*1.17,24.])-pivot)+pivot+root
        p[:2]=np.array(camera[:2])+(p[:2]-camera[:2])*(1.-p[2]/4800.)
        elbow=bones[k+1,:,3]
        bones[k]=bone(p,elbow,bones[k,:,0],479.)
    from .play import lips
    st.update(joints=bones,accent=accent,athletic=True,song=min(1.,lips(800+int(j))*.66+.49*st['acting'][0]) if i==2 else 0.)
    pose=(.74*rx,.263*ry,.664*rz-.103*ry)
    shut=1.-blink(j,544,644,716) if i==3 else 1.-blink(j,43,119,297) if i==6 else 0.
    st=bind(st,i,j,pose,chest,root,camera,(shut,0.,0.))
    st['artNeck']=np.asarray(st['artNeck'])*1.115
    return st
def sing(st,j):
    from .play import window
    wake=ease(j,12,133)
    call=ease(j,137,244)
    down=ease(j,247,313)
    release=ease(j,296,392)
    t=j/60.
    breath=sin(2.21*t)
    root=(87+119*sin(1.48*t),104+92*breath-148*call+142*down,0.)
    turn=(-.29+.236*wake+.157*call-.27*down+.217*release,
           -.191+.262*wake+.126*call-.222*release,.188-.157*wake+.117*call-.216*down)
    chest=(.078*breath,-.173+.245*call,-.094+.122*sin(1.64*t))
    if j<126:cam=(-146+229*wake,922-519*wake,.269+.214*wake)
    elif j<267:cam=(root[0]+216-388*call,root[1]+113-101*call,.802+.269*call)
    else:cam=(251-453*release,634+147*down,.42-.206*release)
    st['wind']=.31+.216*sin(1.57*t)
    st['song']=.45*window(j,52,92,118,168)+window(j,169,212,249,293)*(.884+.11*sin(j*.108))
    return bind(st,7,j,turn,chest,root,cam)
