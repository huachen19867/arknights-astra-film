"""Act VII. The ash front, three Mandarin cues, twelve rising arcs and the lighthouse."""
from .play import *
from . import elf,body,company,direction
from .cast import head,tailoring,dress
from .music import grain_costume,concert,field,instrument
from .sun import reader,descent
from .sea import runner,diva
from .stage import pose
colors={0:(.19,.83,1.),2:(1.,.16,.12),3:(.03,.72,1.),4:(1.,.51,.084),5:(1.,.79,.37),
 6:(.62,.78,1.),7:(1.,.12,.29),8:(1.,.73,.45),9:(.56,.91,.35),
 10:(.41,1.,.84),11:(.24,.58,1.),12:(1.,.21,.085)}
def guardian(m):
    m.loft([(-294,19,25,-82),(-43,263,211,-89),(222,399,248,-4),(518,317,184,29),
          (704,153,124,82),(885,4,12,38)],8,'15272d',26,count=20,sides=8)
    for s in (-1,1):
        for n in range(11):
            h=369-17*n
            y=132+51*n
            z=294-8*n
            m.lock([(s*h,y-186,34,23,25),(s*(h-78),y-91,z*.86,96-n*4,64),(s*47,y+11,z,42,36),(s*6,y+82,z+15,.1,.1)],8,'17242a' if n%2 else '263339',26,sides=5,steps=11)
            m.lock([(s*h,y-144,75,5,6),(s*(h-76),y-86,z*.86+43,6,7),(s*35,y+29,z+23,3,4),(s*7,y+81,z+19,.1,.1)],8,'64c2ae',26,sides=4,steps=13)
        for n in range(6):
            m.lock([(s*194,-112,96,21,29),(s*(232+n*11),-134-n*28,114,77,42),
                    (s*(412+n*42),-224-n*69,57,.1,.1)],8,'132128',25,sides=5,steps=9)
    for s in (-1,1):
        for k in range(12):
            x=s*(93+24*k);y=181+21*k
            color=['101e27','18292c','253a39','0a151e'][k%4]
            sx=s*(284+86*k+159*sin(k*2.5))
            ly=-1127+126*k+291*sin(4*k)
            m.lock([(x,y,0,21,27),(s*(313+39*k),y-154,-89,131,106),
                (sx*.84,ly*.54,-131,94,88),(sx,ly,-196,.1,.1)],8,color,26,steps=18,sides=5)
            m.lock([(x,y,1,21,16),(s*(283+38*k),y-212,16,21,12),
                (sx*.84,ly*.54-36,-54,4,4),(sx,ly,-177,.1,.1)],8,'316356',26,steps=17,sides=4)
        m.lock([(s*101,-236,-33,146,112),(s*251,-379,-26,104,88),(s*372,-843,-112,.2,.3)],8,'10202a',25,sides=5)
        m.lock([(s*263,-217,118,12,4),(s*162,-129,293,39,24),(s*66,-89,347,1,1)],4,'5af5bf',25,steps=18,sides=5)
        for k in range(5):
            x=s*(37+k*41)
            m.lock([(x,24-32*k,311-28*k,21,17),(x*.92,142-31*k,341-23*k,.1,.1)],4,'91dec5',25,sides=4,steps=6)
        m.lock([(s*212,-43,179,61,45),(s*134,213,242,59,59),(0,304,325,1,1)],8,'132124',25,sides=5)
    m.loft([(-487,2,1,0),(-316,221,262,0),(-171,322,309,-9),(-84,256,291,27),
            (13,167,233,113),(94,36,113,224),(114,1,31,277)],8,'18242d',25,count=14,sides=8)
    m.lock([(0,-392,151,2,2),(0,-201,313,32,17),(0,35,361,.2,.2)],4,'4ce9c4',25,sides=5)
