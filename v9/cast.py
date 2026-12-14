"""Costume workshop. Each actor has separate hair sections, profile, ear shapes,
collars, fastenings and panels. Shared stage units allow matching eyelines."""
from .forms import *
from . import body,portrait
from v2.cinema import asset
# hair, inner, mantle, metal, iris, length, parting, distal curl, bangs
palette={
 4:('e4b77a','26314a','292736','ad8053','ae7946',260,-75,.19,1),
 5:('d6ad7a','e4dcd1','e4dbca','e7ae57','da8e28',1330,31,.33,2),
 6:('34394d','272738','eae6de','364ca3','bf914e',1420,54,.13,3),
 7:('c4c5cf','651c2b','a51d31','36acaf','de3040',1720,-23,.43,3),
 8:('29232d','22202c','f6e7d7','b7986c','997791',1980,0,.32,4),
 9:('d6ced3','eae4e3','ede8df','b29a47','b79949',1440,78,.31,3),
 10:('dcdcc8','b7c567','e6e0cd','5f7445','86a553',301,49,.125,2),
 11:('707589','1c273c','202438','3777c9','be6d76',278,-74,.19,1),
 12:('d5ced2','2d2533','973136','c0443b','d33c33',560,76,.18,3)}
skin='ffe3cf'
def ear(m,i,s,hair):
    if i in (4,5,6,10):
        # Longer narrow Kuranta ears and short broad feline ears.
        a,b,c={4:(248,-478,53),5:(283,-513,66),6:(250,-519,86),10:(222,-414,99)}[i]
        for layer in [0,1,2]:
            w=c*[1.,.71,.37][layer]
            z=[-7,19,26][layer]
            color=[rgb(hair)*.91,('8e5551' if i!=6 else '171724'),('d89e79' if i!=6 else '494154')][layer]
            h=b+36*layer
            m.lock([(132*s,-180,z,42,40),((a*.3+119)*s,-254,z,w,37-layer*6),
                ((a*.76+33)*s,h*.77,z-12,w*.73,31-layer*6),(a*s,h,z-46,.5,.6)],3 if layer==0 else 8,color,1,steps=44)
        if i==10:
            for k in range(2):m.lock([(s*139,-281-28*k,32,6,7),(s*196,-293-27*k,51,9,9),(s*238,-299-25*k,27,6,5)],4,'b79848',1,axis=(0,1,0))
    elif i==9:
        m.lock([(153*s,68,-12,23,25),(245*s,52,-6,45,32),(409*s,-29,-110,.2,.3)],2,'efc4a8',1)
        for u in [0,1]:
            m.lock([(125*s,-181,-32,28,28),(171*s,-288,-59,23,24),((187+61*u)*s,-349,-78,17,18),
                  ((195+128*u)*s,-512+126*u,-77,.2,.2)],4,'c49a3c',1)
    elif i==11:
        for j in range(5):
            m.lock([(193*s,-16,-6,18,16),(246*s,-59-j*24,-37,32,16),((361-j*22)*s,-96-54*j,-51,.3,.3)],3,'14172a',1)
    elif i==12:
        m.lock([(123*s,-194,15,29,25),(181*s,-235,41,33,34),(214*s,-299,20,21,23),(366*s,-444,29,.1,.3)],8,'531e23',1)
        m.lock([(114*s,-188,46,4,3),(182*s,-224,71,7,9),(272*s,-355,54,.1,.3)],4,'ea4231',1)
