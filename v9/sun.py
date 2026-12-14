"""Act III. Follow the paper from the press to the street and up into the sun."""
from .play import *
from . import folio,company
from .city import City
from v3.stage import view
gold=(1.,.632,.203)
def reader(j):
    turn=ease(j,168,254)
    lower=ease(j,257,344)
    wind=window(j,317,412,536,631)
    # Notice a drop before the neck follows. Settle through the chest, exhale.
    glance=ease(j,392,405)
    look=ease(j,416,489)
    settle=ease(j,490,527)
    listen=window(j,420,471,478,524)
    chest=ease(j,435,531)
    breath=window(j,484,520,526,585)
    finish=window(j,557,612,626,695)
    blinked=blink(j,225,411,594,719)
    beat=lambda when,span:np.exp(-((j-when)/span)**2)
    voice=.22*beat(525,5)+.63*beat(536,7)+.32*beat(552,6)+.52*beat(571,7)
    jaw=.005+.28*lips(1600+j)+.69*voice
    fold=ease(j,598,687)
    letgo=ease(j,687,824)
    brace=ease(j,663,777)
    coil=ease(j,797,930)
    sweep=ease(j,928,1011)
    recover=ease(j,1023,1155)
    lean=.083+.11*lower-.16*chest-.017*breath+.029*finish+.21*brace-.088*coil+.21*sweep-.24*recover
    spine=-.49+.41*turn+.297*chest-.117*settle-.18*fold-.37*brace-.54*coil+1.89*sweep-.61*recover
    pitch=-.29-.134*lower+.519*look+.045*listen-.073*settle+.025*breath-.028*voice-.13*finish-.18*fold-.21*brace+.26*coil-.23*sweep+.42*recover
    yaw=-.48+.634*turn-.331*lower+.804*look+.096*listen-.106*settle-.21*finish-.41*brace-.66*coil+1.25*sweep-.28*recover
    roll=.064-.097*turn+.063*lower-.072*look+.079*listen-.064*finish+.16*brace-.174*coil+.27*sweep-.07*recover
    hips=(268*sweep-151*coil,1210+79*lower-103*chest-13*breath+19*finish+163*brace+123*coil-153*sweep-136*recover+7*sin(j*.073),0.)
    gaze=(.37*sin(j*.029)-.46*ease(j,315,321))*(1-glance)+.92*glance-.65*look+.26*ease(j,503,510)-.53*ease(j,571,577)-.69*brace+1.19*sweep
    gy=.59-.84*glance+.39*look-.16*ease(j,501,508)+.26*ease(j,576,582)+.39*brace
    a=Body(j,hips,spine*.71,lean,spine*.29,(pitch,yaw,roll),(0,0,1),.14+.41*wind+.31*letgo+1.09*sweep-.84*recover,
        (gaze,gy,blinked*(.67+.21*glance+.12*listen-.09*settle-.12*finish-.18*brace+.25*coil),-.49),
        (jaw,-.32+.46*listen+.18*breath-.15*finish-.51*coil),4)
    # Angular lag of different groups of hair in local space.
    lag=lambda b,e:ease(j-13,b,e)-ease(j,b,e)
    a.uniforms['follow']=(111*lag(416,489)-54*lag(557,612)+132*lag(928,1011),-74*lag(416,489)+51*lag(490,527),47*lag(435,531))
    limbs(a,width=206+271*brace,slope=113+113*brace)
    # Both leaves hinge on a spine. Release carries the folded paper upstreet.
    base=np.array([-114+141*turn-134*fold-6300*letgo,793+106*lower+115*chest+16*fold+34*finish-26*breath-2211*letgo+18*sin(j*.045),661-116*fold+396*letgo])
    rotation=R(-.18+.1*fold+2.7*letgo,.17-.21*turn+.34*fold-2.2*letgo,.046*sin(j*.035)-.13*listen-.42*fold+5.06*letgo)
    for s in [-1,1]:
        hinge=rotation@R(0,s*(.24+.068*sin(j*.069)+1.02*fold-.96*letgo),0)
        a.bones[13+(s>0)]=affine(hinge,base)
        # Rotate fingers around the outer edge. Each leaf moves with its wrist.
        slip=window(j,250+14*s,310+14*s,583,662)
        hand=base+hinge@[s*639,51+64*s+47*slip,-61]
        target=a.shoulder(s)+a.view@[s*(122+211*coil),793-137*coil,161+112*coil]
        if s<0:
            target=blend(target,a.shoulder(s)+[-773,384,91],coil)
            target=blend(target,a.shoulder(s)+[766,52,403],sweep)
            target=blend(target,a.shoulder(s)+[241,742,201],recover)
        else:target=blend(target,a.shoulder(s)+[-452,418,-591],sweep*.72)
        release=ease(j,658 if s>0 else 682,719 if s>0 else 745)
        handto(a,s,blend(hand,target,release))
        from scipy.spatial.transform import Rotation
        b=5 if s<0 else 11
        grip=hinge@R(.61,-s*.26,s*(1.31+.16*slip-.26*fold))
        delta=Rotation.from_matrix(grip.T@a.bones[b,:,:3]).as_rotvec()
        a.bones[b,:,:3]=grip@Rotation.from_rotvec(delta*release).as_matrix()
    if j<160:
        # The local press seen at a steep angle, hands already in frame.
        camera=(327-461*ease(j,0,162),699-117*ease(j,39,156),1.23-.54*ease(j,28,161))
    elif j<312:
        camera=(-344+538*turn,559+106*lower,.383+.128*lower)
    elif j<399:
        # The rain reaches the headline. Stay in the moving right leaf's frame.
        mark=base+hinge@[283,-249,56]
        v=ease(j,312,398)
        camera=(mark[0]+59-104*v,mark[1]+31-23*v,1.93+.54*v)
    elif j<598:
        u=(j-399)/199
        camera=(141+114*u+44*listen,229-188*ease(j,415,527)+37*finish,.901+.257*u)
    elif j<695:
        camera=(-183-293*letgo,571-253*letgo,.471-.126*letgo)
    elif j<741:
        depth=ease(j,695,741)
        camera=(base[0]+23+1159*depth,base[1]-125,.776-.382*depth)
    elif j<793:
        camera=(-388+164*ease(j,741,793),498-166*ease(j,741,793),.384+.137*ease(j,741,793))
    elif j<884:
        camera=(a.center[0]-246+137*coil,a.center[1]+161-133*coil,.667+.751*coil)
    elif j<950:
        pupil=a.center+a.head@[89,21,187]
        v=ease(j,884,950)
        camera=(pupil[0]-71+45*v,pupil[1]+8-11*v,3.25+1.38*v)
    elif j<1052:camera=(-124+384*sweep,791+225*sweep,.495-.251*sweep)
    else:camera=(186,1142-652*recover,.228-.058*recover)
    a.uniforms['camera']=camera
    burning=ease(j,900,967)
    power=(.34+.34*sweep,.43-.27*recover,.36*burning+.39*window(j,943,995,1011,1113))
    impact=(1.-ease(j,0,29)) if j<950 else (-1. if j<954 else .75*(1.-ease(j,954,969)))
    return costume(a,gold,burning,impact,power,recover)