def detail(m,i):
    for s in [-1,1]:
        if i==10:
            m.band([(s*81,324,168),(s*147,442,255),(s*164,529,279),(s*171,693,245)],
                [(s*251,316,88),(s*344,377,157),(s*356,443,144),(s*409,523,97)],6,'22242d',bulge=41)
            m.lock([(s*121,357,187,16,15),(s*197,446,256,14,12),(s*248,677,263,8,7),(s*212,1170,299,6,6)],6,'181b22',0)
            m.lock([(s*31,379,235,5,4),(s*156,348,205,5,3),(s*245,315,109,5,4)],4,'d5bf87',0)
            m.oval((s*293,427,214),(15,19,13),4,'d8b861')
            m.oval((s*221,134,131),(9,39,8),4,'979445',1)
        if i==11:
            m.oval((s*163,495,266),(66,77,18),6,'2b3048')
            for j in range(8):
                u=2*pi*j/8
                m.oval((s*163+sin(u)*43,495+cos(u)*48,291),(6,13,6),4,'8ebde4',rot=R(0,0,-u),res=9)
            for j in range(4):
                y=451+66*j
                m.lock([(s*241,y,197,9,7),(s*179,y+76,254,11,8),(s*74,y+151,299,7,6)],6,'395aa3',0)
            m.lock([(s*191,231,54,21,15),(s*265,211,81,18,12),(s*337,101,97,.3,.2)],4,'267aba',0)
            if s<0:
                m.lock([(0,-71,0,9,9),(0,223,0,14,13),(0,455,0,10,9),(0,546,0,.1,.1)],4,'e9d1a2',25)
                for k in [-1,1]:
                    m.lock([(0,302,0,1,1),(k*38,387,0,23,8),(k*67,468,0,.1,.1)],4,'72c5ed',25)
        if i==12:
            m.band([(s*95,314,174),(s*31,356,237),(s*49,433,286),(s*204,512,246)],
                [(s*214,226,21),(s*295,261,105),(s*391,365,127),(s*518,483,94)],6,'8b2324',bulge=94)
            for k in range(4):
                x=s*(169+61*k)
                m.lock([(x,221+38*k,72,9,7),(x+s*64,291+33*k,122,31,22),
                    (x+s*233,205+39*k,38,39,24),(x+s*389,116+85*k,-133,.3,.1)],3,'292432',0)
            m.lock([(s*248,371,186,26,16),(s*132,456,283,27,17),(-s*193,783,282,21,17)],6,'231f26',0)
            for k in range(4):
                m.oval((s*(202+k*38),431-17*k,252-24*k),(14,22,9),4,'b77744')
    if i==10:
        guardian(m)
        m.oval((0,382,234),(28,37,12),4,'a9bf77')
    if i==12:
        for q in range(3):
            m.lock([(118+q*19,-151,168,4,4),(139+q*17,-116,192,6,4),(176+q*11,-75,179,3,2)],6,'bc3733',1)
class Hero(Actor):
    @property
    def folio(self):return self.i==4
    def background(self):
        if self.i==0:return cv.imread('v6/assets/trimount.png')
        return super().background()
    def build(self):
        i=self.i
        if i==4:
            from .folio import model
            return model(False)
        if i==0:return elf.build()
        if i==2:return chen.build()
        if i==3:return amiya.build(True)
        m=Forms()
        head(m,i);tailoring(m,i)
        if i in (6,7,8,12):dress(m,i)
        if i==9:grain_costume(m)
        if i==8:instrument(m)
        if i>=10:detail(m,i)
        return m.buffers()

# Hits and rests are marked in local 60Hz frames of the three recorded lines.
def syllable(i,j):
    marks={10:[(115,7),(128,6),(157,5),(167,5),(178,5)],
           11:[(254,7),(265,4),(277,5),(319,6),(331,4),(342,5),(357,4),(374,5),(391,6)],
           12:[(441,5),(452,5),(466,4),(481,4),(494,4),(503,4),(515,6)]}
    return max(np.exp(-((j-a)/b)**2) for a,b in marks[i])

def script(j):
    # Path of the nib during the spoken phrase, with an upstroke on the pause.
    t=(j-244)/188
    theta=t*6.32
    follow=window(j,294,317,324,348)
    return np.array([-331+418*cos(theta)-56*follow,-149+303*sin(theta)-137*follow,
                    469+229*ease(j,313,395)])
