"""S19: mineral pigment landscape. Standalone still, deterministic throughout."""
import cv2 as cv
import numpy as np
from eng.palette import color
from eng.draw import poly,line,oval
from .orbit import OUT,W,H

def paint():
    r=np.random.default_rng(197)
    rand=r.uniform
    def noise(w,h):
        return cv.resize(r.standard_normal((h,w),dtype=np.float32),(W,H),interpolation=cv.INTER_CUBIC)
    def mix(a,b,m):
        q=np.clip(m,0,1)[...,None].astype('f')
        return (a*(1-q)+b*q).astype('uint8')
    y,x=np.ogrid[:H,:W]
    grain=noise(900,580)
    wash=noise(6,7)*.46+noise(16,30)*.22+noise(37,68)*.16+noise(104,155)*.09+grain*.07
    sky=mix(np.array(color('79a4a2')),np.array(color('fff0c9')),np.broadcast_to(y/395,(H,W))+wash*.13)
    sky=mix(sky,color('ffdfa9'),.7*np.exp(-((x-1210)/470)**2-((y-235)/290)**2))
    oval(sky,(1232,248),(83,83),'db6841')
    cloud=noise(5,35)+.4*noise(15,67)+.25*noise(35,156)+.1*grain
    im=mix(sky,color('fff5d9'),(cloud-.24)*.46*np.clip(y/280,0,1))
    # Layered mineral washes. Ridge heights and rock grain share a warped coordinate.
    def ridge(nodes,base,shadow,mid,sun,rough,mist):
        nonlocal im
        a,b=np.array(nodes).T
        profile=np.interp(x[0],a,b)
        for size in (11,32,78,176,460,1100):
            profile+=np.interp(x[0],np.linspace(0,W,size),r.normal(0,rough*(11/size)**.67,size))
        d=y-profile
        xx=np.float32(x+y*.19+wash*11+17*np.sin(y*.011+x*.013))
        tex=noise(32,6)+.62*noise(84,12)+.32*noise(250,28)+.25*noise(530,70)
        striae=cv.remap(tex,xx,np.float32(np.broadcast_to(y,(H,W))),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
        slope=np.gradient(cv.GaussianBlur(profile[None,:],(55,1),10)[0])
        shade=striae*.32+wash*.4+grain*.08+np.clip(slope,-2,2)*.28
        m=mix(color(shadow),color(mid),shade+.61)
        m=mix(m,color(sun),np.maximum(shade-.39,0)*.83)
        m=mix(m,color('f7ebcb'),np.clip((y-base+cloud*14)/mist,0,1)**1.6*.93)
        im=np.where((d>0)[...,None],m,im)
    ridge([(0,95),(460,260),(630,147),(800,320),(943,207),(1140,388),(1390,297),(1510,190),(1670,260),(1920,100)],260,'88a5a0','b2bcb0','e8cfad',24,246)
    ridge([(0,170),(440,320),(632,385),(776,291),(864,410),(1020,322),(1230,486),(1450,337),(1590,376),(1840,128),(1920,230)],322,'588888','87a6a0','d9c7a5',26,220)
    ridge([(0,70),(230,268),(368,90),(465,150),(540,380),(623,276),(703,433),(765,391),(1000,565),(1240,519),(1510,403),(1680,224),(1740,314),(1920,130)],326,'235661','4e8986','bbba92',31,297)
    ridge([(0,210),(190,371),(323,328),(501,505),(630,462),(870,600),(1210,633),(1500,535),(1640,411),(1740,440),(1870,295),(1920,248)],445,'113d45','236565','9f9f69',18,230)
    # Water in the valley
    mask=y>590+12*wash
    lake=mix(color('d1d4b4'),color('588781'),np.broadcast_to((y-590)/180,(H,W))+.09*cloud)
    lake=mix(lake,color('ffe0a1'),np.exp(-((x-1210+cloud*27)/162)**2)*.9)
    im[mask]=lake[mask]
    for a,b,w in rand((400,598,4),(1700,818,72),(1600,3)):
        line(im,[(a,b),(a+w,b)],'fce7b2' if abs(a-1200)<rand(90,310) else 'a2b9a5')
    def tree(a,b,s,ink,leaf):
        line(im,[(a,b),(a+s*.06,b-s)],ink,max(1,s*.04))
        for i in range(10):
            h=b-s*(1-i*.076)
            u=a+s*rand(-.08,.08)
            w=s*(.036+i*.019)
            poly(im,[(u-w,h+s*.14),(u,h-s*.07),(u+w,h+s*.1),(u,h+s*.078)],ink)
            line(im,[(u,h),(u+w,h+s*.09)],leaf)
    def house(a,b,s,floors=1):
        for j in range(floors):
            w=s*(1-j*.095)
            h=b-j*s*.63
            poly(im,[(a-w*.72,h),(a+w*.72,h),(a+w*.72,h-s*.61),(a-w*.72,h-s*.61)],'ede0ae')
            poly(im,[(a-w*.72,h),(a-w*.15,h),(a-w*.15,h-s*.61),(a-w*.72,h-s*.61)],'836841')
            for u in np.linspace(-.64,.64,6):
                line(im,[(a+u*w,h),(a+u*w,h-s*.53)],'553e2b',s*.084)
            roof=[(a-w*1.1,h-s*.77),(a-w*.8,h-s*.72),(a-w*.16,h-s*1.09),(a+w*.4,h-s*.84),(a+w*1.11,h-s*.74),(a+w*.85,h-s*.53),(a-w*.73,h-s*.5)]
            poly(im,roof,'183336')
            line(im,roof[:5],'e3b566',1)
        if floors>1:line(im,[(a-s*.085,h-s),(a-s*.085,h-1.8*s)],'193237',2)
    for side in [1,-1]:
        bank=np.arange(0,1020 if side==1 else 629)
        ux=bank if side==1 else 1919-bank
        v=500+np.sqrt(bank)*4.6+6*np.sin(bank/49)
        poly(im,list(zip(ux,v))+[(ux[-1],v[-1]+8),(ux[0],810)],'315451')
        for i in r.integers(0,len(bank)-1,4600):
            span=(1-i/len(bank))*185
            h=v[i]+rand(0,span)
            oval(im,(ux[i],h),(rand(2,12),rand(2,8)),r.choice(['214941','294736','455f37','6a7339','264936','21423b']))
        for i in sorted(r.integers(0,len(bank),520)):
            tree(ux[i],v[i]+rand(-3,15),rand(10,65)*(1-.8*i/len(bank)),'1c4644','59765a')
    for a in sorted(r.integers(478,903,31)):
        house(a,627+rand(-6,16),rand(10,23))
    house(725,616,32,5)
    for a in r.integers(380,800,84):tree(a,651+rand(-8,12),rand(15,44),'193b37','768046')
    # Curving banks, ripened grain in successively larger clumps
    for j,(a,b,c,z) in enumerate([(0,1080,686,-.033),(1310,1920,696,-.12),(0,1220,746,.053),(970,1920,771,-.09),(0,1920,868,.061),(0,1920,1033,-.093)]):
        ux=np.arange(a,b)
        v=c+(ux-960)*z+28*np.sin(ux*.005+j*1.5)+6*np.sin(ux*.012+j*.4)
        if b<W:v+=np.maximum(0,ux-b+204)**2*.0018
        if a>0:v+=np.maximum(0,a+234-ux)**2*.0019
        fall=(y-np.interp(x,ux,v))
        strip=(fall>=0)&(x>=a)&(x<b)
        if b<W:strip&=x<b-np.maximum(0,y-v[-1])*.88
        if a>0:strip&=x>a+np.maximum(0,y-v[0])*.75
        t=fall/(55+17*j)+.18*wash+.09*grain+.18*cloud
        crop=mix(color('f9c551'),color('7d7023'),t*.94)
        crop=mix(crop,color('243c27'),(t-.8)*.77)
        im[strip]=crop[strip]
        for i in r.integers(0,len(ux),12000):
            u=ux[i]
            off=rand(-2,80+j*17)
            h=v[i]+off
            if h>=H or (b<W and u>b-off*2.5) or (a>0 and u<a+off*1.5):continue
            w=rand(2,5+j*2)
            ink=r.choice(['ffe182','f2bf4a','fad266','bc871c','e6a436'] if off<rand(15,60+j*12) else ['66612a','896f23','485326','9e882e'])
            line(im,[(u,h),(u+w*.72,h-w*.65)],ink,1+j//4)
        if j in (2,4):
            dy=48+j*10+19*np.sin(ux*.006)
            if j==2:dy=np.minimum(dy,(b-ux)*.29)
            for off,ink,w in [(6,'1b3224',10),(0,'485229',7),(-5,'c69730',2)]:
                line(im,np.c_[ux,v+dy+off],ink,w)
    for a in (1144,1247):
        b=670 if a==1144 else 646
        poly(im,[(a-25,b-5),(a+21,b-3),(a+14,b+2),(a-16,b+2)],'223d39')
        line(im,[(a,b),(a,b-34)],'4b4936',2)
        poly(im,[(a-2,b-32),(a-14,b-9),(a-2,b-7)],'d18b45'
        )
        for j in range(5):line(im,[(a-14+j,b+4+3*j),(a+13-j,b+4+3*j)],'b3aa7b')
    # A line of migrating birds.
    for a,b,s in [(897,199,19),(963,235,12),(1019,261,14),(990,186,9),(1051,224,7),(857,253,11),(1110,288,6)]:
        poly(im,[(a-s,b-s*.56),(a-s*.35,b-s*.47),(a,b),(a+s*.38,b-s*.28),(a+s,b-s*.24),(a+s*.3,b),(a,b+s*.19)],'213f40')
    foreground(im,r)
    return np.uint8(np.clip(im.astype('f')+(grain*2.4+noise(W,H)*2.8+wash*5)[...,None],0,255))

def foreground(im,r):
    from eng.draw import ribbon
    # Arching leaves and heavy, branching panicles at the camera.
    for layer in range(3):
        for a in r.uniform(-230,1950,124):
            z=(.3+abs(a-940)/1080)*r.uniform(.47,1.27)
            h=z*(265-47*layer)
            b=1120+r.uniform(-18,47)
            t=np.linspace(0,1,19)
            bend=r.uniform(.24,.86)
            u=a+h*t*t*bend*.46
            v=b-h*t
            ink=['6d5e1f','514b19','232e1b'][layer]
            line(im,np.c_[u,v],ink,3)
            for side in [-1,1,1]:
                w=r.uniform(.38,.93)
                blade=np.c_[a+h*(side*w*t*.62+.3*t*t),b-h*(.08+1.26*t-.62*t*t*w)]
                ribbon(im,blade,12*z*np.sin(np.pi*t),ink)
                line(im,blade[:14],'c99228',1)
            if r.random()<.54:continue
            q=u[-1]+t*h*.39
            l=v[-1]+h*(.43*t*t-.31*t)
            line(im,np.c_[q,l],'da9025',2)
            for i in range(1,18,2):
                n=r.integers(3,8)
                for k in range(n):
                    px=q[i]+z*k*4
                    py=l[i]+z*(k*3+.52*k*k)
                    oval(im,(px,py),(z*6,z*2.6),'8d5113',angle=38+k*4)
                    oval(im,(px,py-1),(z*5.4,z*2.2),r.choice(['ffda65','ec9d27','e8ae35','ffc853']),angle=38+k*4)
                    if k==0:line(im,[(px,py),(px+z*11,py-7*z)],'ffe581')


if __name__=='__main__':
    im=paint()
    cv.imwrite(str(OUT/'valley.jpg'),cv.resize(im,(1000,562),interpolation=cv.INTER_AREA))
