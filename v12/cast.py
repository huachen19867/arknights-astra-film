import os
import sys
from pathlib import Path
from math import sin, cos, pi
import numpy as np

sys.dont_write_bytecode = True
os.environ.setdefault('NUMBA_CACHE_DIR',str(Path(__file__).parent/'cache'))
sys.path.insert(0, r'd:\AI\Codex\Zaqizaba\.references\noroi-iwai')
from jj import (head3, figure, fig_pose, fig_body, fig_smear, hands, ink, kit, sumi,
                manga, fx_act, fx_flash, fx_fire, fx_break, comp, cam, paint)
if __package__:
    from .props import Pen, ellipse, mon3tr, runes, prop, INK, GOLD, WHITE
else:
    from props import Pen, ellipse, mon3tr, runes, prop, INK, GOLD, WHITE

CAST = {
    'amiya': ('784640','422b36','c88263','188aaa','80fcff','25354c','rain',.142,.025,2.6),
    'chen': ('27264e','12132d','515184','b02140','ff3648','191d32','fire',.092,.096,3.7),
    'mlynar': ('e5bb7d','966451','ffe7a9','a46828','ffce72','34333e','gold',.067,.012,1.03),
    'nearl2': ('efc476','af6952','fff2bb','cf8127','ffcf54','eee5d8','gold',.107,.078,3.4),
    'texas2': ('333448','141623','676785','755181','9bcaff','25273b','storm',.081,.047,3.2),
    'skadi2': ('e8e5ef','9391aa','ffffff','b52b4a','f3395c','962340','abyss',.093,-.028,4.2),
    'virtuosa': ('292636','12131e','58526a','594276','deb578','f4ede7','autumn',.102,-.012,4.1),
    'shu': ('ede9dc','8cabb1','fff8e4','56886d','69e4cd','e8f2ea','jade',.102,.008,3.65),
    'muelsyse': ('e4e8ba','82a89d','fff8ce','b58b35','99ffdf','edf6ef','dawn',.135,.014,3.5),
    'kaltsit': ('d6e6db','749686','f6fff0','248c65','a8fa76','e8eee9','jade',.078,.063,1.28),
    'logos': ('53566a','272738','9495a6','bf6977','8bfaff','222235','cosmos',.076,.057,1.48),
    'wisadel': ('e7d9df','9c6270','fff4f1','c82b39','ff417f','592031','fire',.119,.087,2.15)}