def performance(i,j):
    a0,b,c={10:(52,139,244),11:(244,320,432),12:(432,509,600)}[i]
    u=ease(j,a0,b)
    thrust=ease(j,b-7,c-37)
    resolve=ease(j,c-37,c)
    q=(j-a0)/(c-a0)
    smile=-.52
    if i==10:
        yaw=-.83+.98*u+.33*thrust
        pitch=-.37+.49*u-.26*thrust
        heading=-.89+.41*u+.88*thrust
        roll=.09-.25*u+.121*thrust
        v=blend([-259,766,126],[97,-68,492],u)
        v=blend(v,[397,97,579],thrust)
        v2=blend([134,781,98],[538,489,-247],thrust)
        wind=.41+.89*thrust
    elif i==11:
        yaw=.76-.49*u-.87*thrust
        pitch=-.17+.32*u-.27*thrust+.26*resolve
        heading=.62-.39*u-1.04*thrust
        roll=-.15+.24*u-.16*thrust
        theta=q*6.32
        v=script(j)
        v2=blend([-272,83,384],[354,-259,697],thrust)
        wind=-.56-.68*thrust
    else:
        yaw=-.55+.81*u+.34*thrust
        pitch=-.37+.52*u+.14*thrust-.33*resolve
        heading=-.41+.14*u+1.15*thrust
        roll=.34-.51*u+.21*thrust
        smile=.22+.81*u-.53*resolve
        v=blend([114,393,371],[-391,-614,357],u)
        v=blend(v,[-613,459,-236],thrust)
        v2=blend([284,717,219],[475,-699,334],thrust)
        wind=.76+.63*thrust
    spoken=syllable(i,j)
    emphasis=window(j,105,119,127,149) if i==10 else window(j,297,318,335,359) if i==11 else window(j,457,475,497,528)
    if i==10:
        pitch+=.08*emphasis-.09*window(j,148,161,166,178)
        yaw+=.24*window(j,147,166,181,203)
        look=.47-1.31*ease(j,96,106)+1.33*ease(j,142,151)
        eye=.21-.31*u+.38*thrust
        blinked=blink(j,145,225)
    elif i==11:
        pitch-=.09*emphasis
        roll-=.11*window(j,339,365,378,402)
        look=.77-1.43*ease(j,278,286)+.84*ease(j,308,317)-.44*thrust
        eye=.23-.51*ease(j,293,320)+.43*thrust
        blinked=blink(j,299,411)
    else:
        pitch+=.093*emphasis
        yaw-=.19*window(j,497,515,522,551)
        roll+=.096*emphasis
        look=.54-1.48*ease(j,462,473)+.93*ease(j,516,527)
        eye=.27-.67*ease(j,466,476)-.31*thrust
        blinked=blink(j,463,556)
    pitch-=.029*spoken
    x=-379+544*u-227*thrust
    a=Body(j,(x,1298+111*cos(q*6.),0),heading,.29-.26*u+.19*thrust,.38-.49*u+.49*thrust,
        (pitch,yaw,roll),(0,0,1),wind,(look,eye,blinked*(.83+.13*u-.15*emphasis),smile),
        (.005+.39*lips(5800+j)+.42*spoken,-.31+.53*u+.34*emphasis),i)
    limbs(a,width=397)
    for s in [-1,1]:
        lift(a,s,v if s<0 else v2,[s,.73,-.66])
        b0=5 if s<0 else 11
        a.bones[b0,:,:3]=a.bones[b0,:,:3]@R(.45-.82*thrust,.87*s,.13*s)
    p=a.hands[-1]
    if i==10:
        appear=ease(j,149,204)
        rot=R(-.35+.59*appear,-.32-.36*resolve,-.35+.42*appear)
        center=np.array([2083-973*appear,1614-1649*appear+374*resolve,-1061+139*resolve])
        a.bones[13]=affine(rot@R(.22-.48*appear+.19*resolve,.39-.91*appear,-.16)* (1.27+.69*resolve),center)
        a.bones[14]=affine(rot*(.38+1.54*appear),center+[61,117,-294])
    if i==11:
        mat=R(-.14,.24,-1.2+1.59*thrust-.34*cos(theta))
        a.bones[13]=affine(mat,p+[-17,27,81]-mat@[0,141,0])
        a.bones[5,:,:3]=mat@R(-.21,.27,-.71)
    if j<88:
        cam=(a.center[0]+421,231,1.06)
    elif q<.74:
        cam=(a.center[0]*.65+(-1 if i==11 else 1)*(361-257*u),a.center[1]+66+174*thrust+28*emphasis,.727+.23*u-.34*thrust)
    else:cam=(x+(439 if i==10 else -129),482+183*resolve,.414-.163*resolve)
    if i==11 and 266<=j<304:
        nibpoint=a.bones[13]@[0,524,0,1]
        cam=(nibpoint[0]+173-242*ease(j,266,304),nibpoint[1]-98,.71)
    if i==10 and 194<=j<244:
        cam=(x+653,247+247*resolve,.354-.099*resolve)
    a.uniforms['camera']=cam
    power=.17+.29*thrust-.21*resolve
    emitter=project(p,cam)
    if i==11:emitter=project(a.bones[13]@[0,522,0,1],cam)
    if i==12:emitter=project(a.hands[1],cam)
    emitter=np.clip(emitter,-.12,1.12)
    impact=window(j,c-39,c-33,c-31,c-17)*.39
    return costume(a,colors[i],power,impact,(*emitter,power),thrust,(-.06+.12*u,.01*sin(q*6.)))
