from .common import *

@lru_cache(3)
def page(envelope):
    r=rng(404)
    p=np.full((676,976,3),color('d1c6a6'),np.uint8)
    if envelope:
        for v in [5,21]:
            line(p,[(v,v),(488,412+v),(976-v,v)],'96815f',5)
            line(p,[(v,670),(346,313),(627,313),(970,670)],'98805a',2)
        for j in [66,60,47]:oval(p,(488,362),(j,j),'812e21' if j!=60 else 'd28b52')
        poly(p,[(466,333),(492,390),(518,333),(493,346)],'e6ad6a')
        cv.putText(p,'K / 014    PRIORITY',(72,589),cv.FONT_HERSHEY_PLAIN,2,color('413629'),2,cv.LINE_AA)
    else:
        cv.putText(p,'THE EVENING POST',(48,91),cv.FONT_HERSHEY_DUPLEX,2.74,color('322f34'),5,cv.LINE_AA)
        for y in (108,116,295,650):line(p,[(38,y),(940,y)],'3a3935',3)
        cv.putText(p,'A CITY OF LIGHT',(52,201),cv.FONT_HERSHEY_TRIPLEX,2.49,color('352f2c'),3,cv.LINE_AA)
        cv.putText(p,'KAZIMIERZ     /     BUSINESS  &  SPORT              VOL.  032',(56,264),cv.FONT_HERSHEY_SIMPLEX,.77,color('50493b'),2,cv.LINE_AA)
        for x in [47,273,497,723]:
            for y in range(316,632,10):
                line(p,[(x,y),(x+r.integers(152,206),y)],'776f5e',3)
        p[311:561,272:703]=cv.resize(tint(bg(12),'ac9768',.43),(431,250))
    return np.uint8(np.clip(p.astype('f')+r.normal(0,3,(676,976,1)),0,255))

def paper(im,k,f,t):
    e=k==10
    a=page(e)
    m=224+252*t if k==9 else 361-93*t
    u=ease((f-80)/39) if k==11 else 0
    dest=np.float32([(m,292-145*t),(m+931,157-103*t),(m+1126,815),(m-75,1022)])
    if e:
        dest+=np.float32([(92,-72),(-54,12),(-78,60),(86,-53)])
        a=a.copy()
        if f>=30:
            line(a,[(0,72),(int(968*ease((f-30)/36)),72)],'33211c',5)
    if k==11:dest[:,1]+=436*ease((f-118)/40)
    def patch(src,pts):
        mat=cv.getPerspectiveTransform(np.float32([(0,0),(src.shape[1]-1,0),(src.shape[1]-1,src.shape[0]-1),(0,src.shape[0]-1)]),np.float32(pts))
        cv.warpPerspective(src,mat,SIZE,dst=im,borderMode=cv.BORDER_TRANSPARENT)
    if k!=11:patch(a,dest)
    else:
        top,right,br,bl=dest
        mid=(top+bl)/2;mr=(right+br)/2
        patch(a[338:],[mid,mr,br,bl])
        v=cos(u*pi)
        aa=mid+(top-mid)*v+np.array([-73*sin(u*pi),0])
        bb=mr+(right-mr)*v+np.array([63*sin(u*pi),0])
        if abs(v)>.018:patch(a[:338] if v>0 else a[:338][::-1],[aa,bb,mr,mid])
        line(im,[mid,mr],'f8eac3',4)
    if e and 22<f<95:
        p=dest[0]*.91+dest[3]*.09+(dest[1]-dest[0])*ease((f-26)/42)
        poly(im,[p,p+[520,-215],p+[532,-169]],'c5994a','f1d481')
        glow(im,p,(108,63),'866436')
        if 30<=f<34:line(im,[p,p+[1380,-225]],'d7faff',12)
    if k==9:
        reflect=cv.flip(bg(12),0)
        cv.addWeighted(im,.79,reflect,.34,0,dst=im)
        for x,y,s in rng(321).uniform([0,0,0],[W,H,1],(531,3)):
            b=(y+f*4*s*s)%H
            oval(im,(x,b),(s*8,s*16),'8a837e',1)
            oval(im,(x-2,b-5),(s*2,s*3),'ffe4c8')
    if k==10:glow(im,(582,155),(745,262),'423c36')

