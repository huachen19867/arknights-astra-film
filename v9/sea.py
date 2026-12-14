"""Act IV. Follow a jump, from compressed hips to landing, then carry the pulse underwater."""
from .play import *
silver=(.55,.81,1.)
red=(.95,.11,.23)
@lru_cache(None)
def leap():
    data,_=sample(4)
    return {k:CubicSpline(np.arange(len(x)),x) for k,x in data.items()}
jumpTime=PchipInterpolator([0,84,132,174,235,279,347,400],[2,33,81,109,151,187,234,311])
def runner(j):
    u=jumpTime(j)
    data=leap()
    root=data['root'](u)
    load=ease(j,84,129)
    turn=ease(j,149,239)
    down=ease(j,238,289)
    up=ease(j,303,398)
    head=ease(j,28,74)
    check=window(j,63,85,93,143)
    compress=window(j,251,280,286,328)
    yaw=.95-.42*load-1.57*turn+.63*down
    y=1242-(root[1]-17.9)*103.
    x=-615+1152*turn-164*down
    a=Body(j,(x,y,0),yaw,.12+.51*load-.61*turn+.38*down-.3*up+.18*compress,.21-.51*load+.67*turn-.64*down,
        (-.16+.28*head-.39*load+.52*turn-.59*down+.42*up,.87-.54*head-.23*check+.41*load-1.49*turn+.32*down,.19-.25*head+.35*load-.52*turn+.31*up),
        (0,0,1),.27+.49*load+.65*turn-1.1*up,(1.04-1.69*ease(j,14,28)+1.44*ease(j,82,98)-1.41*ease(j,158,181),.16-.81*head+.85*turn,blink(j,43,119,297)*.87,-.48),(.08+.21*load-.19*turn,-.26),6)
    for s in [-1,1]:
        side='l' if s>0 else 'r'
        foot=data[side+'tibia'](u)
        rise=max(0.,(foot[1]-1.63)*98.)
        # Land heel first, then lock the foot in world coordinates while the hips descend.
        fix=ease(j,261,271+3*s)
        ankle=np.array([s*(178+209*down)+48*(foot[0]-root[0]),2651-rise,(foot[2]-root[2])*97.+s*158])
        fixed=a.view.T@np.array([374-x+s*366,2651.,s*237])
        a.leg(s,blend(ankle,fixed,fix),.68*window(j,166,198,227,269))
        elbow=data[side+'humerus'](u)
        shoulder=data[side+'clavicle'](u)
        wrist=data[side+'wrist'](u)
        v=(wrist-shoulder)*[96.,-96.,96.]
        arc=(1.+s*.21)*pi*(turn-.44)
        v=blend(v,[s*839*cos(arc),741*sin(arc),384+s*221],window(j,157,215,252,309))
        lift(a,s,a.view@v,a.view@(elbow-shoulder)*[1,-1,1]+[s,3.,-1.])
    if j<97:cam=(a.center[0]+324-461*head,a.center[1]+137-53*head,.799+.283*head)
    elif j<176:cam=(x+344,824+332*load,.424-.176*load)
    elif j<253:cam=(x+417-695*turn,y-393-153*turn+.56*(j-162),.218+.116*turn-.078*down)
    elif j<310:cam=(x-110+168*down,2091+297*down,.427+.092*down)
    else:cam=(x-322+169*up,1074+87*compress-586*up,.248+up*.21)
    a.uniforms['camera']=cam
    intensity=window(j,139,207,278,331)
    return costume(a,silver,intensity,.18*window(j,265,269,270,277),(.25+.49*turn,.26+.35*down,.11+.23*intensity),up,(-.08+.16*turn,.013*sin(j*.051)))