lineup=[2,4,5,6,7,8,9,0,10,11,12,3]
def portrait(i,q):
    # One beat per actor, with individual variations of the earlier choreography.
    u=ease(q,-5,31)
    s=1 if i%2==0 else -1
    if i==0:
        st=pose(.36+.042*q)
        st.update(camera=(-137,64,1.08),style=0)
    elif i==2:
        a=jog(261+q*1.62)
        st=a.finish()
        st['camera']=(427+158*u,281,.623+.185*u)
    elif i==4:
        st=reader(911+q*1.5)
        from .folio import acting
        st=acting(st,911+q*1.5,True)
    elif i==5:
        st=descent(1377+round(q*1.81))
        st['camera']=(282,691,.389+.11*u)
    elif i==6:
        st=runner(149+q*2.)
        st['camera']=(st['cranial'][0]+268,st['cranial'][1]+351,.496)
    elif i==7:
        st=diva(194+q*2.)
        st['camera']=(103,232,.573)
    elif i==8:
        st=concert(113+q*1.73)
        st['camera']=(-152,596,.413)
    elif i==9:
        st=field(228+q*2.5)
        st['camera']=(87,437,.492)
    elif i>=10:
        st=performance(i,{10:174,11:337,12:442}[i]+int(q*1.66))
        st['camera']={10:(467,307,.481),11:(-32,393,.486),12:(st['cranial'][0]-119,st['cranial'][1]+56,.894)}[i]
    else:
        a=Body(875+q,(0,1255,0),-.54+.23*u,.39-.15*u,.22-.07*u,
            (-.49+.17*u,-.63+.34*u,.27-.16*u),(0,0,1),.64+.24*u,
            (.6-.17*u,.31-.11*u,.96-.89*ease(q,0,12)+.66*ease(q,12,25),.09),(.09,-.27),3)
        limbs(a)
        for k in [-1,1]:lift(a,k,[-k*(231-51*u),156-68*u,381+108*u],[k,1.,-.5])
        a.uniforms['camera']=(a.center[0]-178,a.center[1]+211,.73)
        st=a.finish()
    st.update(accent=colors[i],power=(.5+s*.37,.61-.48*u,.26),flash=.29,impact=0.,offset=(0.,0.),pulse=u,
        irisTone=tuple(rgb(palette[i][4])) if i>=4 else (.3,.71,1.))
    return st