@lru_cache(2)
def waterfront(kind):
    r=rng(kind)
    gold=kind==18
    im=sky('432839' if gold else '0c1526','ffd48b' if gold else '817366')
    im=np.uint8(np.clip(im.astype('f')+clouds(144)[...,None]*22,0,255))
    glow(im,(1220,498),(672,218),'bd6929' if gold else '57402b')
    for layer in range(3):
        for x in range(-53,W,63+layer*17):
            h=int(r.uniform(61,438)+abs(x-1065)*layer*.21)
            if not gold and abs(x-1040)<235 and layer>0:continue
            w=int(r.integers(65,151))
            top=756-h
            ink=['555064','302932','1a1621'][layer]
            box(im,x,top,w,h,ink)
            poly(im,[(x-12,top),(x+w*.46,top-r.uniform(38,129)),(x+w+13,top)],ink)
            if gold and r.random()>.6:
                line(im,[(x+w*.46,top-52),(x+w*.46,top-214)],ink,4)
                oval(im,(x+w*.46,top-180),(4,4),'ffce79')
            for y in range(top+17,735,48):
                for a in range(x+12,x+w-10,24):
                    c=r.choice(['db9950','342e31','171722','181721'])
                    box(im,a,y,10,21,c)
                    oval(im,(a+5,y),(5,6),c)
            line(im,[(x,top),(x+w,top)],'8c745e',2)
        im=tint(im,'ed9146' if gold else '787689',.075)
    if not gold:
        for x,y,scale in [(303,277,1),(647,499,.65),(1342,573,.45),(1692,342,.98)]:
            line(im,[(x,791),(x,y)],'13111c',scale*16)
            oval(im,(x,y),(28*scale,48*scale),'ffca72')
            poly(im,[(x-51*scale,y-33*scale),(x,y-74*scale),(x+51*scale,y-33*scale)],'18151a')
            glow(im,(x,y),(158*scale,176*scale),'c86d24')
    for i in range(756,H):
        im[i]=np.uint8(np.roll(im[1511-i],int(r.normal(0,8)),axis=0)*.56)
    for i in range(1550):
        x,y=r.uniform((0,758),(W,H))
        line(im,[(x,y),(x+r.uniform(2,82),y)],'494051' if not gold else 'a5693f',1)
    return im

@lru_cache(1)
def desk():
    r=rng(80)
    im=sky('1b1920','504134')
    for y in range(0,1080,175):
        line(im,[(0,y),(1920,y+98)],'211e21',5)
    for i in range(6400):
        x,y=r.uniform((-410,-90),(1920,1080))
        line(im,[(x,y),(x+340,y+17)],r.choice(['38302c','403530','251f21']))
    for j in range(5):
        a=1160+j*29
        poly(im,[(a,170),(a+661,66),(a+740,814),(a+141,936)],'716658','373132',3)
        box(im,a+143,220,418,18,'51463d')
    oval(im,(1639,362),(127,89),'dad1af',17)
    oval(im,(1661,356),(154,121),'26232a')
    oval(im,(1659,335),(151,119),'a39a87')
    oval(im,(1659,333),(138,103),'241e23')
    oval(im,(1631,309),(90,60),'48342a')
    for i in range(4):line(im,[(69+i*35,28),(294+i*35,430)],'10141b',23)
    oval(im,(312,446),(171,129),'0d1118')
    oval(im,(312,414),(151,109),'343442')
    glow(im,(720,446),(622,594),'b19d74')
    return im

