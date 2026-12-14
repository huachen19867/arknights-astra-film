"""A flooded paddy at dawn. Original study based on Act 31's fairy farmland."""
import cv2 as cv
import numpy as np
from eng.palette import color
from eng.draw import line,poly,oval
from .orbit import W,H,OUT

def paint():
    r=np.random.default_rng(3120)
    rand=r.uniform
    def noise(w,h):
        return cv.resize(r.standard_normal((h,w),dtype=np.float32),(W,H),interpolation=cv.INTER_CUBIC)
    def mix(a,b,m):
        t=np.clip(m,0,1).astype('f')[...,None]
        return np.uint8(a*(1-t)+b*t)
    y,x=np.ogrid[:H,:W]
    grain=noise(1050,735)
    tex=noise(9,8)*.45+noise(43,27)*.27+noise(175,84)*.12+grain*.06
    brush=noise(195,22)+.5*noise(520,80)+grain*.25
    horizon=655
    im=mix(color('b5c6df'),color('fffcf0'),.33+y*.00078+.13*tex+np.exp(-((x-1080)/370)**2)*.38)
    for j,(a,b,w,h) in enumerate([(995,-399,1250,1010),(1010,85,685,535),(1020,291,380,327),(1029,434,205,181),(1030,516,101,90)]):
        d=np.hypot((x-a)/w,(y-b)/h)
        shade=np.sin((x-a)/w*3.7+d*3+tex*.55)
        tint=mix(color('849bbc'),color('c7cb70'),shade*.67+.46)
        edge=.5+.48*np.sin((x-a)/w*3+1.7*j)
        alpha=np.clip((1-d)*220,0,1)*np.clip((d-1+.015+.245*edge)*32,0,1)
        im=mix(im,tint,alpha*(.54+.17*tex))
        im=mix(im,color('fffdf4'),np.exp(-((d-.994)/.009)**2)*.8)
    def rock(a,b,w,h,ink,lit,fade):
        nonlocal im
        u=(x-a+.043*(y-b)+tex*11)/w
        arch=np.sqrt(np.clip(1-u*u,0,1))
        mask=((y>b-h*arch**.61+tex*22)&(y<b)&(abs(u)<1))
        strata=brush*.17+tex*.42+np.sin(u*17+tex*.55)*.11
        face=mix(color(ink),color(lit),strata+.18+u*(1 if a<980 else -1)*.45+.19*np.sin(y*.025+tex))
        face=mix(face,color('adbdd9'),np.clip((y-b+h*.69)/h,0,1)*fade)
        im[mask]=face[mask]
    for args in [(250,639,285,538),(519,652,149,262),(725,663,137,135),(1320,664,220,220),(1672,648,192,511),(1910,640,226,587)]:
        rock(*args,'778fc4','bbcbed',.56)
    for args in [(40,613,226,464),(351,621,104,268),(685,655,85,155),(1430,645,140,299),(1630,610,164,380),(1926,600,147,250)]:
        rock(*args,'192328','465252',.44)
    def foliage(a,b,s,shade,light):
        for j in range(12):
            u,v=r.normal(0,.42,2)*s
            oval(im,(a+u,b+v),(s*rand(.2,.6),s*rand(.16,.45)),shade if j<8 or v>0 else light,angle=-27)
    for a in range(0,W,3):
        b=int(horizon-93*abs((a-1020)/1030)**1.6+tex[590,a]*13)
        line(im,[(a,b),(a,674)],'39402b',5)
        s=rand(4,35)*(.38+abs(a-1010)/970)
        foliage(a,b,s,'20291f','404a28')
    for j in range(1800):
        a=int(rand(0,W-1))
        b=int(horizon-73*abs((a-1020)/1030)**1.6+rand(-4,52))
        line(im,[(a,b),(a+rand(6,34),b+rand(-3,3))],r.choice(['42482b','65632f','7b7c40','222620']),rand(1,3))
    for i in range(3700):
        u=int(rand(0,1920))
        v=int(642-91*abs((u-1020)/1030)**1.6+rand(-20,36))
        if abs(u-1020)>180:
            line(im,[(u,v),(u+rand(-5,7),v-rand(2,16))],r.choice(['202619','333617','4d5527','57562a']),rand(1,4))
    # Old tree standing above the central bank.
    for j in range(145):
        dx=r.normal()*42
        h=rand(59,100)-.002*dx*dx+11*np.cos(dx*.07)
        line(im,[(1028,660),(1027+dx*.085,618),(1025+dx*.59,612-h*.3),(1030+dx,656-h)],'2a3031',rand(1,2))
        foliage(1030+dx,656-h,rand(4,14),'394344','626856')
    for i in range(2100):
        u=84*np.tanh(r.normal(0,.62))
        v=574+.002*u*u-11*np.cos(u*.07)+r.normal(0,12)
        line(im,[(1030+u,v),(1034+u,v-3)],r.choice(['394344','626856','58616a','424a51']),rand(1,4))
    ripples=noise(26,335)*.43+noise(49,170)*.34+noise(220,460)*.15
    yy,xx=np.indices((H,W),dtype='f')
    depth=np.maximum(0,yy-horizon)/(H-horizon)
    ref=cv.remap(im,xx+ripples*depth*20,2*horizon-yy+ripples*(2+depth*38),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
    water=mix(ref,color('27231f'),.12+depth*.52+.09*ripples+.11*tex)
    im[horizon:]=water[horizon:]
    # Cultivated rows in perspective, broken by standing water.
    for j in range(-19,20):
        if j in (-2,-1,0,1,2):continue
        k=j*.279
        for n in range(79):
            f=n/78
            u=1026+k*(27+f*470)+9*np.sin(f*5+j)
            v=655+f*460
            line(im,[(u,v),(u+7*k,v+7)],'5c6334' if j%3 else '383c28',max(1,17*f))
    for v in np.linspace(658,1100,46):
        t=(v-650)/430
        for j in range(-18,19):
            a=1026+j*.279*(27+t*440)+rand(-1,1)*t*19+5*np.sin(j+5*t)
            if not -60<a<1990 or abs(j)<=1:continue
            h=t*rand(34,88)+5
            for k in range(8):
                u=a+rand(-18,18)*t
                w=rand(-.61,.54)*h
                b=v+rand(-12,12)*t
                m=h*rand(.37,1)
                line(im,[(u,b),(u+w*.55,b+m*.64)],'383523',1+t*2)
                poly(im,[(u,b),(u+w*.25-2*t,b-m*.56),(u+w,b-m),(u+w*.25+2*t,b-m*.54),(u+3*t,b)],r.choice(['26321e','494c20','65672c','313c20','818031']))
    # Wind-bent mature rice frames the open water.
    for a in r.uniform(-180,2010,340):
        if abs(a-1000)<rand(320,773):continue
        s=rand(.45,1.39)
        b=1160
        h=s*rand(90,281)
        u=a+h*.28
        line(im,[(a,b),(a+h*.094,b-.7*h),(u,b-h)],'a1883e',3)
        for k in range(4):
            dx=rand(-.55,.7)*h
            p=b-h*rand(.46,1)
            poly(im,[(a,b),(a+dx*.35-6,p+43),(a+dx,p),(a+dx*.35+1,p+47)],r.choice(['737435','443e1b','91823c','37371b']))
        for m in range(20):
            px=u+m*4*s
            py=b-h+s*(.32*m*m-3.7*m)
            for z in range(3):
                oval(im,(px+z*s*3,py+z*6*s),(6*s,2*s),r.choice(['ca9737','edc260','9b6829','f4d078']),angle=22+m*2)
    vignet=((x-1020)/1100)**2+((y-455)/850)**2
    im=mix(im,color('24232a'),np.clip(vignet-.37,0,1)*.24)
    return np.uint8(np.clip(im.astype('f')+(grain*1.7+brush*.95+tex*3)[...,None],0,255))

if __name__=='__main__':
    im=paint()
    cv.imwrite(str(OUT/'field_preview.jpg'),cv.resize(im,(1024,576),interpolation=cv.INTER_AREA))


