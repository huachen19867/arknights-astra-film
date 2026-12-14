"""Keyed cel drawings. All coordinates live in the moving torso or head frame."""
from math import sin,cos,pi
import cv2 as cv
import numpy as np
from eng.characters import Portrait
from eng.camera import rng,ease
from eng.draw import poly,line,curve,ribbon
from eng.fx import glow

# Iris, silk, inner lining, insignia
STYLES={
'amiya':('35c6ff','253653','102135','52c6fe'),
'chen':('eb3649','242e50','111429','fd3952'),
'mlynar':('cc9b51','32303b','151421','e9b667'),
'nearl2':('fbaf40','f5efe3','79677a','f9b54a'),
'kaltsit':('b6d84f','eaeada','5b6e6b','b9d751'),
'logos':('6689ed','202742','111423','729ffa'),
'wisadel':('ef4341','372837','191725','fa4539'),
'texas2':('ffa235','3b3a4d','19192f','9384ff'),
'skadi2':('ed454d','ab193e','430e2c','fe2451'),
'muelsyse':('98cd59','eceadf','628177','70efcf'),
'shu':('fdac44','fff6e3','635787','f9ba37'),
'virtuosa':('a188bd','f4f0e7','48445f','ae94de')}
GOLD='e3b36d'
INK='111223'
class Actor(Portrait):
    def __init__(self,im,key,origin,size,angle,t,f,look=0,beat=0):
        super().__init__(im,key,origin,size,angle,t)
        self.f=f
        self.iris,self.coat,self.deep,self.accent=STYLES[key]
        self.look=look
        self.beat=beat
        self.wind=24*sin(.056*f)+10*sin(.103*f+.35)+24*beat
        self.male=key in ('logos','mlynar')
        if key=='shu':self.hair,self.shade='efe2bd','9786a1'
        if key=='muelsyse':self.hair,self.shade='d6dfac','79806a'
        if key=='kaltsit':self.hair,self.shade='e5e4d4','8e9c95'
        if key=='virtuosa':self.hair,self.shade='393142','18182a'
    def path(self,pts,c,w=1):
        line(self.image,self.at(pts),c,max(1,int(w*self.scale)))
    def patch(self,pts,c,edge=INK,w=1.5):
        poly(self.image,self.at(pts),c,edge,max(1,int(w*self.scale)))
    def jewel(self,x,y,w,h,ink):
        self.patch([(x,y-h),(x+w,y),(x,y+h),(x-w,y)],ink,GOLD)
        self.patch([(x,y-h+2),(x+w*.55,y),(x,y+h*.44)],'fffbe4',None)
    def strand(self,pts,w,c,sheen=None):
        spine=self.at(curve(pts,7))
        t=np.linspace(0,1,len(spine))
        widths=self.scale*w*(.25+.85*np.sin(t*pi)**.68)*(1-t**4)
        ribbon(self.image,spine,widths+self.scale*1.6,INK)
        ribbon(self.image,spine,widths,c)
        if sheen:
            ribbon(self.image,spine+[w*self.scale*.17,0],widths*.105,sheen)
    def mane(self):
        k=self.key
        r=rng(62+list(STYLES).index(k))
        short=k in ('mlynar','kaltsit','logos')
        for s in (-1,1):
            for i in range(6 if short else 13):
                q=r.uniform(.48,1)
                dy=self.wind*.72+sin(i+ self.f*.035)*27
                h=q*(178 if short else 553)
                w=q*(155 if short else 483)
                p=[(s*47,-81),(s*92,-34),(s*(102+r.uniform(0,23)),64),(s*(w*.64+dy),h*.76),(s*(w+dy*.46),h+dy*.59)]
                if k in ('chen','texas2','wisadel'):
                    p=[(s*38,-81),(s*100,-42),(152,60+s*64+i*5),(250+w*.44,90+i*9+dy),(342+w,45+dy*2+13*i)]
                if k in ('skadi2','virtuosa','muelsyse'):
                    p=[(s*42,-84),(s*91,5),(s*139,156),(s*(280+dy),265+dy+i*5),(s*w*1.28,h*.72+dy),(s*w*1.76,h*.41+dy*2)]
                self.strand(p,r.uniform(14,49),self.shade if i%3==0 else self.hair,self.rim if i%4==0 else self.shade)
    def ears(self):
        k=self.key
        for s in (-1,1):
            def m(pts):return [(s*x,y) for x,y in pts]
            if k=='amiya':
                d=sin(self.f*.043+s)*16
                pts=m([(38,-88),(54,-210),(113+d,-369),(133+d,-309),(103,-166),(79,-76)])
                self.shape(self.hair,pts,self.shade,self.rim,True)
                self.strand(m([(62,-99),(81,-221),(113+d,-338)]),23,'341d2b','ac6968')
            if k in ('nearl2','texas2','kaltsit','mlynar'):
                w,h={'nearl2':(103,225),'mlynar':(90,194),'texas2':(109,235),'kaltsit':(128,173)}[k]
                self.shape(self.hair,m([(38,-89),(w-13,-h),(w,-h-6),(w-1,-h*.62),(92,-69)]),self.shade,self.rim)
                self.patch(m([(56,-99),(w-9,-h+21),(w-13,-h*.56)]),self.shade)
                for i in range(3):self.stroke(self.hair,6,*m([(71+i*3,-87),(78+i*3,-124),(w-14-i*6,-h+44)]))
            if k in ('chen','shu','wisadel'):
                if k=='wisadel':
                    points=[(54,-78),(97,-151),(136,-181),(167,-172),(123,-162),(93,-58)]
                elif k=='shu':
                    points=[(59,-63),(93,-121),(132,-129),(148,-107),(121,-113),(99,-88),(128,-82),(103,-56)]
                else:points=[(58,-77),(83,-144),(78,-204),(94,-154),(144,-184),(102,-123),(83,-74)]
                self.shape('37324c' if k!='shu' else 'a98951',m(points),'151527',self.accent)
                self.stroke(self.rim,3,*m(points[:3]))
            if k=='muelsyse':
                self.patch(m([(61,3),(178,-41),(115,21),(74,38)]),'f8c7a1')
                self.stroke('be7d70',6,*m([(72,19),(102,8),(148,-21)]))
            if k=='logos':
                for i in range(4):
                    self.patch(m([(68,-30+i*11),(160-i*11,-125+i*25),(120-i*6,-48+i*17),(82,23)]),'191931','6775aa')
        if k=='virtuosa':
            for j in (0,6):self.ellipse('121225',0,-209,139,27,0,5-j//2)
            self.path([(-98,-216),(-62,-225),(-37,-226)],'b4a2d7',2)
    def eyelid(self,s):
        k=self.key;f=self.f
        x=40*s; y=13 if self.male else 17
        narrow=k in ('chen','kaltsit','texas2','logos','mlynar')
        blink=max(0,1-abs(((f+18)%109)-55)/3.6)
        op=1-.98*blink
        if k=='amiya':op*=.11+.89*ease(self.time*3.5)
        if k=='skadi2':op*=.04+.82*ease((self.time-.43)*5)
        if k=='virtuosa':op*=1-ease(self.time*4)
        if k=='wisadel' and s==1:op*=1-ease((self.time-.65)*10)
        h=(7 if self.male else 11 if narrow else 15.6)*op
        def pts(a):return [(x+s*u,y+v*h-u*(.115 if narrow else .079)) for u,v in a]
        upper=pts([(-24,.07),(-13,-.72),(3,-.99),(17,-.85),(29,-1.29),(23,-.42)])
        lower=pts([(17,.39),(4,.88),(-11,.73),(-24,.07)])
        self.shape('fff5e8',upper+lower,smooth=True)
        self.patch(upper+pts([(17,-.36),(0,-.52),(-23,.12)]),'c5a6b0',None)
        if h>2.5:
            cx=x-s*2+self.look*6
            self.ellipse(INK,cx,y,10.5,h*.97)
            self.ellipse(self.iris,cx,y+.12*h,9,h*.76)
            self.ellipse('222037',cx,y-.28*h,8.9,h*.58)
            self.ellipse('100f23',cx,y,3.3,h*.58)
            self.ellipse('fff7bc',cx+3,y+h*.59,2,1.4)
            self.ellipse('fffdfa',cx-5,y-h*.42,3.4,2.4)
            if k=='amiya':
                for a in range(4):self.stroke('ff924a',1.65,(cx-5+3*a,y+6),(cx-4+3*a,y+2),(cx-4+3*a,y-3*(a%2)))
        self.stroke(INK,4.2 if self.male else 6.8,*upper[:5])
        self.stroke(INK,1.5,*lower)
        self.stroke(INK,2.3,*pts([(14,-.6),(21,-.76),(34,-1.51)]))
        self.stroke(self.shade,4.1,(s*13,y-(16 if narrow else 30)),(s*42,y-31),(s*73,y-29))
        self.stroke('b87670',1,*pts([(-19,-1.06),(0,-1.52),(20,-1.45)]))
        if self.male:self.stroke('ac6e61',1.2,(s*21,24),(s*40,29),(s*62,21))
    def head(self):
        k=self.key;w=self.wind
        self.ears()
        self.shape(self.hair,[(-94,74),(-105,-37),(-72,-109),(-9,-133),(66,-113),(101,-49),(96,67),(68,95),(0,64),(-73,99)],self.shade,self.rim,True)
        skin='eab595' if self.male else 'ffdac3'
        jaw=59 if self.male else 47
        self.shape(skin,[(-84,-39),(-76,33),(-jaw,76),(-7,104),(8,104),(jaw+7,71),(79,27),(78,-59),(-4,-91)],'ce8980',self.rim,True)
        self.patch([(-78,-14),(-64,37),(-56,-1),(-31,-12),(-18,10),(12,-31),(43,-9),(76,24),(69,-62),(-64,-53)],'d8988c',None)
        for s in (-1,1):self.eyelid(s)
        self.patch([(-2,33),(-9,53),(1,55),(-5,52)],'c58072',None)
        self.stroke('fff5d5',1.6,(-6,48),(-4,46),(-2,39))
        if k=='skadi2':
            self.ellipse('732440',-3,74,11,4+3*sin(self.f*.287))
        else:
            grim=-8 if k=='wisadel' else -4 if k in ('shu','muelsyse') else 1
            self.stroke('753849',2.3,(-21,74),(-5,73),(5,74),(19,74+grim))
        self.stroke('fff4d8',2,(-10,80),(-3,81),(3,80))
        if k=='mlynar':
            for i in range(14):
                x=i*5-34;y=94-abs(x*.54)
                self.stroke('925e4b',.95,(x,y),(x+1,y+2),(x+2,y+4))
        for s in (-1,1):
            for j in range(5):
                h=(76 if self.male else 155)+j*8
                self.strand([(s*44,-111),(s*(75+j*4),-75),(s*(79+j*4),7),(s*(68+j*9)+w*.24,h-16*j)],18-j*1.8,self.hair,self.shade)
        part={'mlynar':28,'wisadel':-48,'texas2':-4,'logos':-43,'virtuosa':18,'kaltsit':25,'shu':-40}.get(k,-19)
        r=rng(list(STYLES).index(k)+51)
        for i in range(14):
            x=-98+i*15.2
            y=r.uniform(-24,1) if 22<abs(x)<67 else r.uniform(7,63)
            if k in ('kaltsit','logos','mlynar'):y-=23
            if k=='texas2':y=-7+7*sin(i)
            if k=='wisadel' and 23<x<59:y+=44
            self.strand([(part,-122),(part*.54+x*.5,-100),(x-8,-56),(x+w*.14,y)],r.uniform(18,32),self.hair,self.shade)
        if k in ('logos','chen','wisadel','texas2'):
            for i in range(5):
                s=-1 if k=='logos' else 1
                self.strand([(-s*44,-115),(s*36,-80),(s*74,-12),(s*(102+i*8)+w*.34,118+19*i)],12-i,self.hair,self.shade)
        if k=='mlynar':
            for s in (-1,1):
                for i in range(4):
                    self.strand([(s*31,-105),(s*77,-51),(s*(94+i*7),-6),(s*(103+5*i),66-17*i)],14,self.hair,'c29159')
        for i in range(24):
            x=8*i-92;y=-79+x*x*.003
            self.stroke(self.rim,1.6+i%4,(x-5,y+4),(x,y),(x+5,y+3))
        if k in ('amiya','chen','kaltsit','shu'):
            for j in range(2):self.path([(60,-44+10*j),(93,-36+10*j)],GOLD,3)
        if k in ('skadi2','shu','nearl2','muelsyse','virtuosa'):
            for i in range(10):
                a=i*pi/5
                self.ellipse(self.accent,-83+11*cos(a),-54+11*sin(a),12,5,a*180/pi)
            self.jewel(-83,-54,6,11,'fff2a5')
        if k in ('nearl2','chen','logos','texas2','kaltsit'):self.jewel(86,40,4,17,self.accent)
        if k=='wisadel':
            for i in range(2):self.path([(-94,-53+i*14),(-70,-68+i*14)],'f14144',5)
            self.path([(-93,-66),(-72,-36)],'f14144',4)
    def torso(self):
        k=self.key
        if k=='skadi2':
            self.siren()
            return
        cloth=self.coat
        dark=self.deep
        pale=k in ('shu','nearl2','muelsyse','kaltsit','virtuosa')
        formal=k in ('mlynar','logos')
        for s in (-1,1):
            def m(points):return [(s*x,y) for x,y in points]
            spread=self.beat*106*s
            self.shape('242237',m([(10,437),(110,424),(141+spread,711),(158+spread,970),(211+spread,1010),(105+spread,1014),(53+spread,708)]),INK,self.rim)
            self.patch(m([(91+spread,868),(162+spread,851),(164+spread,970),(213+spread,1010),(104+spread,1016)]),dark,self.accent,2)
            for j in range(4):
                l=201+65*j+self.wind*(j*.57)
                h=899-j*55 if pale or formal else 664-j*47
                p=m([(53,331),(139,432),(l*.68,h-181),(l,h-71),(l+64,h-86),(l-68,h),(62,566)])
                self.shape(cloth if j%2 else dark,p,dark if j%2 else INK,self.rim,True)
                self.stroke(GOLD if pale else self.accent,4,*p[1:5])
        self.shape(cloth,[(-153,169),(-55,126),(43,128),(150,168),(130,275),(83,351),(127,474),(9,538),(-126,481),(-87,357)],dark,self.rim)
        self.shape('f1b190',[(-33,54),(35,61),(41,132),(61,146),(0,222),(-59,141),(-38,136)],'964652',self.rim)
        self.patch([(-37,112),(37,111),(43,133),(-39,130)],INK)
        panel='e3e3e7' if not pale else '242334'
        self.patch([(-77,144),(-3,174),(69,141),(45,310),(1,360),(-43,303)],panel)
        if formal or k=='amiya':
            self.shape('26223a',[(-19,173),(18,172),(9,199),(21,298),(0,327),(-19,299),(-9,199)],'11111f',GOLD)
        if k in ('muelsyse','shu','virtuosa','kaltsit'):
            self.patch([(-117,166),(43,255),(101,282),(80,329),(-101,226)],'f6f1df',self.accent)
            for j in range(3):self.path([(-90,189+j*9),(88,294+j*9)],self.deep,1.5)
        for s in (-1,1):
            p=m([(43,148),(85,100),(130,155),(92,191),(119,205),(8,354)])
            self.shape(cloth,p,dark,self.rim)
            self.path(p[1:],GOLD if k!='wisadel' else self.accent,2.4)
            for j in range(3):self.ellipse(GOLD,s*41,324+j*41,4,4)
            if k in ('chen','nearl2','mlynar','logos'):
                for j in range(3):
                    y=145+16*j
                    self.patch(m([(85,y),(141,y-5),(207,y+23),(175,y+42),(109,y+26)]),dark if j%2 else cloth,GOLD,2)
            if k=='nearl2':
                for i in range(6):
                    self.strand(m([(103,210),(184,199-i*14),(280+38*i,91-31*i+self.wind)]),34,'fff2c8',GOLD)
            if k=='wisadel':
                self.patch(m([(64,154),(120,109),(194,175),(131,210),(88,177)]),'b22432',INK)
                self.path(m([(106,191),(37,390)]),'d83034',12)
        self.patch([(-102,362),(98,342),(105,390),(-111,408)],'222035',GOLD)
        self.jewel(0,376,18,25,self.accent)
        self.jewel(0,164,10,19,self.accent)
        if k=='amiya':
            self.patch([(-144,158),(-110,105),(-63,135),(-22,206),(-126,174)],'2c6085','73dfff')
            self.path([(86,172),(112,227),(80,290)],'34a6d5',10)
        if k=='shu':
            for j in range(6):
                a=40+j*48
                self.stroke('694e99',16,(17,386),(62+a,453),(175+a,510+self.wind),(304+a,395+self.wind*2))
            for j in range(9):self.jewel(-80+j*20,373-j*2,6,8,'ffec97')
        if k=='kaltsit':
            self.patch([(-90,142),(-26,162),(112,327),(79,336)],'3d4e42',self.accent)
            self.path([(71,238),(71,302)],'c9fc78',6)
        if k=='texas2':
            for j in range(6):self.path([(-83,259+j*13),(78,225+j*15)],'1a1924',5)
        if k=='nearl2':
            for i in range(4):
                y=206+i*39
                self.patch([(-94,y),(0,y+35),(96,y),(85,y+37),(0,y+72),(-87,y+37)],'f2e7c9',GOLD)
                self.jewel(0,y+50,7,12,'b08962')
        if k=='wisadel':
            for i in range(3):
                self.path([(-87,235+i*33),(59,307+i*22)],INK,11)
                self.path([(-87,232+i*33),(59,304+i*22)],'973037',2)
            self.shape('e44737',[(-54,121),(31,128),(105,101),(66,172),(-10,215),(-96,158)],'581927','ff9772')
        if k=='muelsyse':
            for i in (-1,1):
                self.path([(i*95,163),(i*72,294),(i*41,362)],'647947',16)
                self.path([(i*95,163),(i*72,294),(i*41,362)],'fff39c',2)
        if k=='logos':
            for i in range(5):
                self.stroke(GOLD,2,(-114,171+i*6),(-42,230+i*8),(109,174))
    def limb(self,a,b,w1,w2,cloth,lining):
        a,b=np.array(a),np.array(b)
        v=b-a; length=max(.1,np.linalg.norm(v));d=v/length; n=np.array([-d[1],d[0]])
        self.shape(cloth,[a-d*9+n*w1,a+n*w1+d*26,b+n*w2,b+d*7,b-n*w2,a+d*9-n*w1,a-d*11],lining,self.rim,True)
        for j in range(2):
            c=b-d*(17+j*10)
            self.path([c+n*w2,c+d*5,c-n*w2],self.accent if j else GOLD,2)
        self.stroke(lining,4,a+n*w1*.7,a+v*.57,b-n*w2*.81)
    def arm(self,s,target,spread=False):
        shoulder=np.array([s*135.,192.])
        vec=np.array(target)-shoulder
        ln=np.clip(np.linalg.norm(vec),30,328)
        d=vec/max(.1,np.linalg.norm(vec))
        n=np.array([-d[1],d[0]])
        elbow=shoulder+d*ln*.51+(s if spread else -s)*n*np.sqrt(max(0,167**2-(ln*.51)**2))
        if not spread and self.key!='virtuosa':
            # Bent arms foreshorten in the image plane as the hand comes forward.
            elbow=shoulder+[s*(73+abs(vec[0])*.27),135+27*sin(self.f*.041+s)]
        if self.key=='amiya' and not self.beat:
            elbow=shoulder+[s*58,147]
        wrist=shoulder+d*ln
        if self.key in ('shu','muelsyse'):
            tail=elbow+[s*(53+self.wind),197]
            p=[shoulder,elbow,wrist,wrist+[s*24,133],tail,shoulder+[s*10,127]]
            self.shape(self.coat,p,self.deep,self.rim,True)
            for j in range(4):
                self.stroke(self.deep,4,shoulder+[0,32+j*13],tail-[0,j*19],wrist+[0,50+j*10])
            for i in range(10):
                u=elbow+(wrist-elbow)*i/10+[0,84+10*sin(i)]
                self.ellipse(GOLD,*u,5,11,23*i)
        else:
            self.limb(shoulder,elbow,38,30,self.coat,self.deep)
            self.limb(elbow,wrist,32,21,self.deep if self.key in ('texas2','wisadel','nearl2') else self.coat,INK)
        hand='facbb6' if self.key in ('shu','muelsyse','kaltsit','virtuosa','logos') else '292438'
        palm=wrist+(wrist-elbow)*.093
        self.ellipse(hand,*palm,24,22)
        if not spread and hand!='facbb6':self.fist(palm)
        if spread:
            a=(wrist-elbow)/max(1,np.linalg.norm(wrist-elbow))
            b=np.array([-a[1],a[0]])
            for i in range(5):
                start=palm+b*(i-2)*8
                end=start+a*[31,52,56,52,40][i]+b*(i-2)*8
                self.stroke(hand,12,start-a*10,(start+end)*.5+b*3,end)
        return palm
    def fist(self,p):
        for i in range(4):
            u=p+[-13,8*i-12]
            self.ellipse('221e2e',*u,17,6,-8)
            self.path([u+[-10,-3],u+[8,-4]],'b69683',1.4)
    def instrument(self):
        phase=self.f*.083
        # Fitted cello outline, bridge, pegs, strings and moving bow.
        self.arm(1,(109,103+21*sin(phase)))
        for s in (-1,1):
            p=[(14,288),(91,285),(145,338),(128,388),(97,423),(133,481),(174,518),(172,600),(123,674),(0,689)]
            self.shape('8a3928',[(s*x,y) for x,y in p]+[(0,288)],'411926',GOLD,True)
            self.stroke('ed9854',4,*[(s*x,y) for x,y in p])
            self.stroke('221527',7,(67*s,475),(84*s,464),(71*s,493),(53*s,533),(74*s,526))
        self.patch([(-38,425),(115,45),(139,50),(27,437)],'191320',GOLD)
        self.ellipse('633328',132,31,21,25)
        self.path([(-72,510),(45,510)],'deb478',13)
        self.patch([(-64,661),(-43,550),(14,550),(-28,666)],INK)
        for j in range(4):self.path([(113+j*6,58),(-32+j*10,509),(-47+j*8,622)],'e7c39b',1.7)
        left=self.arm(-1,(-200+130*sin(phase),432+26*cos(phase)))
        self.path([left,left+[558,-48]],'481f1a',10)
        self.path([left+[0,9],left+[558,-39]],'ffdcb1',3)
        self.fist(left)
        self.fist(np.array([110,107+21*sin(phase)]))
    def gesture(self):
        k=self.key;b=self.beat;f=self.f
        if k=='skadi2':return
        if k=='virtuosa':return self.instrument()
        if k=='mlynar' and b<0:
            for side in (-1,1):
                self.arm(side,(side*168,467))
            self.patch([(116,454),(307,462),(308,632),(105,612)],'201e2b',GOLD)
            self.path([(169,460),(170,422),(247,422),(248,462)],GOLD,5)
            return
        if k=='amiya' and b==0:
            self.arm(-1,(-127,248))
            self.arm(1,(127,248))
            return self.rings()
        for s in (-1,1):
            if k in ('shu','muelsyse','kaltsit','logos'):
                h=192+54*sin(f*.051+s)-s*b*111
                pt=self.arm(s,(s*(369+52*cos(f*.041+s)),h),True)
                if k=='logos' and s==1:
                    self.path([pt+[-195,181],pt+[126,-118]],'dbcfba',9)
                    self.strand([pt+[115,-108],pt+[147,-191],pt+[247,-207]],36,'a4c9ed','fff6d2')
                continue
            if k=='wisadel':
                self.arm(s,(s*(218+132*b),437-98*b+42*s))
                continue
            if s>0 and k not in ('texas2','nearl2'):
                self.arm(1,(244+79*b,431-120*b),True)
                continue
            theta=-1.13+1.68*b+.09*sin(.048*f)
            hand=self.arm(s,(s*(127+124*b),423-153*b))
            if s==1:theta=pi-theta
            v=np.array([cos(theta),sin(theta)])
            normal=np.array([-v[1],v[0]])
            if k=='nearl2':
                if s==1:continue
                self.path([hand-v*439,hand+v*784],'ffda81',15)
                self.patch([hand+v*542+normal*63,hand+v*981,hand+v*541-normal*54,hand+v*613],'fff0af',GOLD)
            else:
                w=34 if k=='mlynar' else 17
                pts=[hand-v*76,hand+v*615,hand+v*722-normal*16]
                self.path(pts,INK,w+8)
                self.path(pts,self.accent,w)
                self.path(pts,'fff6dc',w*.33)
                self.path([hand+v*41-normal*63,hand+v*56,hand+v*41+normal*61],GOLD,9)
            self.fist(hand)
    def paint(self):
        self.mane()
        self.torso()
        # Independent neck pivot, glance and breathing.
        old=self.matrix,self.origin
        a=.042*sin(self.f*.047)+.078*self.look
        self.origin=self.at((self.look*12+96*sin(a),4*sin(self.f*.082)))
        self.matrix=np.array([[cos(a),sin(a)],[-sin(a),cos(a)]])@self.matrix
        self.head()
        self.matrix,self.origin=old
        self.gesture()

        return self