def crown(m,i):
    if i==8:
        for n in range(3):
            rows=[]
            for a in np.linspace(0,2*pi,60):
                r=261-18*n+11*cos(a*8)
                rows.append((r*cos(a),-446+64*cos(a)+23*sin(a*6)+13*n,r*sin(a),7,7))
            m.lock(rows,8,'2b202c',1,axis=(0,1,0),steps=144)
        for k in range(8):
            theta=k*pi/4
            x,z=cos(theta)*248,sin(theta)*248
            m.lock([(x,-437+.25*x,z,14,11),(x*1.06,-468+.25*x,z*1.08,19,13),(x*1.16,-523+.25*x,z*1.12,.2,.1)],8,'43333a',1)
    if i==7:
        tilt=R(.14,-.06,.35)
        m.oval((11,-228,3),(436,26,389),6,'211c2d',1,rot=tilt)
        m.loft([(-519,2,1,0),(-447,105,99,7),(-336,189,189,11),(-241,221,197,8)],6,'232334',1,rot=tilt,offset=(-46,-12,0))
        m.loft([(-303,219,226,18),(-265,238,227,18)],6,'137676',1,rot=tilt,offset=(-48,-11,0))
        for j in range(6):
            m.lock([(173,-181,252,14,16),(243+28*j,-227-14*j,267,39,17),(351+48*j,-345-37*j,193,.1,.2)],3,'285561',1)
    if i==5:
        m.oval((222,-42,-4),(70,109,89),6,'494055',1)
        m.oval((252,-44,54),(50,74,46),4,'cf9545',1)
        m.oval((256,-43,78),(37,52,34),6,'323240',1)
        for j in range(4):
            m.lock([(206,-56,21,16,12),(263+j*11,-117+j*31,37,21,18),(366+j*16,-304+j*63,12,.3,.2)],4,'d5a454',1)
    if i==6:
        for n in range(5):
            a=n*1.257
            m.oval((219+36*sin(a),76+36*cos(a),99),(27,35,19),6,'23478b',1,rot=R(0,0,-a))
        m.oval((219,76,116),(16,18,9),4,'edc866',1)

def head(m,i):
    if i==4:
        from .courier import head as veteran,flyaways
        veteran(m)
        return flyaways(m)
    hair,_,_,metal,_,length,part,curl,fringe=palette[i]
    male=i in (4,11)
    w=10 if male else 0
    m.loft([(-253,2,3,0),(-224,123,134,0),(-162,191,189,-9),(-82,217,209,-7),
        (-19,215,202,-1),(29,208,199,1),(88,191+w,174,15),(137,149+2*w,143,43),
        (184,102+2*w,96,75),(224+w,46+w,45,116),(234+w,22+w,25,132),(239+w,2,1,143)],1,skin,1,132,192,.78)
    portrait.profile(m,i)
    m.loft([(-311,1,3,0),(-287,105,119,0),(-233,186,172,-4),(-141,236,179,-23),
          (-83,249,172,-31),(-34,245,171,-43),(34,232,149,-64),(119,193,114,-77),(171,7,5,-96)],3,hair,1)
    for s in [-1,1]:
        m.oval((199*s,78,38),(31,59,27),7,skin,1)
        m.oval((215*s,72,48),(16,35,19),7,'c48d7e',1)
        ear(m,i,s,hair)
        if i in [7,8,10,11,12]:
            m.lock([(217*s,109,63,8,7),(225*s,153,73,6,6),(221*s,178,71,13,16),(215*s,236,71,.3,.3)],4,metal,1)
        for j in range(11):
            t=j/10
            theta=t*1.57
            x=s*cos(theta)
            z=-sin(theta)
            h=length*(.74+.26*sin(5.7*j+i)**2)
            dx=h*curl*(.81+.25*cos(j))
            width=39+18*sin(3.*j)**2
            rows=[(201*x,-169,191*z,41,27),(221*x,-61,217*z,width,31),
                (228*x,41,228*z-13,width*1.22,33),((229+dx*.32)*x,.49*h,231*z-85,width,32),
                ((261+dx*.66)*x,.72*h,278*z-121,width*.9,24),((237+dx)*x,h,298*z-196,.2,.2)]
            if i==4:
                rows=rows[:3]+[((221+12*cos(j))*x,151+12*sin(j),235*z-5,width*.64,21),((247+39*sin(j))*x,h,232*z-92,.1,.1)]
            if i==9:
                m.lock(rows,3,rgb(hair)*(.92+.1*cos(j)),31,steps=68)
                section=m.parts[-1]
                a=section[:,7:8]
                section[:,8:11]=section[:,8:11]*(1-np.clip((a-.47)*6,0,1))+np.clip((a-.47)*6,0,1)*rgb('c6934c')
                section[:,8:11]=section[:,8:11]*(1-np.clip((a-.67)*7,0,1))+np.clip((a-.67)*7,0,1)*rgb('213773')
            else:
                m.lock(rows,3,rgb(hair)*(.86+.15*cos(j*1.66)),31 if length>340 else 1,steps=48)
        for j in range(4):
            y=(190 if male else 270)+sin(j*4.1)*74
            if i in (5,6,8,9):y+=470
            if i==4:y+=41
            x=(183+16*j)*s
            m.lock([(151*s,-211,113,26,23),(x,-87,146-14*j,32,21),(x,21,157-17*j,21,13),
                 (x*.97,y*.54,182-19*j,17,11),(x*1.16,y*.81,213,12,7),
                 (x*1.33,y,271,.1,.2)],3,rgb(hair)*(1.-.04*j),4 if y>350 else 2)
    portrait.fringe(m,i,hair,part)
    crown(m,i)