def middle(k,f,n):
    t=f/(n-1)
    if k<=11:
        im=lens(bg(12),1.3+.45*t,3-6*t,303-527*t)
        if k==10:im=lens(desk(),1.08+.04*t,2-t*3)
        if k==11:
            z=f if f<=80 else 80+28*(1-(1-min(1,(f-80)/56))**2)
            particles(im,'rain',z,1320,'b9abc2')
        paper(im,k,f,t)
        if k==10:
            im=tint(im,'24202b',.10)
            if f>106:im=mix(im,bg(12),ease((f-106)/54))
        if k==11:im=tint(im,'05040b',ease((f-137)/19))
    elif k==12:
        im=lens(bg(12),1.61-.34*t,13-22*t,-380+746*t,92)
        particles(im,'rain',f,1260,'767181',part=ease(t*2.5))
        arc(im,f,-13,'ff9924')
        if f>31:
            q=ease((f-31)/76)
            im=tint(im,'2e1a25',q*.42)
            draw_ink_slash(im,[(-100,1180),(506,819-q*235),(1225,462-q*260),(2130,22-q*400)],148*(1-q)+4,'ffb024','fff8d1')
            glow(im,(1187,540-650*q),(650,170),'814311')
        drift(im,f,'ffd879',370,271,-7)
        im=impact_frame(im,f)
    elif k==13:
        im=lens(bg(12),1.41-.3*t,-9+8*t,130-180*t)
        y=int(-160+874*ease(f/40))
        w=6+int(118*np.exp(-abs(f-40)/24))
        poly(im,[(1050-w,0),(1050+w,0),(1050,y)],'ffec93')
        glow(im,(1050,y),(229,224),'f2b136')
        burst(im,f,40,'ffeb95',(1050,714))
        drift(im,f,'ffe79e',225,270,6)
        if f>116:im=mix(im,waterfront(14),ease((f-116)/44))
    elif k in (14,15,16):
        im=lens(waterfront(14),1.06+.27*t,1.8-3*t,33-140*t,-85*t)
        particles(im,'rain',f,1720,'85818a')
        for a,b,c in rng(149).uniform([0,793,0],[1920,1080,1],(93,3)):
            rad=(f*2+c*73)%73
            oval(im,(a,b),(rad,rad*.14),'6c5c56',1)
        if k==15:
            for a,b,c in rng(15).uniform([0,760,0],[2170,1120,1],(88,3)):
                q=f-40-87*c
                if not -10<q<14:continue
                foot=np.array([a,b])+np.array([29,-129])*max(0,-q)
                line(im,[foot,foot+[133,-615]],'9ed5ff',2)
                if q>=0:oval(im,(a,b),(q*7,q), 'b3edff',2)
            burst(im,f,40,'bbddff',(1120,847),.52)
        if k==16:
            im=mix(im,bg(17),ease((f-31)/84))
            if f>55:
                x=2490-(f-55)*32
                spine=np.c_[x+np.arange(0,1360,9),446+83*np.sin(np.arange(0,1360,9)*.006+f*.045)]
                ribbon(im,spine,234*np.sin(np.linspace(0,pi,len(spine)))**1.8,'0a1924')
                drift(im,f,'88c4d6',77,262,-9)
    elif k==17:
        im=lens(bg(17),1.13+.09*sin(pi*t),3-6*t,116-228*t,-45+94*t)
        god_rays(im,(713,-162),'041115',f)
        for j in range(26):
            wave(im,f,620+4*j,'a41940' if j%5 else 'ff4d63',2+j%4,j*.09)
        drift(im,f,'8cd6e6',35,267,-2)
        drift(im,f,'eb5265',19,127,-3)
        glow(im,(997+355*sin(t*6),687),(440,210),'400913')
    else:
        im=mix(bg(17),lens(waterfront(18),1.06+.18*t,2-4*t,-120*t),ease(f/68))
        for j in range(5):wave(im,f,618+j*23-158*t,'ffc565',3,.44)
        for j in range(26):
            x=(j*161+f*6)%2230-140
            y=618+j%5*23-158*t+129*sin(x*.0043+f*.024+.44)+73*sin(x*.002-f*.033)
            oval(im,(x,y),(13,9),'ffd677',angle=-21)
            line(im,[(x+11,y),(x+11,y-63)],'ffd677',3)
        drift(im,f,'fff0a4',482,241,-2)
        if f>189:
            from plates.regrowth import initial,threads
            im=mix(im,initial(),ease((f-189)/50))
            ribbon_layer=threads(im.copy(),f-240)
            im=mix(im,ribbon_layer,ease((f-189)/23))
    return im