def descent(j):
    # Nearl's centre of mass falls, knees absorb the landing, trailing cloth overtakes her.
    drop=ease(j,1151,1266)
    shout=window(j,1261,1329,1358,1410)
    fall=ease(j,1351,1400)
    land=ease(j,1400,1419)
    up=ease(j,1424,1531)
    drift=ease(j,1532,1599)
    height=1421*(1.-drop)+176*(1.-fall)
    hip=1329-height+432*land-525*up
    heading=-.87+.77*drop+.49*shout-.68*land+.91*up
    inhale=window(j,1166,1194,1208,1241)
    stress=window(j,1226,1250,1262,1284)+window(j,1291,1319,1337,1361)
    voice=lips(1600+j)
    a=Body(j,(-342+478*drop,hip,0),heading,.13+.12*drop+.41*land-.51*up,.35-.73*shout+.25*up,
        (-.24+.42*drop-.26*shout-.35*fall+.61*up+.09*inhale-.074*stress,heading*.67+.14*shout-.21*inhale+.13*stress,-.32+.44*drop-.22*fall+.14*up-.089*stress),
        (0,0,1),-.72-.21*drop+2.12*fall-.93*up,(1.07-.96*drop,-.12+.75*fall-.78*up,blink(j,1180,1298,1404,1491)*(.86+.21*shout),-.26+.51*drift),
        (.014+.81*voice+.11*stress,-.49+.69*shout+.32*inhale),5)
    for s in [-1,1]:
        air=[s*371,hip+1011+s*224,244*s-274]
        a.leg(s,blend(air,[s*502,2651,221*s],fall),(.81-.41*s)*(1.-fall))
        if s<0:
            arr=blend([-521,-681,179],[-791,91,229],drop)
            arr=blend(arr,[148,506,704],shout)
            arr=blend(arr,[-184,846,191],fall)
            arr=blend(arr,[-718,303,391],up)
        else:
            arr=blend([562,544,-253],[567,-606,315],drop)
            arr=blend(arr,[211,-745,424],shout)
            arr=blend(arr,[418,446,-548],fall)
            arr=blend(arr,[549,679,58],up)
        lift(a,s,arr,[s,1.,-.62])
    if j<1189:cam=(a.hip[0]-92,hip-167,.214+.15*drop)
    elif j<1352:cam=(a.center[0]*.65+242-359*shout,a.center[1]+142-.35*(j-1200)+31*stress,.628+.38*shout)
    elif j<1478:cam=(32,hip-63+39*sin(j*.74)*land*(1-up),.244+.063*land)
    else:cam=(a.center[0]+127*up,a.center[1]+557-389*up,.366+.372*up-.16*drift)
    a.uniforms['camera']=cam
    glow=.311+.18*shout+.29*fall-.37*up
    impact=.54*window(j,1395,1400,1402,1416)+.86*window(j,1141,1150,1152,1169)
    return costume(a,gold,glow,impact,(.65-.21*drop,.21+.41*fall-.49*up,glow),up)