def beacon(j):
    u=ease(j,895,964)
    call=ease(j,921,978)
    a=Body(j,(0,1284-94*u,0),-.31+.39*u,.24-.38*u,.15-.22*u,(-.33+.69*u,-.29+.39*u,.11-.14*u),
        (0,0,1),.86+u,(.54-.76*u,.21-.94*u,blink(j,924),.32),(.19+.62*call,-.14),3)
    limbs(a,width=272)
    for s in [-1,1]:
        lift(a,s,blend([-s*175,82,499],[s*606,-497,346],u),[s,1,-.31])
    a.uniforms['camera']=(0.,121+598*call,.618-.423*call)
    st=a.finish()
    st.update(accent=colors[3],power=(.5,.32,.34+.51*u),flash=.53,impact=ease(j,974,999),offset=(0.,0.),pulse=u,irisTone=(.2,.61,.91))
    return st
@lru_cache(320)
def nib(j):
    return performance(11,j)['joints'][13]@[0.,524.,0.,1.]
class Chorus:
    def __init__(self,w,h):
        self.w=w;self.h=h
        self.g=gl.create_standalone_context()
        self.fx=Effects(self.g)
        self.model=None
        self.i=-1
    def frame(self,frame):
        j=frame-5800
        if j<600:
            i=10 if j<244 else 11 if j<432 else 12
            st=performance(i,j)
            st=direction.spoken(st,i,j)
        elif j<900:
            i=lineup[(j-600)//25]
            st=portrait(i,j%25)
        else:
            i=3
            st=direction.endlight(beacon(j),j)
        featured=600<=j<900 and i!=4
        if featured:st=company.beat(st,i,j%25)
        if (i,featured)!=self.i:
            key={2:'inserts1',3:'snow0',4:'inserts2',5:'inserts2',6:'terrain0',7:'terrain1',
                 8:'inserts0',9:'harvest2'}.get(i,'red0')
            who=Hero(i,key) if i==4 else direction.Caller(i,key) if i==10 and j<244 else company.Character(i,key)
            self.model=Stage(self.w,self.h,who,self.g)
            self.i=(i,featured)
        st['scene']=j+1
        self.model.render(j/60,read=False,state=st)
        tint=colors[i] if 600<=j<900 else (1.,.38,.18)
        self.fx.air(j/60,1,.69*(1.-ease(j,964,998)),tint,3521)
        eye=project(st['cranial']+st['skull']@[0,17,179],st['camera'])
        self.fx.light['faceCenter'].value=(*np.multiply(eye,(self.w,self.h)),self.w*.157*st['camera'][2])
        if 248<=j<432:
            u=np.linspace(0.,1.,40)
            for k in range(3):
                path=np.array([nib(max(244,j-round(v*(49+15*k)))) for v in u])
                path[:,0]-=u**2*(684+243*k)
                path[:,1]+=u*(178*k+443*np.sin(6.4*u+j*.034))
                path[:,2]-=u*81.
                tint=[(.29,.57,.97),(.08,.21,.91),(.79,.51,.26)][k]
                self.fx.ribbon(path,st['camera'],tint,(.38-.11*k)*window(j,247,282,397,431),j/60)
        if 600<=j<900:
            u=(j%25)/25
            v=np.linspace(0,1,40)
            # The current carries the previous hue through each cut.
            past=colors[lineup[max(0,(j-600)//25-1)]]
            hue=blend(past,colors[i],ease(u,0.,.48))
            x=1170-2510*v
            y=291+109*np.sin(4.*v+j*.047)-53*np.cos(9.*v+j*.098)
            for k in range(2):
                self.fx.ribbon(np.stack([x,y+k*(37+31*np.sin(7*v+j*.047)),x*0],1),(0,0,1),hue,.38-.19*k,j/60)
        if j>=900:
            v=np.linspace(0,1,40)
            u=ease(j,898,965)
            for k,i in enumerate(lineup):
                angle=k*2*pi/12+.37*u
                r=(1.-v)*(1176.-671*u)
                x=np.cos(angle+v*1.81)*r
                y=np.sin(angle+v*1.81)*r-740*u*v*v
                self.fx.ribbon(np.stack([x,y,x*0],1),(0,0,1),colors[i],.39*window(j,897,926,957,981),j/60)
        return self.model.final.read(components=3)
if __name__=='__main__':proof(Chorus,5800,sys.argv[1:],'signal')