def tailoring(m,i):
    if i==4:
        from .courier import costume
        return costume(m)
    hair,shirt,coat,metal,iris,*_=palette[i]
    male=i in [4,11]
    thick=36 if male else 0
    m.loft([(88,64,71,-9),(246,82,84,0),(293,99,118,4),(332,161,122,1),(411,247,163,13)],5,skin,6)
    m.loft([(309,135,113,0),(352,259+thick,149,4),(438,303+thick,188,8),
          (563,299+thick,219,15),(745,251+thick,192,6),(902,229+thick,171,0),
          (1157,302,222,9),(1261,298,228,5)],6,shirt)
    m.loft([(244,88,95,7),(273,98,111,8),(342,158,161,2),(359,175,168,1)],6,'1c1923')
    for y in [268,314]:m.loft([(y,106+(y-268),125+(y-268),2),(y+8,110+(y-268),129+(y-268),3)],4,metal)
    for s in (-1,1):
        def side(points):return [(s*x,y,z) for x,y,z in points]
        def trim(points,col,r=5,b=0):
            m.lock([(*row,r,r*.73) for row in side(points)],4,col,b,steps=32,sides=10)
        opening=139 if i in (4,6,8,11,12) else 174
        inside=[(93,323,126),(opening,451,211),(opening-19,572,244),(93,795,215),(118,1035,226),(135,1248,231)]
        outside=[(271,337,14),(353+thick,444,29),(336+thick,637,53),(289+thick,854,31),(326,1035,34),(387,1314,97)]
        m.band(side(inside),side(outside),6,coat,bulge=48)
        trim(inside,metal,7)
        m.band(side(outside),side([(138,281,-138),(194,391,-201),(182,612,-218),(201,818,-196),(258,1167,-196)]),6,coat,bulge=-38)
        height={4:2296,5:2184,6:2047,7:1748,8:1592,9:2405,10:1824,11:2134,12:1355}[i]
        for k in range(5):
            def seam(t):
                return side([(146+t*17,345,-137+t*27),(196+t*28,611,-217+t*42),
                    (139+41*t,951,-226+t*49),(211+t*68,height*.78,-331+t*82),
                    (211+t*83,height-18*t*t+33*cos(t),-396+t*122)])
            m.band(seam(k),seam(k+1),6,rgb(coat)*(.72+.056*k),32,bulge=26)
            if k in [1,4]:m.lock([(*row,5,4) for row in seam(k)],4,metal,32)
        # Lapels, folds and reflected edge trim
        collar=[(96,258,89),(164,347,191),(118,422,237),(118,521,258),(68,667,262)]
        outer=[(186,198,-61),(298,326,68),(236,381,192),(278,422,202),(68,667,262)]
        if i in (5,7,8,9,10):outer[0]=(151,291,43)
        m.band(side(collar),side(outer),6,rgb(coat)*.86,bulge=21)
        trim(outer,metal,5)
        trim(collar,metal,3)
        for j in range(4):
            y=525+j*121
            m.oval((s*(148-j*12),y,262-11*j),(12,13,7),4,metal,res=14)
        if i in (4,5,6,11,12):
            for j in range(3):
                m.band(side([(236,320+27*j,45),(337,311+29*j,18),(428-9*j,380+37*j,22)]),
                  side([(192,332+34*j,156),(312,355+33*j,149),(438-4*j,405+34*j,124)]),4 if i==5 else 6,
                  metal if i==5 else coat,bulge=18)
                trim([(192,332+34*j,161),(312,355+33*j,154),(438-4*j,405+34*j,129)],metal,6)
        if i==5:
            m.band(side([(197,370,82),(269,453,158),(193,513,197)]),
                side([(320,372,112),(399,488,116),(448,692,31)]),6,'fff2d6')
            for j in range(7):
                trim([(242+j*19,378+j*9,148),(285+j*18,426+j*13,167),(324+18*j,504+11*j,142)],'dba340',10)
        if i in (8,9,10):
            for j in range(2):
                trim([(28,360+26*j,219),(164,421+26*j,249),(291,365+26*j,157)],metal,5)
        if i in (4,11,12):
            m.band(side([(0,383,196),(122,496,268),(245,643,226)]),
                   side([(0,451,245),(114,564,276),(218,717,221)]),6,'22202f',bulge=19)
        if i in (7,8):
            for j in range(7):
                x=51+j*41
                m.oval((s*x,318+5*j,211-11*j),(38,28,23),6,coat,rot=R(0,0,s*.5),res=14)
    if i in (4,6,11):
        m.band([(-27,329,198),(-45,504,276),(-38,738,257),(-7,888,248)],
          [(29,329,198),(44,504,276),(37,738,257),(7,888,248)],6,'47516a' if i==4 else '263992',29,bulge=12)
    for k in range(2):
        m.oval((0,354,183+15*k),(42-18*k,52-17*k,19),4 if k==0 else 6,metal if k==0 else shirt)
    m.band([(-208,946,166),(-39,1031,242),(238,1125,175)],[(-244,1021,179),(-55,1117,241),(215,1208,188)],6,'24202b',bulge=26)
    m.oval((34,1082,273),(64,42,7),4,metal,rot=R(0,0,.28))
    m.oval((34,1082,281),(42,26,7),6,'262332',rot=R(0,0,.28))
    body.pelvis(m)
    body.legs(m,'amiya')
    for s in (-1,1):
        b=15 if s<0 else 21
        r=127+thick*.43
        color=coat if i!=5 else 'dbd3c8'
        m.loft([(-.82*r,.21*r,.31*r,-17),(-.69*r,.65*r,.62*r,-9),(-.26*r,.94*r,.84*r,-3),
                (.41*r,1.04*r,.98*r,0),(1.12*r,.96*r,.97*r,-4)],6,color,b,count=36)
        for k in range(3):
            dy=76+31*k
            m.lock([(s*r*.94,dy-47,r*.31,11,7),(s*r*.78,dy-21,r*.7,12,6),
                (s*r*.39,dy+6,r*.93,5,4),(-s*r*.16,dy-2,r,.2,.2)],6,rgb(color)*(.76+.09*k),b,axis=(0,1,0),steps=23)
        m.loft([(-24,r*.91,r*.9,0),(122,r,r,0),(261,r*.84,r*.88,0),(407,r*.92,r*.87,0),(506,r*.7,r*.68,0)],6,color,b)
        body.cuff(m,b,186,38,r,r,shirt)
        body.cuff(m,b,182,9,r+3,r+3,metal,4)
        m.oval((0,476,0),(r*.79,r*.77,r*.79),6,color,b)
        b+=1
        armor=i==5 or i==4 and s<0
        tone='3e3a47' if armor else coat
        m.loft([(-46,94,98,0),(29,111,119,0),(94,117,114,0),(278,94,99,1),(421,83,87,0)],6,tone,b)
        if armor:
            for k in range(5):
                y=52+k*66
                m.loft([(y,128-7*k,132-7*k,0),(y+22,122-7*k,127-7*k,0),(y+64,105-6*k,111-6*k,0)],4,metal,b,count=12)
        body.cuff(m,b,361,48,96,99,'262632')
        body.cuff(m,b,381,9,98,101,metal,4)
        if i in (7,9,10,11,12) or (i==8 and s>0):body.openhand(m,b+1,s,'261e2c' if i!=9 else 'ffe0d0',7 if i==9 else 6)
        else:body.glove(m,b+1,s,'28202b')