class OperatorHead(head3.Head):
    def __init__(self,name):
        self.name = name
        self.young = name in ('amiya','muelsyse')
        self.adult = name in ('logos','mlynar')
        factor = 1.07 if self.young else .94 if self.adult else 1
        super().__init__(a=[(height,width*factor*(.9 if height<-.6 and not self.young else 1))
                            for height,width in head3.DEF['a']])

    def draw(self,cel,frame,open=0,gaze=0,blink=0,wind=0):
        name = self.name
        hair,shade,shine,iris,accent,coat = ['#'+val for val in CAST[name][:6]]
        mood,wide,slant,length = CAST[name][6:]
        pen = self.s*.012
        swing = wind+.045*sin(frame*.16)
        def fill(path,color,width=1,alpha=1):
            cel.fill(path,color,alpha)
            if width:
                kit.outline(cel,path,width*pen,INK,tremor=.04)
        def stroke(path,color=INK,width=1):
            cel.line(path,pen*width,color,tremor=.04)
        def lock(points,color,bend=.06,lit=shine):
            start,tip,end = self.P3(points)
            path = kit.spike(start,tip,end,.076,bend)
            fill(path,color,.79)
            fill(kit.spike(start*.75+end*.25,tip*.72+end*.28,start*.53+end*.47,.02,bend),lit,0,.52)
            stroke(path[:10],lit,.65)
        for side in (-1,1):
            for idx in range(6):
                root = side*(.12+idx*.109)
                lag = swing+.105*sin(frame*.13-idx*.58)*length
                tip = root*1.39+lag+wind*length
                if name in ('chen','nearl2'):
                    tip += side*(.76 if name=='chen' else .23)+.35*length
                lock([(root-.17,.41,-.18),(tip,-length+idx*.082,-.32),(root+.17,.41,-.18)],
                     shade if idx<4 else hair,-side*.13,accent if name=='shu' else shine)
        skull = self.skull()
        fill((skull-[self.cx,self.cy])*[1+.16*abs(self.yaw),1]+[self.cx,self.cy],hair)
        for side in (-1,1):
            def ear(points):
                return self.P3([(side*xx,yy,depth) for xx,yy,depth in points])
            if name in ('amiya','mlynar','nearl2','kaltsit','texas2'):
                height = dict(amiya=2.36,kaltsit=1.29,texas2=1.39).get(name,1.58)
                tip = .89+side*.045*sin(frame*.12)
                if name=='amiya':
                    tip += side*.14
                outer = ear([(.28,.68,.02),(.44,1,.0),(tip-.07,height,-.12),(tip+.09,height-.19,-.13),(.78,.91,0),(.63,.53,.1)])
                if name in ('mlynar','nearl2'):
                    outer = ear([(.28,.68,.02),(.44,1.07,0),(tip,1.79,-.1),(.79,1.13,0),(.63,.53,.1)])
                    fill(outer,shade)
                    fill(ear([(.4,.78,.08),(tip-.055,1.57,-.07),(.68,.77,.07)]),'#785048')
                    fill(ear([(.39,.71,.1),(.54,1.1,.1),(.53,.91,.1),(.74,1.32,.02),(.63,.89,.1),(.72,.98,.1),(.6,.65,.1)]),'#fff1cd')
                    stroke(outer[1:3],shine,1.6)
                    continue
                fill(ink.spl(outer,closed=True,corners=(2,)),shade)
                fill(ear([(.43,.74,.08),(tip,height-.14,-.07),(.68,.77,.07)]),'#573947')
                stroke(outer[1:4],shine,1.6)
                if name=='kaltsit':
                    fill(ear([(.54,1.09,0),(tip,1.36,-.12),(.86,1.04,0)]),INK)
            elif name in ('chen','shu','wisadel','logos'):
                tone = '#24675c' if name=='shu' else '#241b2a'
                for idx in range(3 if name=='logos' else 1):
                    extent = 1.42 if name=='logos' else 1.05 if name=='wisadel' else .91
                    top = .69-idx*.24 if name=='logos' else 1.46 if name=='shu' else 1.3
                    contour = ear([(.43,.58,.1),(.72,.83,.03),(extent,top,-.23),(.91,.83,-.13),(1,.89,-.1),(.75,.47,.06)])
                    fill(ink.spl(contour,closed=True,corners=(0,2,3,4)),tone)
                    stroke(contour[:3],GOLD if name=='shu' else '#995365',2)
                if name=='chen':
                    fill(ear([(.56,.66,.18),(.86,.93,.08),(.84,.69,.15),(1.06,.58,.08),(.67,.52,.23)]),accent)
            elif name=='muelsyse':
                fill(ear([(.53,-.08,.14),(1.26,.29,-.18),(.92,-.16,.02),(.56,-.38,.15)]),'#efbfaf')
                stroke(ear([(.61,-.16,.16),(1.13,.2,-.09),(.78,-.17,.13)]),'#b67c75')
            if name=='virtuosa' and side==1:
                stroke(self.P3([(1.04*cos(theta),1.31+.12*sin(theta),.69*sin(theta)) for theta in np.linspace(0,2*pi,80)]),INK,3)
        face = self.face(.71)
        fill(face,'#ebc9b8' if not self.adult else '#e4bea9')
        cel.ctx.save(); cel._path(face); cel.ctx.clip()
        fill(self.P([(-.76,.57),(.74,.67),(.74,-.65),(.54,-.42),(.49,.06),(.29,-.035),(.19,.13),(-.04,-.09),(-.12,.14),(-.48,-.025),(-.72,-.54)]),'#63517a',0,.28)
        for side in (-1,1):
            def eye(coords):
                return self.P([(side*xx,yy) for xx,yy in coords])
            height = wide*max(.01,1-blink)
            upper = [(.128,-.095),(.23,height-.08),(.405,height-.077+slant*.55),(.535,height*.63-.08+slant)]
            lower = [(.49,-.1-height*.48+slant),(.34,-.09-height*.82+slant*.4),(.19,-.102-height*.41)]
            socket = ink.spl(eye(upper+lower),closed=True,corners=(0,3))
            if blink<.94:
                fill(socket,'#fff8f2',0)
                cel.ctx.save(); cel._path(socket); cel.ctx.clip()
                center = (.337+side*gaze,-.078+slant*.38)
                radius = .108 if self.young else .089
                def oval(dx,dy,rx,ry,color):
                    fill(eye(ellipse((center[0]+dx,center[1]+dy),rx,ry)),color,0)
                oval(0,0,radius,wide*1.24,INK)
                oval(0,-.015,radius*.84,wide,iris)
                glow = '#ffce69' if name in ('wisadel','texas2','shu','mlynar','nearl2') else accent
                oval(0,-wide*.58,radius*.68,wide*.39,glow)
                oval(0,.024,radius*.4,wide*.79,INK)
                fill(eye(upper+[(.54,center[1]),(.12,center[1])]),INK,0,.34)
                oval(-side*.038,.029,.023,.024,WHITE)
                oval(side*.043,-.036,.011,.012,WHITE)
                cel.ctx.restore()
            stroke(ink.spl(eye(upper+[(.588,upper[-1][1]+.043)])),INK,2.65)
            stroke(ink.spl(eye(lower[:2])),INK,.84)
            stroke(ink.spl(eye([(.112,.106),(.31,.161+slant),(.536,.152+slant)])),shade,2.1)
            if self.adult:
                stroke(eye([(.32,-.21),(.49,-.18)]),'#af7d7c',.83)
        stroke(self.P([(.009,-.24),(-.027,-.364),(.023,-.38)]),'#a9696a',1.1)
        smile = .067 if name=='wisadel' else .017 if self.young else -.012
        mouth = [(-.155,-.606),(-.023,-.593),(.085,-.603),(.16,-.606+smile)]
        if open>.025:
            fill(self.P(mouth+[(.07,-.61-.15*open),(-.079,-.61-.14*open)]),'#803c4a')
        stroke(ink.spl(self.P(mouth)),INK,1.13)
        stroke(self.P([(-.044,-.687),(.05,-.687)]),'#d29990')
        if name=='mlynar':
            for idx in range(23):
                xx = (idx-11)*.034; yy = -.923+abs(xx)*.51+.058*sin(idx*4)
                stroke(self.P([(xx,yy),(xx+.009,yy+.035)]),'#876960',.76)
        cel.ctx.restore()
        for side in (-1,1):
            for idx in range(3):
                xx = side*(.611+idx*.036)+self.yaw*.19
                lock([(xx-.098,.47,.32),(xx*1.24+swing,-.52-idx*.25,.26),(xx+.098,.46,.28)],hair,side*.084)
            if name=='muelsyse':
                for idx in range(3):
                    fill(ear([(.53,.47,.54),(.74+idx*.08,.83-idx*.18,.42),(.69,.41,.52)]),GOLD,.6)
        cap = self.P3([(-.79,.17,.28),(-.74,.62,.26),(-.48,.94,.16),(-.05,1.075,.08),(.47,.96,.18),(.74,.66,.27),(.8,.16,.28),(.46,.38,.5),(0,.55,.63),(-.47,.4,.5)])
        fill(ink.spl(cap,closed=True,corners=(0,6)),hair,.9)
        part = .1 if self.adult else -.28 if name in ('chen','texas2','nearl2') else -.095
        for idx in range(9):
            xx = (idx-4)*.155
            tip = xx+.098*sin(idx*7+frame*.07)+swing*.45
            low = .19+.135*sin(idx*8.4)-abs(xx)*.11
            if self.adult:
                tip += .127*np.sign(xx-part); low += .14
            if name=='wisadel':
                tip += .15*sin(idx*4); low -= .07
            depth = .79-.74*xx**2
            if name=='virtuosa':
                fill(self.P3([(xx-.105,.73,depth*.58),(xx-.088,.114,depth),(xx+.081,.12,depth),(xx+.105,.7,depth*.58)]),hair,.51)
            else:
                lock([(xx*.69+part*.37-.18,.81-.35*xx**2,.39),(tip,low,depth),(xx*.69+part*.37+.17,.84-.35*xx**2,.36)],hair,.105*(xx-part))
        crown = self.P3([(-.73,.48,.35),(-.59,.83,.26),(-.23,1.015,.14),(.16,1.035,.15),(.59,.82,.27),(.73,.47,.35),(.37,.65,.54),(-.15,.72,.56)])
        fill(ink.spl(crown,closed=True,corners=(0,5)),hair,0)
        for idx in range(6):
            xx = (idx-2.5)*.196
            stroke(ink.spl(self.P3([(xx*.48,.99-abs(xx)*.22,.26),(xx,.77-abs(xx)*.17,.49),(xx*1.17,.56-abs(xx)*.34,.57)])),shine,.64)
        if name=='skadi2':
            hat = Pen(cel,(self.cx,self.cy),self.s,self.roll-.13)
            hat.fill([(-1.63,-.56),(-.88,-.93),(-.6,-1.4),(.64,-1.39),(.91,-.91),(1.71,-.58),(.6,-.51)],'#172531')
            hat.line([(-1.53,-.56),(-.27,-.74),(1.66,-.58)],accent,.067)
            hat.fill([(.53,-.74),(1.21,-1.53),(.96,-.87),(1.42,-.99),(.83,-.66)],'#992538')


