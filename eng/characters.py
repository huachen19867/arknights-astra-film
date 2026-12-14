import numpy as np
import cv2
from .camera import ease, rng
from .draw import curve, line, oval, poly, cel, draw_tapered_stroke
from .fx import glow
from .palette import OPERATORS


class Portrait:
    def __init__(self, image, key, origin, scale, angle, time):
        self.image, self.key, self.time = image, key, time
        self.origin, self.scale = np.array(origin), scale
        cosine, sine = np.cos(angle), np.sin(angle)
        self.matrix = np.array([[cosine, sine], [-sine, cosine]])*scale
        self.angle = np.degrees(angle)
        self.hair, self.shade, self.coat, self.light, self.rim = OPERATORS[key].split()
        self.ink = '100e22'
        self.wind = np.sin(time*8)*32

    def at(self, points):
        return np.asarray(points) @ self.matrix + self.origin

    def shape(self, fill, points, shadow=None, rim=None, smooth=False):
        screen = self.at(curve(points) if smooth else points)
        if shadow:
            cel(self.image, screen, fill, shadow, rim, self.ink, max(1, round(self.scale*1.65)))
        else:
            poly(self.image, screen, fill)

    def stroke(self, ink, width, *points):
        draw_tapered_stroke(self.image, self.at(points), self.scale*width, ink)

    def ellipse(self, fill, left, top, width, height, angle=0, edge=-1):
        oval(self.image, self.at((left, top)), np.array([width, height])*self.scale,
             fill, edge, self.angle+angle)

    def lock(self, points, width, fill, sheen):
        self.stroke(self.ink, width+3, *points)
        self.stroke(fill, width, *points)
        self.stroke(sheen, width*.11, *(np.array(points)+[width*.24, 0]))

    def back(self):
        dark, hair, rim = self.shade, self.hair, self.rim
        self.shape(hair, [(-96,66),(-109,-38),(-80,-106),(-14,-133),(62,-115),(103,-59),(109,57),(81,125),(0,76),(-92,131)], dark,rim,True)
        if self.key == 'mlynar':
            for side in (-1,1):
                self.shape(hair, [(side*51,-100),(side*92,-186),(side*94,-120),(side*80,-89)], dark,rim)
            return
        if self.key == 'amiya':
            for side in (-1,1):
                self.shape(hair, [(side*43,-87),(side*52,-202),(side*110,-382),(side*135,-282),(side*92,-119),(side*72,-74)],dark,rim,True)
                self.stroke('261732',30,(side*63,-98),(side*90,-219),(side*112,-350))
                self.stroke('c17274',5,(side*70,-113),(side*98,-227),(side*113,-320))
        random = rng(23)
        for side in (-1,1):
            for index in range(18):
                reach = random.uniform(260, 760)
                wave = self.wind*np.cos(index)+random.uniform(-100, 95)
                if self.key == 'chen':
                    points = [(side*48,-76),(side*102,-78),(250,-165+side*86+wave),(reach*.85,-205+wave),(reach+180,-400+wave)]
                else:
                    points = [(side*55,-93),(side*92,15),(side*145,166+wave*.3),(side*reach*.63,175+wave),(side*reach,260+wave*1.7)]
                if self.key=='skadi2':
                    points = [(side*54,-86),(side*102,52),(side*(126+wave*.3),205),
                              (side*reach*.59,300+wave),(side*reach,312+wave*2),
                              (side*(reach+185),216+wave*2+self.wind)]
                elif self.key=='shu':
                    points = [(side*52,-97),(side*87,40),(side*117,196),
                              (side*206+wave,343),(side*reach*.75,431+wave)]
                elif self.key=='amiya':
                    points = [(side*42,-89),(side*93,12),(side*120,98+wave*.36),
                              (side*reach*.55,181+wave),(side*reach,117+wave*1.8)]
                self.lock(points, random.uniform(9,47), dark if index%3==0 else hair, rim if index%5==0 else dark)

    def eye(self, side):
        female = self.key != 'mlynar'
        base = 22 if female else 14
        opened = (.35+.65*ease(self.time*2.3)) if self.key=='amiya' else 1
        if self.key=='skadi2':
            opened = .12+.08*np.cos(self.time*7)
        height = (17 if female else 8)*opened

        def eye_points(points):
            return [(side*(41+offset), base+level*height-offset*(.18 if self.key=='chen' else .08)) for offset,level in points]

        upper = eye_points([(-25,.15),(-14,-.78),(3,-1),(18,-.81),(29,-1.26),(23,-.52)])
        lower = eye_points([(17,.47),(2,.9),(-14,.7),(-25,.15)])
        self.shape('fff2df', upper+lower, smooth=True)
        self.shape('b998a8', upper+eye_points([(14,-.48),(-5,-.46),(-25,.15)]))
        if height > 5:
            center = side*39-4
            iris = {'amiya':'26cfff','chen':'fa4534','shu':'fabd39','mlynar':'c6883b','muelsyse':'71eac2'}[self.key]
            top = base-1+(1-opened)*6
            self.ellipse('170f29',center,top,height*.83,height)
            self.ellipse(iris,center,top+height*.24,height*.66,height*.67)
            self.ellipse('20203e',center,top-height*.21,height*.62,height*.63)
            self.ellipse('0a0a22',center,top,height*.29,height*.62)
            self.ellipse('fffef1',center-5,top-height*.46,3.8,3)
            self.ellipse('ffffe2',center+5,top+height*.53,1.9,1.7)
            if self.key=='amiya':
                for index in range(7):
                    left = center-8+index*2.5
                    self.shape('ff944d',[(left,top+5),(left+.6,top-3-index%3*2),(left+2,top+4)])
                self.stroke('fff4b7',1.6,(center-10,top+3),(center,top+1),(center+11,top+2))
        self.stroke(self.ink, 5.8 if female else 3.4,*upper[:-1])
        self.stroke(self.ink, 1.4,*lower)
        self.stroke(self.ink, 2.6,*eye_points([(18,-.67),(25,-.81),(32,-1.6)]))
        brow = -1 if self.key in ('chen','mlynar') else 1
        self.stroke(self.shade,4.5,(side*13,base-23-brow*7),(side*42,base-33),(side*71,base-27))
        self.stroke('b86570',1.2,(side*17,base-13),(side*37,base-21),(side*57,base-19))
        if not female:
            self.stroke('945969',1.6,(side*23,28),(side*44,30),(side*60,24))

    def face(self):
        male = self.key=='mlynar'
        jaw = 60 if male else 47
        skin = 'e4ad8d' if male else 'ffd3bb'
        self.shape(skin,[(-84,-41),(-80,32),(-jaw,77),(-6,106),(11,104),(jaw+7,73),(82,30),(81,-49),(0,-100),(-84,-41)],'cd807e',self.rim,True)
        self.shape('e9a598',[(-78,-21),(-59,48),(-58,9),(-28,-11),(-20,12),(8,-21),(36,1),(52,-9),(81,33),(77,-59),(-65,-65)])
        for side in (-1,1):
            self.eye(side)
            for mark in range(4):
                self.stroke('eb9a90',1,(side*(49+mark*4),47),(side*(54+mark*4),42))
        self.shape('ce8076',[(-3,36),(-9,55),(0,58),(-5,53)])
        self.stroke('fffbe1',2.2,(-6,48),(-3,45),(-2,39))
        if self.key=='skadi2':
            self.ellipse('792542',-4,76,11,4+3*np.sin(self.time*32))
        else:
            self.stroke('793c4d',2.4,(-21,76),(-5,73),(5,74),(16,75))
        self.stroke('fff6df',2,(-10,81),(-3,82),(4,81))
        hair, dark, rim = self.hair,self.shade,self.rim
        sheen = {'amiya':'b07070','chen':'5865ac','mlynar':'fff4ba','shu':'4ca198','skadi2':'ffffff','muelsyse':'fffff1'}[self.key]
        for side in (-1,1):
            for index in range(4):
                length = (92 if male else 182)-index*27
                self.lock([(side*34,-119),(side*(77+index*5),-72),(side*(93-index*5),8),(side*(89+index*6)+self.wind*.27,length)],21-index*3,hair,sheen)
        bangs = [(-97,20),(-77,44),(-62,-7),(-28,15),(-9,53),(14,-5),(36,-19),(65,9),(82,55),(105,19)]
        for index,(left,top) in enumerate(bangs):
            if male:
                left += 11
                top += 4 if index in (2,4,7) else -29
            root = 21 if male else -22
            points = [(root,-126),(.49*left+root*.5,-106),(left*.91-8,-62),(left+self.wind*.09,top)]
            self.lock(points, 31 if index%3 else 24, hair, sheen)
            self.stroke(dark,2,*points[1:])
            if male:
                self.lock([(11,-120),(left*.75,-95),(left+10,-48),(left+28,top-6)],13,hair,sheen)
                self.stroke('ae6954',1.1,(left*.5,77),(left*.5+1,80),(left*.5+2,82))
        for index in range(-8,9):
            left = index*10
            level = -84+index*index*.39
            self.stroke(sheen,3+index%4,(left-8,level+6),(left,level),(left+5,level+index%3))
        if self.key in ('chen','shu'):
            for side in (-1,1):
                horns = [(side*55,-79),(side*83,-143),(side*78,-201),(side*96,-156),(side*140,-182),(side*98,-127),(side*83,-78)]
                self.shape('303052' if self.key=='chen' else '987341',horns,'151225',rim)
                self.stroke(rim,4,horns[0],horns[1],horns[2])
                self.ellipse('ffcb5b',side*84,-96,18,5,side*27,2)
        if self.key=='skadi2':
            for index in range(8):
                self.ellipse('981138',-78+index*5,-66+index%3*8,12,6,index*47)
            self.ellipse('ff685e',-61,-59,5,5)
        if self.key=='amiya':
            for offset in (0,10):
                self.stroke('f6c5a1',4,(62,-54+offset),(82,-46+offset),(99,-43+offset))

    def siren(self):
        scarlet, velvet, lace = 'ac0832', '420a28', '190f26'
        for index in range(13):
            side = (-1)**index
            reach = 160+index*39
            wave = 50*np.sin(self.time*8+index)
            train = [(side*76,337),(side*reach*.6,493+wave),(side*reach,466+wave),
                     (side*(reach+130),401+wave),(side*reach,688+wave),(side*110,883),(0,745)]
            self.shape(scarlet if index%3 else lace,train,velvet,'ff5264',True)
            self.stroke('ef2946',6,*train[:4])
        self.shape('f8cabc',[(-35,53),(34,65),(45,134),(148,165),(132,258),(-134,261),(-148,165),(-46,134)],'b95770','ffe7d7')
        self.shape(lace,[(-40,110),(41,109),(42,130),(0,149),(-42,129)])
        self.shape(scarlet,[(-136,178),(-51,199),(0,241),(64,190),(130,171),(86,363),(149,510),(0,794),(-170,540),(-86,351)],velvet,'ff6677',True)
        for side in (-1,1):
            for index in range(7):
                left = side*(11+index*15)
                self.shape(lace,[(left,224-index*6),(left+side*27,167-index*4),(left+side*20,213-index*4),(side*36,310)])
                self.stroke('ee4260',4,(left,237-index*6),(left*.7,360),(left*2,560+index*21))
            self.stroke('fff1c4',2,(side*67,146),(side*42,179),(0,201))
        for index in range(6):
            level = 287+index*17
            self.stroke('ffb47d',3,(-31,level),(0,level+10),(31,level+21))
            self.stroke('ffb47d',3,(31,level),(0,level+10),(-31,level+21))
        self.ellipse('ff3052',0,145,8,13)
        self.shape(scarlet,[(-113,160),(-183,149),(-232,234),(-211,376),(-141,420),(-84,355),(-77,260)],velvet,'ff6972',True)
        self.shape(lace,[(-189,356),(-144,384),(13,249),(-35,216),(-128,276)],'351736','ff5680',True)
        self.shape('ffd8c6',[(-44,226),(-13,182),(25,153),(17,177),(53,166),(38,192),(2,227),(-12,248)],'c57887','fff3eb')
        self.shape(scarlet,[(112,170),(170,178),(229,304),(387,282),(353,452),(195,425),(128,331)],velvet,'ff826d',True)
        self.shape(lace,[(199,331),(384,232),(403,271),(309,365),(219,392)],'46102b','ff4366')
        self.shape('ffe0ce',[(379,240),(389,207),(404,188),(402,214),(463,178),(435,219),(398,263)],'c07477','fff6df')
        for index in range(4):
            self.stroke('ffd8c5',8,(407,223),(447,201+index*6),(478,169+index*12))
        for index in range(21):
            self.ellipse('ee2859',-153+index*16,382+42*np.sin(index*.12),4,5)

    def body(self):
        if self.key=='skadi2':
            self.siren()
            return
        cloth, dark, trim = self.coat, '10152b', self.rim
        gown = self.key in ('skadi2','shu','muelsyse')
        if self.key=='shu' or self.key=='muelsyse':
            dark = '519699'
        if self.key=='skadi2':
            dark = '400e30'
        for side in (-1,1):
            self.shape('222338',[(side*13,434),(side*114,427),(side*175,731),(side*200,1015),(side*252,1054),(side*136,1055),(side*65,745)],'0c1022',trim)
            for index in range(5):
                reach = 190+index*81+self.wind*(index%3)
                self.shape(cloth, [(side*76,321),(side*reach*.65,533),(side*reach,710-index*48),(side*(reach-115),844-index*31),(side*53,597)],dark,trim,True)
        self.shape(cloth,[(-157,179),(-58,133),(56,133),(155,181),(113,294),(83,384),(128,499),(9,544),(-126,498),(-94,366)],dark,trim)
        self.shape('f6b299',[(-37,60),(36,69),(42,141),(79,155),(0,224),(-73,156),(-38,135)],'9a485e',trim)
        self.shape('161329',[(-41,117),(41,119),(42,135),(-41,134)])
        if not gown:
            self.shape('dbe2ef',[(-58,149),(0,196),(58,149),(0,330)],'717899',trim)
            self.shape('242137',[(-17,185),(15,185),(7,211),(20,296),(1,332),(-17,291),(-6,213)])
        for side in (-1,1):
            def mirror(points):
                return np.array(points)*[side,1]
            if gown:
                self.shape(cloth,mirror([(113,163),(189,199),(294,253),(409,184+self.wind),(482,345),(352,483),(196,390),(105,270)]),dark,trim,True)
                for index in range(4):
                    self.stroke(trim,3,*mirror([(138,224),(272,304+index*22),(403,251+index*39)]))
                self.shape('ffceb2',mirror([(389,200+self.wind),(426,143+self.wind),(459,126+self.wind),(441,153+self.wind),(491,144+self.wind),(455,176+self.wind),(416,207+self.wind)]),'cf7f78',trim)
            else:
                self.shape(cloth,mirror([(118,175),(191,191),(242,325),(218,496),(148,480),(130,308),(94,255)]),dark,trim)
                self.shape('344061',mirror([(103,156),(173,163),(216,211),(137,191)]),dark,'ebb972')
                for index in range(3):
                    self.stroke('f4cf8c',4,*mirror([(157,228+index*10),(180,238+index*10),(203,223+index*10)]))
            self.shape(cloth,mirror([(43,157),(94,109),(122,186),(91,202),(117,223),(1,360)]),dark,trim)
            self.stroke('e7b765',4,*mirror([(94,113),(118,184),(91,204),(114,224),(3,352)]))
            for index in range(4):
                self.ellipse('f3ba67',side*33,343+index*39,5,5)
        self.shape('1b172e',[(-96,377),(99,358),(101,389),(-103,412)],dark,trim)
        self.shape('ffce72',[(-20,365),(21,362),(23,397),(-19,400)],'a26539',trim)
        self.shape(self.light,[(0,155),(14,176),(0,200),(-14,176)],dark,trim)
        if self.key=='shu':
            self.shape('17625f',[(-94,355),(92,339),(97,399),(-103,416)],'163249','ffdd75')
            for index in range(9):
                left = index*22-89
                self.shape('fcd775',[(left-8,381),(left,368),(left+8,379),(left,390)])
            for side in (-1,1):
                for index in range(5):
                    self.stroke('267d76',6,(side*(170+index*13),235+index*8),(side*280,359+index*9),(side*401,297+index*15))
                for index in range(12):
                    self.ellipse('e9ae38',side*(185+index*14),297+67*np.sin(index*.24),6,14,side*index*8)
            for index in range(4):
                self.stroke('16635c',19,(32,386),(87+index*25,495),(212+index*43,539+self.wind),(379+index*33,488))
        if self.key=='mlynar':
            self.shape('231d2a',[(155,470),(387,432),(419,602),(182,645)],'0d0d1c','ffca6b')
            line(self.image,self.at([(219,461),(220,419),(295,406),(306,445)]),'e1ae65',5)
            self.stroke('d49d5c',4,(164,534),(273,514),(396,493))
        if self.key=='chen':
            cv2.putText(self.image,'L.G.D.',tuple(np.int32(self.at((121,287)))),0,.47*self.scale,(221,217,171),2,cv2.LINE_AA)

    def rings(self):
        for side in (-1,1):
            rise = 40*(1-ease(self.time*2))+side*10
            base = 182+rise
            self.shape('ffd1b4',[(side*72,base),(side*141,base-13),(side*151,base+49),(side*94,base+100),(side*69,base+61)],'bf6b74',self.rim,True)
            for index in range(5):
                left = side*(74+index*17)
                top = base-[21,57,69,58,39][index]
                lean = side*((index-2)*7-6)
                self.shape('f9c1a2',[(left-8,base+14),(left+lean*.62-7,top+17),(left+lean-7,top),(left+lean,top-6),(left+lean+6,top),(left+lean*.62+8,top+22),(left+9,base+13)],'b76a77','ffebc1',True)
                self.ellipse('ffdfc5',left+lean,top+4,4,7,-lean*.6)
                self.stroke('bf756d',1.5,(left+lean*.65-6,top+19),(left+lean*.65,top+18),(left+lean*.65+5,top+19))
                ring = left+lean*24/(base+12-top)
                self.ellipse('0d1c39',ring,base-13,10,6,0,5)
                if self.time>.08+index*.06:
                    self.ellipse('38cfff',ring,base-13,10,5,0,4)
                    self.ellipse('dcffff',ring,base-13,10,5,0,1)
            glow(self.image,self.at((side*102,base-11)),(201,85),'0979ac' if self.time>.36 else '05243a')

    def paint(self):
        self.back()
        self.body()
        self.face()
        if self.key=='amiya':
            self.rings()
        return self