def broadsheet(m):
    for sign in [-1,1]:
        u,v=np.meshgrid(np.linspace(0,1,61),np.linspace(0,1,41))
        pos=np.stack([sign*u*588,(v-.5)*806,np.sin(pi*u)*(43+22*np.cos(pi*v))+(v-.5)**2*(56*u+14)],-1)
        m.patch(pos,np.stack([.5+.5*sign*u,v],-1),12,'e8dcc5',25 if sign<0 else 26)
def dress(m,i):
    if i in (6,8,12):
        for k in range(16):
            a=k*pi/8
            def pleat(t):
                a1=a+pi*t/8
                return [(sin(a1)*x,y,z*cos(a1)) for x,y,z in [(289,975,218),(344,1160,265),(437,1462+23*cos(a1*4),325)]]
            m.band(pleat(0),pleat(1),6,'202339' if k%2 else '292739',bulge=17)
            edge=pleat(0)[-1];end=pleat(1)[-1]
            m.lock([(*edge,6,5),(*end,6,5)],4,palette[i][3],0,axis=(0,1,0),steps=4)
    if i==6:
        for s in [-1,1]:
            m.band([(s*32,299,143),(s*91,392,225),(s*42,577,297)],
              [(s*147,296,99),(s*216,356,179),(s*42,577,297)],6,'f7f5e7',bulge=21)
            m.lock([(s*205,345,193,4,4),(s*142,423,251,5,5),(s*25,388,261,5,5)],4,'ceb76e',0)
            m.oval((s*88,389,263),(81,38,18),6,'334aa1',rot=R(0,0,-s*.31))
    if i==7:
        for s in [-1,1]:
            for k in range(10):
                a=k/10
                x=s*(32+273*a)
                m.lock([(x,323+44*a,205-67*a,23,16),(x*1.14,433+51*a,243-69*a,40,29),
                    (x*1.25,497+59*a,263-78*a,14,11),(x*1.37,576+41*a,233-65*a,.3,.3)],6,'9a2635' if k%2 else 'b62a3e',0)
            for j in range(4):
                m.lock([(s*149,341,193,4,4),(s*107,417+j*31,278,5,5),(s*13,471+j*32,297,5,5)],4,'cba480',0)
            for j in range(8):
                def train(u):
                    return [(s*(104+u*30),1112,264-u*47),(s*(207+u*41),1338,326-u*61),
                      (s*(259+u*63),1542+u*94,351-u*114),(s*(256+u*103),1791+u*142,373-u*147)]
                m.band(train(j),train(j+1),6,['631329','961f34','ad283c'][j%3],32,bulge=27)
                m.lock([(*p,7,5) for p in train(j)],6,'332336',32)
        for j in range(5):
            m.oval((0,374+67*j,299),(24-j*3,32-j*2,21),4,'55a99d' if not j else '3a282c',res=12)
class Actor:
    composite='theatre.frag'
    def __init__(self,i,back):
        self.i=i;self.back=back
    def background(self):return asset(self.back)
    def build(self):
        m=Forms()
        head(m,self.i)
        tailoring(m,self.i)
        if self.i==4:broadsheet(m)
        if self.i>=6:dress(m,self.i)
        return m.buffers()

