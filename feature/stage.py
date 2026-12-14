"""Cast blocking and the foreground passes. Input clips contain only scenery."""
from .actor import Actor,STYLES
from cut.common import *
from cut.last import droplet
from eng.fx import finish
from eng.draw import draw_tapered_stroke
CAST={3:'amiya',6:'chen',7:'chen',8:'amiya',10:'mlynar',11:'mlynar',12:'mlynar',13:'nearl2',15:'texas2',17:'skadi2',18:'virtuosa',19:'shu',21:'muelsyse',24:'kaltsit',25:'logos',26:'wisadel',27:'amiya'}
ORDER=[CAST[k] for k in [3,6,12,13,15,17,18,19,21,24,25,26]]
NAMES=['阿米娅','陈','玛恩纳','耀骑士临光','缄默德克萨斯','浊心斯卡蒂','塑心','黍','缪尔赛思','凯尔希','逻各斯','维什戴尔']
ROMAN=['AMIYA',"CH’EN",'MŁYNAR','NEARL','TEXAS','SKADI','VIRTUOSA','SHU','MUELSYSE',"KAL’TSIT",'LOGOS','WIŠ’ADEL']
@lru_cache(12)
def tag(key):
    i=ORDER.index(key)
    canvas=Image.new('RGBA',(560,119))
    d=ImageDraw.Draw(canvas)
    for words,y,size in [(NAMES[i],0,45),('  '.join(ROMAN[i]),71,18)]:
        d.text((16,y),words,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',size),fill='#fffaea',stroke_width=1,stroke_fill='#342d39')
    d.rectangle((0,10,3,96),fill='#'+STYLES[key][-1])
    return np.asarray(canvas)
def nameplate(im,key,f):
    a=ease(f/11)*ease((76-f)/12)
    if a<=0:return
    u=106-int(32*(1-a))
    part=im[872:991,u:u+560]
    tile=tag(key)
    part[:]=blend(part,tile[:,:,2::-1],tile[:,:,3].astype('f')*(a/255))
def monolith(im,f):
    # Broken obsidian pinions unfurl behind the medic.
    q=ease((f-12)/46)
    if q<=0:return
    r=rng(66)
    for side in (-1,1):
        for j in range(17):
            a=-1.33+j*.097+sin(j*.53+f*.053)*.11
            start=np.array([1050+side*172,520+j*14])
            l=q*r.uniform(635,1146)
            v=np.array([side*cos(a),sin(a)])
            m=np.array([-v[1],v[0]])
            tip=start+v*l
            bend=start+v*l*.52+m*44
            poly(im,[start,bend-91*m,tip,bend+m*46],'070f19','748792',2)
            poly(im,[start,bend+45*m,tip,bend],'223746')
            if j%3==0:line(im,[start,bend,tip],'c0f448',3)
    x,y=1110+192*q,450+33*sin(f*.068)
    for j in range(5):
        poly(im,[(x-186+j*40,y-210),(x+93+j*30,y-102),(x+145+j*18,y+86),(x-91,y+168)],'0a171d','466166',3)
    line(im,[(x-116,y+33),(x+13,y-31),(x+188,y-59)],'d6ff58',9)
    glow(im,(x+37,y-21),(173,63),'658c19')
def hand(im,f):
    p=ease((f-26)/42)
    # Project the same point along the envelope seam as cut.middle.paper.
    t=f/159
    x=361-93*t+92*.91+86*.09+785*p+434
    y=220-145*t+.09*(749+145*t)+(-51+42*t)*p-216
    poly(im,[(x-138,y+105),(x+119,y-11),(x+148,y+51),(x-123,y+142)],'af8046','fff1b7',3)
    def P(a):return np.array(a)+[x,y]
    poly(im,P([(-49,8),(-9,-46),(74,-43),(194,-7),(268,63),(119,211),(35,156),(-34,105)]),'bd806a','442839',4)
    poly(im,P([(120,191),(238,6),(353,94),(488,385),(802,1049),(314,1117)]),'292633','151420',6)
    for j in range(3):line(im,P([(137+j*9,211+j*11),(250+j*10,34+j*12)]),'c29463',6)
    for j in range(4):
        v=P([(-94+j*37,36),(-82+j*39,3),(-49+j*39,22),(-44+j*43,85),(-83+j*41,100)])
        poly(im,v,'e0a588','80504a',3)
    poly(im,P([(11,116),(-81,124),(-113,94),(-83,78),(49,63),(92,121)]),'edb697','754048',4)
    line(im,P([(-69,107),(-41,95),(-16,108)]),'9c4639',4)
def composition(im,k,f,n):
    t=f/(n-1); key=CAST[k]
    original=im
    im=im.copy()
    def draw(x,y,size,roll=0,look=0,b=0,key=key,canvas=None,moment=t):
        a=Actor(im if canvas is None else canvas,key,(x,y+4.5*sin(f*.069)),size,roll,moment,f,look,b)
        return a.paint()
    def weather(z=1):
        particles(im,'rain',f,int(570*z),'a49eab',seed=13)
    if k==3:
        q=ease(t*.97)
        draw(1050-148*q,480+123*q,1.25+2.44*q,-.083+.11*q,-.75+q)
        drift(im,f,'ffb355',511,117,-5)
        glow(im,(997,941),(544,170),'09324a')
    elif k==6:
        q=ease((f-35)/80)
        draw(1254-494*q,384+102*q,1.42+1.58*q,-.23+.31*q,-.94+.85*q,.23+.36*q)
        if f>=40:
            glow(im,(124+1715*ease((f-40)/67),648),(182,61),'cb1c17')
        weather()
    elif k==7:
        lap=f//54;phase=f%54
        q=ease((phase-8)/22)
        x=1530-q*968 if lap!=1 else 448+q*920
        draw(x,253+158*sin(pi*q),[1.19,1.64,2.24][lap]+q*.16,-.47+.48*q,-1+q,.19+q*.75)
        arc(im,phase,0,'e81d39',(-1)**lap)
        weather()
    elif k==8:
        panes=[]
        for j,person in enumerate(['chen','amiya','amiya']):
            panel=im.copy()
            if f>=20*j:
                q=ease((f-20*j)/51)
                x=[341,936,1580][j]
                if j==2:
                    draw(1398+68*q,398+84*q,5.36+1.15*q,-.18,.75,.86,person,panel)
                    glow(panel,(1648,682),(192,86),'094563')
                else:
                    draw(x+78*(1-q),379+q*58,1.58+.55*q,[-.23,.1][j],.8-j*.7,.31+.59*q,person,panel)
                if 10<=f<=63:
                    z=ease((f-10)/53)
                    pos=np.array([267+1280*z,974-211*sin(pi*z)])
                    axis=np.array([cos(-1+z*4),sin(-1+z*4)])
                    line(panel,[pos-axis*171,pos+axis*264],'121420',29)
                    line(panel,[pos-axis*171,pos+axis*264],'ff364a' if j==0 else '68deff',13)
                    line(panel,[pos-axis*118,pos+axis*255],'fff3cd',4)
                    glow(panel,pos,(178,74),'862036' if j==0 else '135592')
                if f>=70 and j<2:arc(panel,f,71+j*10,['eb3253','3abfff'][j],(-1)**j)
            panes.append(panel)
        im=MangaLayout(tilt=-410).compose(panes)
        if f>117:burst(im,f,120,'fff0bb')
    elif k==10:
        if 22<f<95:
            hand(im,f)
            im=mix(original,im,ease((f-22)/4)*ease((95-f)/7))
        elif f>=105:
            draw(964,303,1.04+.15*t,.04,.5,-1)
            for i in range(8):
                u=(f*(18+3*i)+342*i)%2580-320
                if i%2:u=W-u
                if abs(u-962)<230:continue
                layer=im.copy()
                h=423+35*(i%4)
                oval(layer,(u,h),(67,89),'191928')
                poly(layer,[(u-92,1090),(u-119,h+128),(u-35,h+66),(u+57,h+65),(u+110,h+169),(u+143,1090)],'191928')
                im=mix(im,cv.blur(layer,(39,3)),.58)
            weather()
            im=mix(original,im,ease((f-106)/54))
    elif k==11:
        q=ease(f/84)
        im=lens(bg(12),1.43,-1)
        draw(945,333+59*q,2.1+2.58*q,-.054,.9-1.65*q,-1)
        # Fold in front of the actor, retaining the pre-rendered paper texture.
        from cut.middle import paper
        before=im.copy()
        paper(im,11,f,t)
        lift=int(359-216*ease((f-79)/54))
        mask=np.any(before!=im,axis=2).astype('uint8')
        before[lift:][mask[:-lift].astype(bool)]=im[:-lift][mask[:-lift].astype(bool)]
        im=before
        particles(im,'rain',f if f<=80 else 80+28*(1-(1-min(1,(f-80)/56))**2),375,'9c989f')
        im=tint(im,'05040b',ease((f-137)/19))
    elif k==12:
        q=ease((f-4)/57)
        draw(633+620*q,269+105*q,1.85-.59*q+.47*t,.27-.45*q,.82-q,.12+.85*q)
        x=np.arange(-300,2290,9)
        y=1086-.21*x+113*sin(f*.035)-104*q+102*np.sin(x*.0021+f*.023)
        if f<104:
            width=(1.12+np.sin(x*.002))*104*ease((105-f)/50)
            ribbon(im,np.c_[x,y],width,'f69c1d')
            ribbon(im,np.c_[x,y],width*.55,'fff8c9')
            glow(im,(930,693),(655,137),'573413')
        drift(im,f,'ffc366',77,190,-8)
        if f<4:im=impact_frame(im,f)
    elif k==13:
        q=ease(f/40)
        draw(1120-166*t,-650+869*q+94*t,.75+.65*t+.18*q,-.28+.31*q,.59-.77*t,.74+.23*sin(t*pi))
        if f>=40:burst(im,f,40,'ffdc7b',(1050,770))
        drift(im,f,'fff3ac',26,127,-4)
        im=mix(original,im,ease((160-f)/43))
    elif k==15:
        q=ease((f-12)/43)
        draw(1468-834*q+337*ease((f-81)/72),271+59*cos(f*.056),1.17+.54*q,-.34+.36*q,-.9+.82*q,.19+.68*q+.12*sin(f*.09))
        for j in (0,1):
            arc(im,f,19+51*j,'849fff',(-1)**j)
        weather(.68)
    elif k==17:
        q=.5-.5*cos(2*pi*t)
        draw(1052-244*t,296+98*q+23*sin(f*.039),.98+1.26*q,-.057+.119*t,.34-.54*t)
        for j in range(8):wave(im,f,838+j*12,'dd1c43' if j%2 else '851532',1+j*.52,j*.071)
        drift(im,f,'90e9ff',219,161,-1.9)
        im=mix(original,im,ease(f/24)*ease((n-f)/29))
    elif k==18:
        q=ease(t)
        draw(742+375*t,288+42*sin(pi*t),1.03+.62*q,-.08+.08*sin(f*.035),.57-.92*t)
        for j in range(3):wave(im,f,871+j*22,'ffda8a',1.7,.02)
        im=mix(original,im,ease(f/36)*ease((210-f)/37))
    elif k==19:
        q=ease((f-20)/212)
        draw(1176-384*q,192+142*q,.65+.96*q,-.051+.117*q,-.58+.83*t,.25+.48*sin(t*pi))
        # Retain the lower foreground grain as it grows past the feet.
        y=np.arange(H)[:,None]
        im=blend(im,original,np.broadcast_to(np.clip((y-916)/120,0,1),(H,W))*.88)
        for j in range(2):
            p=np.linspace(0,1,92)
            a=p*4.1+f*.034+j*pi
            x=936+1101*np.cos(a);yy=773+147*np.sin(a)+65*np.sin(p*7+f*.041)
            ribbon(im,np.c_[x,yy],np.sin(p*pi)**.8*15,'2f8475')
            line(im,np.c_[x,yy-9],'fee4a1',2)
        drift(im,f,'ffdd72',89,85,-1)
        im=mix(original,im,ease(f/36)*ease((n-f)/36))
    elif k==21:
        q=ease((f-8)/84)
        for s in [-1,1]:
            water=im.copy()
            draw(953+s*(216+364*q),326+94*sin(f*.059+s),1.22,s*.176,s*.73,q,key,water)
            water=tint(water,'87dccc',.28)
            im=mix(im,water,.36*q)
        draw(960,519-q*185,1.11+q*.63,.12-.19*q,.86-q,.76*q)
        for a,b,s in rng(785).uniform([0,0,0],[1920,1080,1],(31,3)):
            droplet(im,a,(b-f*(1+s*7))%1170-50,7+42*s)
        im=mix(original,im,ease((f-10)/59)*ease((192-f)/44))
    elif k==24:
        q=ease((f-16)/37)
        monolith(im,f)
        draw(855-271*q,347+34*t,1.73-.52*q,.075-.11*q,.54,q)
        burst(im,f,40,'b9ffed',(1043,666))
        drift(im,f,'beed84',157,109,-4)
    elif k==25:
        q=ease((f-14)/68)
        draw(791+351*q,370-112*q+42*sin(f*.043),1.89-.9*q,.14-.32*q,.9-1.47*t,q)
        for j in range(24):
            a=f*.031+j*pi/12
            if sin(a)<0:continue
            x,y=960+728*cos(a),613+263*sin(a)
            p=np.array([x,y])+np.array([[-21,-12],[0,-43],[24,-12],[-16,6],[0,31],[14,3]])
            line(im,p,'ffe294',3)
        drift(im,f,'81beff',25,131,-5)
    elif k==26:
        q=ease(f/66)
        for side in [-1,1]:
            root=1284-573*q+side*195
            for j in range(6):
                x=root+side*(371+86*j)
                y=156+112*j+47*sin(f*.052+j)
                poly(im,[(root,696),(x-side*169,y),(x,y-85),(x-side*64,y+63),(root,779)],'261d28','87303f',3)
                line(im,[(root,695),(x-side*127,y+8),(x,y-85)],'ff3b37',4)
        draw(1284-573*q,397-101*q,2.6-1.11*q,.24-.36*q,-.94+1.83*q,.22+.73*q)
        if f>=40:
            for j in range(3):
                radius=62+27*j+16*cos(.093*f)
                oval(im,(1440,704),(radius,radius*.54),'fa4f75',4,-33)
            glow(im,(1440,704),(174,130),'a21646')
        for g in [50,68,94,130]:
            if 0<=f-g<4:
                im=impact_frame(im,f-g)
            elif f-g>=4:
                burst(im,f,g,'ff3875' if g in (50,94) else 'ff7635',(1420,680),.77)
        drift(im,f,'ff6d44',199,138,-8)
    elif k==27:
        j=f//10
        if j<24:
            person=ORDER[j%12];d=(-1)**j
            q=(f%10)/10
            draw(960+d*(289-164*q),379+41*q,(1.58 if j<12 else 3.25)+q*.42,d*.12,d*.63,0 if person=='amiya' else .34+.57*q,person,moment=.5+q*.23)
            line(im,[(0,1060),(1919,1060)],PALETTE[j%12],5)
        elif f<294:
            draw(960,371,1.71+.33*t,-.03,0,0,moment=.76)
            for j in range(12):
                a=j*pi/6+f*.033
                oval(im,(960+315*cos(a),714+97*sin(a)),(31,32),PALETTE[j],4)
            glow(im,(960,731),(361,156),'56adff')
            im=mix(im,original,ease((f-263)/30))
    if k not in (8,10,11,27):
        # Unified falloff at frame edges and a light grain shared with the plate.
        from eng.fx import optics
        shade,grain,_=optics()
        fall=cv.multiply(im,shade,scale=1/255)
        im=cv.addWeighted(im,.48,fall,.52,0)
        noise=cv.cvtColor(grain[f%60:f%60+1080],cv.COLOR_GRAY2BGR)
        im=cv.addWeighted(im,1,noise,.94,-3.76)
    if k!=11 and not (k==12 and f<4) and k!=27:
        im=cv.addWeighted(im,.73,bloom(im),.27,0)
    if k in [3,6,11,13,15,17,18,19,21,24,25,26]:
        nameplate(im,key,f-{13:46,17:20,18:41,19:55,21:57,24:48,26:7}.get(k,8))
    return im