def radiant(j):
    st=descent(j)
    near=ease(j,1150,1227)
    lift=ease(j,1205,1311)
    brace=ease(j,1323,1388)
    fall=np.clip((j-1352)/48,0.,1.)**2
    compress=ease(j,1400,1419)-ease(j,1420,1511)
    settle=ease(j,1451,1553)
    f=window(j,1380,1396,1404,1429)
    # Sole sits 2770 drawing units below the horizon at frame 1400.
    x=-206+351*near-212*fall+42*settle
    y=-1170+502*near+648*fall+9*sin(.061*j)*(1.-fall)+21*fall
    turn=(-.194+.288*near+.138*lift-.363*brace-.11*compress+.191*settle,
          -.16+.236*near+.098*lift-.277*brace+.127*settle,
          -.267+.264*near-.13*lift+.207*brace+.126*compress-.139*settle)
    thorax=(.108-.15*lift+.178*compress-.11*settle,-.18+.213*near-.129*brace+.209*settle,
            -.208+.197*near+.144*brace-.231*compress-.106*settle)
    if j<1189:cam=(x+181,y+1027-369*near,.239+.117*near)
    elif j<1352:
        cam=(x+213-349*lift,y+212-152*lift+33*brace,.74+.301*lift-.14*brace)
    elif j<1478:
        cam=(-78+145*fall,616+587*fall+37*sin(j*.67)*f,.224+.074*ease(j,1405,1478))
    else:
        cam=(x+144*settle,502-425*settle,.453+.416*settle-.083*ease(j,1557,1599))
    st['wind']=.41-.313*near-.31*lift+.83*brace+.57*f-.63*settle
    shut=1.-blink(j,1180,1298,1404,1491)
    voice=np.clip(.94*st['acting'][0]+.18*window(j,1200,1212,1351,1367),0.,1.)
    st['artLand']=float(compress)
    return company.bind(st,5,j,turn,thorax,(x,y,0.),cam,(shut,.51*settle,voice))

class Sun:
    def __init__(self,w=1920,h=1080):
        self.a=Stage(w,h,folio.Reader())
        g=self.a.g
        self.b=Stage(w,h,company.Character(5,'inserts2'),g)
        self.city=City(g,(w,h))
        self.road=g.texture((w,h),3)
        self.road.repeat_x=self.road.repeat_y=False
        self.town=g.framebuffer([self.road],g.depth_renderbuffer((w,h)))
        self.a.bg=self.b.bg=self.road
        self.fx=Effects(g)
    def frame(self,frame):
        j=frame-1600
        reading=j<1150
        stage=self.a if reading else self.b
        st=reader(j) if reading else radiant(j)
        if reading:st=folio.acting(st,j)
        if 1136<=j<1150:st['impact']=ease(j,1136,1150)
        x=.29*sin(.007*j)+.88*window(j,887,1011,1033,1162)-.71*window(j,1276,1400,1419,1560)
        pos=-26.-68.*ease(j,636,1122)
        eye=np.array([3.3*sin(x),1.61-.93*ease(j,911,1110),pos+3.3*cos(x)])
        target=[0,1.52+.59*window(j,1002,1149,1167,1261),pos]
        cam=st['camera']
        vp=view(eye,target,.037*sin(j*.027),float(np.clip(39./(.6+cam[2]),23,57)))
        self.town.clear()
        self.city.draw(self.town,vp,eye,16.+(j-951)*.022,impact=(j-1400)/60 if j>=1400 else -1.)
        self.road.build_mipmaps()
        stage.render(j/60,read=False,state=st)
        stop=ease(j,631,795)
        burst=ease(j,945,1051)
        if reading:
            time=min(641,j)/60+min(144,max(0,j-641))/120.+max(0,j-785)*.00014
            self.fx.air(time,0,.28*(1.-burst),(.69,.831,1.),11900,stop+1.5*burst)
        if 923<j<1117:
            q=ease(j,942,1017)
            a=np.linspace(0.,1.,40)
            for k in range(3):
                arr=np.stack([4636*(.84*q-a)+317,740+221*k-692*np.sin(pi*a+q*2.-.75)+1307*(1.-q)-849*ease(j,1001,1116),405*np.cos(4*a+q)],1)
                self.fx.ribbon(arr,cam,gold,window(j,928,967,1033,1116)*(.8-k*.31),j/60)
        if j>=950:self.fx.air(j/60,1,.89,gold,2103,.9+ease(j,1399,1421))
        return stage.final.read(components=3)
if __name__=='__main__':proof(Sun,1600,sys.argv[1:],'sun')
