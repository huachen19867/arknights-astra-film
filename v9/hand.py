"""Forearm, carpal volume and articulated phalanges, local wrist space."""
from .forms import *
from v3.stage import step
skin='ffe0c0'
# knuckle base through tip. Axes point right, down and towards the viewer.
digits=[
 ((448,571,-67),(543,502,-97),(634,477,-101),(739,432,-108)),
 ((639,598,-105),(793,524,-116),(889,446,-128),(989,389,-127)),
 ((654,636,-14),(816,637,-5),(886,569,-4),(926,496,-9)),
 ((653,672,62),(786,660,89),(843,599,112),(827,542,119)),
 ((634,695,119),(748,701,148),(769,641,159),(728,593,162))]
def joints(t):
    adjust=step(t,.13,1.12)
    return (.13-.22*adjust-.052*step(t,1.08,1.45)+.24*step(t,1.51,2.22),
        -.28+.27*adjust+.21*step(t,1.25,2.1))
def chain(k,t):
    rest=np.array(digits[k],float)
    dt=t-[.03,0,.12,.18,.27][k]
    opened=step(dt,.23,1.18)
    release=step(dt,1.17,1.52)
    follow=step(dt,1.5,2.14)
    v=1.-opened
    base=[.08,.31,.24,.13,.1][k]*v-.11*release+.18*follow
    mid=[-.14,.09,-.45,-.54,-.63][k]*v+.077*opened-.31*follow
    end=[-.21,-.02,-.48,-.41,-.53][k]*v+.091*opened-.13*follow
    angles=[base,base+mid,base+mid+end]
    q=[rest[0]]
    for d,a in zip(np.diff(rest,axis=0),angles):
        q.append(q[-1]+R(0,(1.-opened)*.07*(k-2),a)@d)
    return np.array(q)
def handframe(t):
    z,x=joints(t)
    return R(x,0,z),np.array([338.-836+32.*step(t,.22,1.13),699.-470+52.*(1.-step(t,0.,1.21))+110.*step(t,1.49,2.35),0])
def tip(t):
    m,base=handframe(t)
    return m@(chain(1,t)[-1]+[-341,-705,0])+base
def build(t):
    m=Forms()
    m.lock([(-670,1320,-265,208,240),(-251,975,-119,189,193),(-21,834,-68,178,176),
      (142,778,-44,151,161),(226,750,-32,127,147)],6,'f2ebdc',0,steps=42,sides=32)
    for i in [-1,0,1]:
        m.lock([(-664,1324+i*137,-76,12,14),(-268,995+i*104,5,34,13),(25,812+i*89,74,26,10),(143,752+i*44,88,4,6)],6,'e5dfd8',0)
    mat=R(z=-.385-pi/2)
    m.loft([(-94,2,2,0),(-93,166,182,0),(-88,168,183,0),(78,154,179,0),(83,151,177,0),
            (84,1,1,0)],6,'49454a',0,96,68,offset=(208,748,-27),rot=mat)
    m.loft([(19,162,186,0),(31,161,186,0)],4,'b5a748',0,5,68,offset=(208,748,-27),rot=mat)
    m.lock([(196,747,-27,109,116),(325,698,-4,102,119),(464,646,3,95,142),(564,640,7,96,153),
        (617,649,8,91,144),(662,650,11,73,115),(697,652,10,4,16)],7,skin,0,steps=62,sides=68)
    m.lock([(329,729,26,42,27),(460,691,77,70,63),(556,685,91,59,72),(619,688,111,48,51),
            (656,691,121,33,35),(673,693,125,23,22)],7,skin,0)
    m.lock([(368,626,-46,39,63),(424,593,-61,64,74),(483,560,-67,65,65),(544,542,-75,47,45)],7,skin,0)
    for k in range(5):
        a,b,c,d=chain(k,t)
        r=[44,30,31,29,25][k]
        rows=[]
        for pt,w in [(a-(b-a)*.36-[0,16 if k==4 else 0,19 if k==4 else 0],.25),(a,1.25),(a*.35+b*.65,.94),(b,.972),(b*.71+c*.29,.9),
            (b*.21+c*.79,.81),(c,.82),(c*.56+d*.44,.732),(c*.24+d*.76,.54),(c*.057+d*.943,.314),(d,.015)]:
            rows.append((*pt,r*w,r*w*1.05))
        m.lock(rows,7,skin,0,steps=54,sides=28)
        # Nail bed follows the final phalanx.
        along=unit(d-c)
        across=unit(np.cross(along,[0,0,1]))
        a=c*.534+d*.466-across*(.534*r)+[0,0,r*.244]
        mat=np.column_stack([along,-across,[0.,0.,1.]])
        m.oval(a,(np.linalg.norm(d-c)*.38,r*.104,r*.445),7,'ffd9be',0,rot=mat,res=13)
    data,index=m.buffers()
    mat,origin=handframe(t)
    data[:,:3]=(data[:,:3]-[338,699,0])@mat.T+origin
    data[:,3:6]=data[:,3:6]@mat.T
    return data,index