POSES = {
    'amiya': (.25,.22,.28,-.14,-.12,-.63), 'chen': (.31,-.09,.46,-.38,.16,-.15),
    'mlynar': (.33,-.19,.24,-.13,-.07,-1.38), 'nearl2': (.42,-.24,.18,-.61,.11,-1.13),
    'texas2': (.43,-.19,.4,-.37,-.13,-1.14), 'skadi2': (.36,.07,.29,-.31,.08,-1.22),
    'virtuosa': (.32,-.16,.18,-.23,.04,-.06), 'shu': (.39,-.14,.4,-.18,-.12,-1.37),
    'muelsyse': (.38,.15,.23,-.47,.09,-1.55), 'kaltsit': (.16,-.34,.24,-.52,-.06,-1.3),
    'logos': (.31,.11,.48,-.35,.14,-1.07), 'wisadel': (.35,-.18,.25,-.43,-.16,-.74)}


class OperatorFig:
    def __init__(self,name):
        self.name = name
        self.head = OperatorHead(name)
        self.fig = figure.Fig('nanami' if self.head.adult else 'nobara',body=dict(heads=7.8 if self.head.adult else 7.1))

    def draw(self,cel,frame,center,size,yaw=0,wind=0,guard=False,open=0,blink=0,gaze=0,pose=None,pitch=0,roll=0,blade=None,held=True,rings=10):
        name = self.name
        accent,coat = ['#'+val for val in CAST[name][4:6]]
        reach,up,left,down,lean,angle = POSES[name]
        beat = sin(frame*.143)
        rig = self.fig.pose(pose or dict(hR=(reach,.52,up+.055*beat),hL=(left,.49,down-.07*beat),
                                         cst=(4,0,12*sin(frame*.075)))).skel(frame)
        pen = Pen(cel,center,size,lean+.025*beat)
        fill,line = pen.fill,pen.line
        def project(point):
            xx,depth,zz = (point-rig.head)*1.84/rig.hh
            return np.array([-xx-depth*.08,-zz])/(1-.054*depth)
        trim = dict(mlynar='#315088',chen=GOLD,nearl2=GOLD,shu=GOLD,kaltsit='#21574c',
                    texas2=WHITE,virtuosa=GOLD,logos=GOLD).get(name,accent)
        shadow = '#9293a2' if coat.startswith(('#e','#f')) else '#151627'
        if name=='kaltsit':
            mon3tr(pen,frame)
        if name=='logos':
            runes(Pen(cel,pen.at((-2.39,.27)),size,.44),frame)
        waist = project(rig.pel)[1]
        for side,sign in [('R',-1),('L',1)]:
            knee,foot = project(rig.kn[side]),project(rig.an[side])
            hem = sign*(2.12+.37*beat)+wind*2
            fill([(sign*1.27,1.71),(hem,waist+.47),(hem+sign*.84,waist+2.6),
                  (sign*.91,waist+1.26),(0,waist+.58)],WHITE if name=='nearl2' else coat)
            line([(sign*1.32,1.8),(hem,waist+.47),(hem+sign*.84,waist+2.6)],trim,.076)
        pelvis = project(rig.pel)
        for side,sign in [('R',-1),('L',1)]:
            hip,knee,foot = [project(joints[side]) for joints in (rig.hip,rig.kn,rig.an)]
            line([(0,waist-.55),pelvis,hip,knee,foot,foot+[sign*.48,.16]],INK,1.02)
            line([hip,knee,foot],shadow,.55)
            line([knee+(foot-knee)*.22+[-.34,0],knee+(foot-knee)*.22+[.34,0]],trim,.073)
        fill([(-.37,.54),(-.41,1.26),(-1.42,1.76),(-.94,3.98),(-1.19,waist),
              (1.19,waist),(.94,3.98),(1.42,1.76),(.41,1.26),(.37,.54)],coat)
        fill([(-.35,.58),(-.37,1.29),(0,1.88),(.39,1.27),(.32,.57)],'#ba8178')
        fill([(-.53,1.32),(0,1.65),(.5,1.32),(0,3.45)],INK if name!='mlynar' else WHITE)
        if name=='muelsyse':
            line([(-.42,1.12),(0,1.2),(.42,1.12)],INK,.14)
        if name=='mlynar':
            fill([(0,1.58),(-.16,1.82),(0,3.04),(.16,1.82)],trim)
        for sign in (-1,1):
            def mirror(points):
                return np.array(points)*[sign,1]
            fill(mirror([(.32,1.33),(.79,.93),(1.1,1.65),(.81,1.89),(1,2.02),(.09,3.22)]),shadow)
            line(mirror([(.78,.97),(1.1,1.65),(.81,1.89),(1,2.02),(.09,3.22)]),trim,.044)
            for idx in range(4):
                fill(ellipse((sign*.32,3.05+idx*.4),.045,.056),trim)
            fill(mirror([(1.22,2.35),(.63,3.65),(1,3.41),(.42,4.26),(1.1,3.95)]),shadow,0,.6)
            if name=='nearl2':
                fill(mirror([(.06,2.52),(.66,1.91),(1.22,2.23),(.99,3.15),(.18,3.5)]),'#fff5ce')
                line(mirror([(.05,2.59),(.61,2.17),(1.17,2.27),(.13,3.21)]),GOLD,.092)
            if name=='shu':
                for idx in range(6):
                    base = np.array([sign*(.51+.061*idx),3.39-idx*.13])
                    fill([base,base+[sign*.21,-.21],base+[sign*.15,-.014]],GOLD,0)
            if name=='wisadel':
                fill(mirror([(.19,2.91),(1.06,1.31),(1.61,1.49),(1.16,2.12),(1.29,1.94),(.83,2.81)]),'#9c243d')
            if name in ('chen','amiya','logos'):
                line(mirror([(.92,2.51),(.56,2.72),(.56,2.94),(.91,2.75),(.92,2.51)]),trim,.039)
        if name in ('skadi2','shu','virtuosa','amiya','wisadel'):
            for idx in range(-4,5):
                tip = idx*.49+wind+.16*beat
                fill([(idx*.235,waist-.8),(tip-.43,waist+2+.35*sin(idx*5)),(tip+.38,waist+2.24),((idx+1)*.235,waist-.8)],coat)
        wrists = {}
        for side,sign in [('L',1),('R',-1)]:
            shoulder,elbow,hand = [project(joints[side]) for joints in (rig.sh,rig.el,rig.wr)]
            wrists[side] = hand
            for start,end in [(shoulder,elbow),(elbow,hand)]:
                axis = end-start
                normal = np.array([-axis[1],axis[0]])/max(.01,np.linalg.norm(axis))
                width = .61 if name=='shu' else .34
                fill([start-normal*width,start+normal*width,end+normal*width*.81,end-normal*width*.81],coat)
                fill([start-normal*width,end-normal*width*.81,end+normal*.06,start+axis*.45-normal*.21],shadow,0,.76)
                line([end-axis*.17-normal*width,end-axis*.17+normal*width],trim,.1)
                line([start+normal*width,start+axis*.61+normal*.13,start+axis*.45+normal*.29],trim,.029)
            armor = name=='nearl2'
            fill([shoulder+[-.46,.14],shoulder+[-.32,-.32],shoulder+[.26,-.39],shoulder+[.48,.22],shoulder+[0,.46]],WHITE if armor else coat)
            line([shoulder+[-.44,.14],shoulder+[0,.46],shoulder+[.48,.22]],trim,.091)
        self.head.pose(*center,size,yaw,pitch+.018*beat,roll+lean+.033*beat).draw(cel,frame,open,gaze,blink,wind)
        for side in ('L','R'):
            hand = wrists[side]
            second = side=='L'
            direction = pi-angle if second else angle
            if name=='virtuosa' and second:
                direction = .15
            if name=='skadi2' and second:
                direction = -1.44
            if not held:
                fill(ellipse(hand,.27,.29),INK)
                continue
            tool = Pen(cel,pen.at(hand),size,direction+.049*beat if blade is None else blade)
            if name=='nearl2' and not second and blade is not None and blade>1:
                end = np.array([960,914])-tool.origin
                tool = Pen(cel,tool.origin,max(size,np.linalg.norm(end)/4.55),np.arctan2(end[1],end[0])+.046)
            if name=='chen' and not second:
                for width,opacity in ((.64,.075),(.41,.14),(.27,.36)):
                    tool.line([(.28,0),(4.65,-.17)],accent,width,opacity)
            if name=='mlynar' and second:
                page = Pen(cel,pen.at(hand),size,-.19)
                page.fill([(-.81,-.98),(.02,-.79),(.98,-.95),(.82,.39),(0,.58),(-.96,.27)],'#d8c5a8')
                for sign in (-1,1):
                    for idx in range(10):
                        ypos = -.66+idx*.108
                        page.line([(sign*.08,ypos),(sign*.73,ypos-.1)],'#564852',.069 if idx==0 else .019)
            elif not second or name in ('amiya','texas2','virtuosa','skadi2'):
                if name=='amiya' and not guard:
                    for idx in range(5):
                        ring = ellipse((.24+idx*.16,-.12-idx*.024),.085,.32+.055*sin(frame*.15+idx))
                        if idx*2+int(second)<rings:
                            tool.line(ring,'#24cbff',.19,.32)
                            tool.line(ring,'#aaffff',.052)
                        else:
                            tool.line(ring,'#405878',.04)
                elif not (name=='amiya' and second):
                    prop(name,tool,frame,accent,second,guard)
            metal = name=='mlynar' and not second
            fill(ellipse(hand,.263,.29),'#946439' if metal else INK)
            for idx in range(4):
                fill(ellipse(hand+[(idx-1.5)*.103,-.09+.04*sin(idx)],.071,.177),GOLD if metal else '#504558')