def diva(j):
    t=j/60
    wake=ease(j,6,126)
    face=ease(j,98,187)
    call=ease(j,177,253)
    close=ease(j,246,296)
    drift=ease(j,285,392)
    liftY=sin(t*2.21)*81.
    lull=window(j,101,149,161,222)
    breathe=.047*cos(t*3.33)+.048*lull
    a=Body(j+400,(93+144*sin(t*1.6),1251+liftY,0),-.81+1.12*face-.73*drift,.29-.39*wake+.19*close,-.24+.31*wake+.15*sin(t*1.4),
      (-.41+.36*wake+.29*call-.48*close+.32*drift+breathe,-.83+.57*wake+.62*face-.87*drift,.37-.48*wake+.27*call-.29*close-.18*lull),
      (0,0,1),.91+.47*sin(t*1.57),(.95-1.46*ease(j,92,116)+.33*call,.09-.8*call,(.79*ease(j,61,113)-.76*close+.67*drift)*blink(j,164),.17+.24*face-.22*call),
      (.016+window(j,47,107,126,155)*.42+window(j,168,224,244,295)*(.86+.16*sin(t*7.)),.1),7)
    limbs(a,width=141)
    for s in [-1,1]:
        d=j+s*27+8*sin(t*2.+s)
        reach=ease(d,7,134)
        open=ease(d,114,252)
        settle=ease(d,269,399)
        v=blend([s*222,766,128],[-s*253,36,351],reach)
        v=blend(v,[s*797,-421+s*183,262],open)
        v=blend(v,[s*433,589,425],settle)
        lift(a,s,v,[s*.61,1.,-.36])
        idx=5 if s<0 else 11
        a.bones[idx,:,:3]=a.bones[idx,:,:3]@R(-.29*reach+.43*open,s*(.56+.76*open),s*(.48*reach-.56*open))
    if j<126:cam=(-144+214*wake,963+liftY*.33-461*wake,.286+.171*wake)
    elif j<267:cam=(a.center[0]*.61+268-477*face,a.center[1]*.8+153-97*call,.716+.297*call)
    else:cam=(287-449*drift,569+178*close+51*sin(2.*t),.379-.164*drift)
    a.uniforms['camera']=cam
    return costume(a,red,.48+.32*call,0.,(.18+.47*face,.41+sin(t)*.12,.27+.46*call),.61+.34*sin(t*1.97),(.082*sin(t*.6),.056*cos(t*.94)))
class Deep:
    def __init__(self,w,h):
        from .performance import Acrobat,Character
        self.a=Stage(w,h,Acrobat(6))
        g=self.a.g
        self.b=Stage(w,h,Character(7,'terrain1'),g)
        self.fx=Effects(g)
        self.spray=g.program(vertex_shader=source('spray.vert'),fragment_shader=source('weather.frag'))
        b=g.buffer(np.random.default_rng(917).random((526,4)).astype('f'))
        self.splashes=g.vertex_array(self.spray,[(b,'4f /i','seed')])
    def frame(self,frame):
        j=frame-3200
        first=j<400
        app=self.a if first else self.b
        st=runner(j) if first else diva(j-400)
        from .performance import driven,sing
        st=driven(st,6,j,silver) if first else sing(st,j-400)
        app.render(j/60,read=False,state=st)
        if first:
            self.fx.air(j/60,0,.44,silver,10500)
            if 266<=j<310:
                g=app.g
                g.enable_only(gl.BLEND)
                g.blend_func=gl.SRC_ALPHA,gl.ONE
                for s in (-1,1):
                    h=(j-271-3*s)/60
                    for key,val in dict(time=j/60,travel=0.,flash=.41,accent=silver,camera=st['camera'],
                                splash=(374+s*366,s*237,h,.78*(1-ease(h,.23,.49)))).items():
                        self.spray[key].value=val
                    self.splashes.render(gl.TRIANGLE_STRIP,vertices=4,instances=526)
                g.disable(gl.BLEND)
            if 146<j<345:
                progress=ease(j,154,318)
                for k in range(15):
                    a=np.linspace(0,1,40)
                    x=(k-8)*362+183*sin(k*3.7)+(1097+247*sin(k))*(a-.5)+216*np.sin(3.*a+.84*k)
                    y=-3912+6781*progress+1087*sin(21.15*k)-2761*(a-.5)
                    z=np.full(40,-270.+sin(k*6.13)*614.)
                    self.fx.ribbon(np.stack([x,y,z],1),st['camera'],silver,.184*window(j,146,216,237,288),j/60)
        else:
            self.fx.air(j/60,1,.73,(.29,.86,1.),3381)
            self.fx.air(j/60,2,.76,red,466)
        return app.final.read(components=3)
if __name__=='__main__':proof(Deep,3200,sys.argv[1:],'sea')