def sword(hero, tip):
    image = hero.image
    grip = hero.at((-172,325))
    direction = np.array(tip)-grip
    length = np.linalg.norm(direction)
    forward = direction/length
    normal = forward[::-1]*[-1,1]
    broad = hero.key=='mlynar'
    width = 48 if broad else 23
    light = 'ffb639' if broad else 'ff1736'
    def blade(points, ink, edge=None):
        poly(image, [grip+forward*along+normal*across for along,across in points],ink,edge)
    blade([(-126,-12),(74,-12),(74,12),(-126,12)],'242036','ecc080')
    blade([(57,-width),(length-99,-width*.65),(length,0),(length-108,width*.74),(57,width)],light,'fff5b7')
    blade([(60,-width*.65),(length,0),(62,4)],'fffee1')
    blade([(25,-104),(69,-58),(80,0),(68,70),(22,108),(45,28),(33,0)],'c98748','fff5c2')
    hero.shape('262036',[(-157,186),(-205,244),(-222,321),(-187,359),(-142,354),(-128,315),(-149,285)],'0e1021','ffe3a0')
    for index in range(4):
        hero.stroke('976460',3,(-200,310+index*9),(-179,315+index*9),(-159,307+index*9))


def muelsyse(image, origin, scale, time):
    water = image.copy()
    Portrait(water,'muelsyse',np.array(origin)+[358,22],scale,-.13,time).paint()
    rows = np.arange(len(image))
    offset = np.int32(np.sin(rows*.055+time*25)*9)
    water = water[rows[:,None],(np.arange(image.shape[1])+offset[:,None])%image.shape[1]]
    cv2.addWeighted(image,.64,water,.36,0,dst=image)
    Portrait(image,'muelsyse',origin,scale,.05,time).paint()
    for left,top,size in rng(78).uniform((0,0,3),(1920,1080,28),(78,3)):
        center = (left,(top-time*420)%1080)
        for index,ink in enumerate(('ff94bc','ffe69d','5deee8','99a3ff')):
            oval(image,(left,center[1]+index),(size,size*1.18),ink,1)
        oval(image,(left-size*.4,center[1]-size*.55),(size*.22,size*.16),'ffffff')
