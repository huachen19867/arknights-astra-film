"""Act VII close-ups. Dialogue marks refer to the 60 Hz local frame clock."""
from .play import ease,blink,lips,window,np,sin,cos
from .company import Character,bind
from .forms import Forms

# Basic closed, teeth, open, broad, round and pursed mouth positions.
shapes={'A':(0.,1.,0.),'B':(.17,.96,.6),'C':(.51,.91,.19),
        'D':(.93,1.08,.24),'E':(.59,.76,.11),'F':(.29,.55,.06)}
words={
 10:[(106,'A'),(111,'B'),(115,'E'),(120,'F'),(125,'B'),(130,'C'),(138,'A'),
     (150,'B'),(155,'C'),(159,'B'),(166,'C'),(170,'B'),(176,'D'),(185,'A')],
 11:[(247,'A'),(254,'E'),(261,'E'),(266,'B'),(275,'D'),(281,'B'),(288,'A'),
     (306,'A'),(311,'F'),(317,'B'),(324,'B'),(330,'D'),(335,'F'),(344,'C'),
     (349,'E'),(355,'B'),(359,'F'),(365,'B'),(375,'B'),(380,'F'),(387,'E'),(395,'C'),(405,'A')],
 12:[(436,'A'),(442,'B'),(446,'D'),(451,'B'),(456,'E'),(460,'F'),(463,'B'),
     (468,'C'),(474,'B'),(482,'D'),(488,'B'),(494,'C'),(500,'A'),(503,'C'),
     (510,'B'),(517,'D'),(524,'E'),(531,'A')]}
def enunciate(i,j):
    prev=words[i][0]
    for end in words[i][1:]:
        if j<=end[0]:
            u=ease(j,prev[0],end[0])
            v=(1.-u)*np.array(shapes[prev[1]])+u*np.array(shapes[end[1]])
            v[0]*=.57+.43*min(1.,lips(5800+j)*1.21)
            return v
        prev=end
    return shapes['A']

class Caller(Character):
    def build(self):
        from .signal import guardian
        data,ids=super().build()
        m=Forms()
        guardian(m)
        extra,tris=m.buffers()
        return np.vstack([data,extra]),np.r_[ids,tris+np.uint32(len(data))]

def spoken(st,i,j):
    pitch=sin(j*.044)*.015
    if i==10:
        raise_head=ease(j,86,132)
        order=ease(j,143,176)
        open_out=ease(j,173,208)
        appear=ease(j,147,197)
        tilt=-.281+.332*raise_head-.12*order+.127*open_out
        turn=-.216+.334*raise_head+.123*order-.13*open_out
        bank=.138-.17*raise_head+.086*order
        shoulder=(.012,.08+.056*order,.022-.087*order)
        root=(-52+55*raise_head-139*open_out,38-46*raise_head+34*order,0.)
        cam=(187-109*raise_head+487*open_out,122-104*raise_head+419*open_out,1.17-.26*raise_head-.56*open_out)
        if j<88:cam=(-7600,0,1.)
        shut=max(1.-ease(j,90,111),1.-blink(j,145,225))
        # Dormant companion wakes behind the shoulder, then comes forward.
        for b in (13,14):
            st['joints'][b,:,3]+=[471-320*appear,228,-455]
        st.update(power=(.76,.38,.05+.35*appear),wind=.19+.46*order+.68*open_out)
    elif i==11:
        hear=ease(j,243,286)
        answer=ease(j,301,345)
        cast=ease(j,357,415)
        tilt=-.106+.063*hear+.166*answer-.21*cast
        turn=.218-.193*hear-.16*answer+.126*cast
        bank=-.12+.06*hear+.12*answer-.04*cast
        root=(69-89*hear+147*cast,21+34*hear-64*answer,0.)
        shoulder=(.07-.08*answer,.174-.298*answer,.03-.069*cast)
        cam=(-203+198*hear-184*answer,94-52*hear+166*cast,1.16-.218*hear+.133*answer-.596*cast)
        shut=1.-blink(j,298,411)
        st['wind']=-.26-.18*hear-.86*cast
        st['power']=(.24,.65,.17+.18*answer)
    else:
        taunt=ease(j,434,466)
        fling=ease(j,479,522)
        fan=ease(j,520,580)
        tilt=-.21+.272*taunt+.11*fling-.216*fan
        turn=-.216+.363*taunt-.29*fling+.179*fan
        bank=-.21+.243*taunt+.101*fling-.161*fan
        root=(-113+192*taunt-81*fling,66-88*taunt+67*fan,0.)
        shoulder=(.135-.249*fling,-.167+.398*fling,.116-.211*taunt+.143*fan)
        cam=(148-274*taunt+216*fan,156-106*taunt+237*fan,.788+.31*taunt-.163*fling-.551*fan)
        st['power']=(.2+.49*fan,.71-.68*fling,.25+.21*fan)
        st['wind']=.29+.643*fling+.287*fan
        shut=1.-blink(j,462,556)
    phones=enunciate(i,j)
    st['phones']=phones
    return bind(st,i,j,(tilt+pitch-.037*phones[0],turn,bank),shoulder,root,cam,(shut,0.,0.))

def endlight(st,j):
    rise=ease(j,895,958)
    fan=ease(j,921,981)
    st['wind']=.8+1.15*fan
    cam=(158*(1.-rise),61+836*fan,.864-.594*fan)
    return bind(st,3,j,(-.21+.416*rise,-.12+.238*rise,.113-.178*rise),
        (.11-.143*rise,.143*rise,-.038),(0,79-85*rise,0.),cam,(1.-blink(j,923),0.,0.))

class SnowGirl(Character):
    composite='snow.frag'
    def __init__(self):super().__init__(3,'snow0')
    def pose(self,t):
        from .amiya import pose
        st=pose(t)
        j=60*t
        look=ease(j,111,188)
        turn=ease(j,148,237)
        take=ease(j,204,281)
        resolve=ease(j,287,359)
        inhale=window(j,156,192,201,257)
        g=sin(t*3.52)
        head=(-.29+.284*look+.169*take-.129*resolve+.017*g,
              -.236+.394*turn-.124*resolve,.152-.186*look-.079*turn+.132*resolve)
        chest=(-.09+.116*turn,-.106+.161*take,.044-.123*turn+.074*resolve)
        shut=max(1.-ease(j,122,143),1.-blink(j,197,304))
        cam=(-77+312*turn-142*resolve,179-187*look+46*turn+96*resolve,.78+.325*look+.108*take-.564*resolve)
        st.update(accent=(.115,.681,.86),wind=.27+.66*turn+.29*resolve)
        return bind(st,3,j,head,chest,(-44+95*look-27*resolve,54-84*look-26*inhale+6*g,0.),cam,(shut,0.,0.))

class Hands:
    composite='snow.frag'
    from . import amiya
    background=staticmethod(amiya.background)
    moving=staticmethod(amiya.moving)
    @staticmethod
    def build():
        # The VFX insert frames the gloved cuffs, glow and bent fingers.
        # Keep the torso geometry but remove the stock head and hair entirely.
        from .amiya import build
        verts,idx=build()
        faces=idx.reshape(-1,3)
        use=(verts[faces,1].min(axis=1)>224)&(verts[faces[:,0],12]==0)
        return verts,faces[use].ravel()
    def pose(self,t):
        from .amiya import pose
        st=pose(t)
        u=ease(t,0,1.85)
        st.update(camera=(149.-166.*u,598.-54.*u,3.31-.32*u))
        return st
