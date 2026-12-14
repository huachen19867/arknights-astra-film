"""Story-specific setting studies. All architecture is built in screen space."""
import cv2 as cv
import numpy as np
from eng.camera import rng
from eng.draw import line,poly,oval,particles
from eng.fx import glow,finish
from eng.palette import color
from .orbit import W,H,clouds
from .spillway import X,Y,blend,noise,box

def facade(im,r,corners,style):
    w,h=620,950
    tex=np.full((h,w,3),color(['484449','252636','23212e'][style]),np.uint8)
    for y in range(30,h,116):
        box(tex,0,y,w,7,'191c26')
        box(tex,0,y+7,w,3,'666269')
        for x in range(20,w-40,72):
            box(tex,x-5,y+20,54,85,'292732')
            box(tex,x,y+25,44,73,r.choice(['141622','272734','35343c','151721','30303d']))
            if r.random()<[.04,.09,.24][style]:
                box(tex,x,y+28,41,63,r.choice(['e3bd89','a7a2a2','9a7762']))
            for j in (0,21,42):line(tex,[(x+j,y+26),(x+j,y+98)],'36343e',3)
            box(tex,x,y+47,44,4,'35323b')
            box(tex,x-6,y+100,55,4,'726966')
    for x in [3,11,380,395,611]:box(tex,x,0,6,h,'141821')
    if style==2:
        for j in range(2):
            x,y=23+j*301,int(r.integers(134,500))
            ink=r.choice(['ffa757','c9ecf7','bd7298','80a6d2'])
            box(tex,x-7,y-7,281,306,'0e1221')
            box(tex,x,y,266,286,ink)
            for n in range(11 if j else 0):
                poly(tex,[(x+6+23*n,y+15),(x+12+23*n,y+15),(x+62+16*n,y+177),(x+28+16*n,y+177)],'343043')
            if not j:
                oval(tex,(x+131,y+103),(74,74),'332f40',10)
                poly(tex,[(x+41,y+167),(x+218,y+35),(x+158,y+135)],'332f40')
            cv.putText(tex,r.choice(['VITA','XI','NOVA','V / V']),(x+13,y+257),cv.FONT_HERSHEY_DUPLEX,1.92,color('252337'),5,cv.LINE_AA)
    mat=cv.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(corners))
    cv.warpPerspective(tex,mat,(W,H),dst=im,borderMode=cv.BORDER_TRANSPARENT)

def street(k):
    r=rng(k)
    j={3:0,7:1,12:2}[k]
    horizon=[685,630,704][j]
    vx=[1190,606,843][j]
    mist=['9b9290','d9bfcb','897393'][j]
    smoke=clouds(k)
    im=blend(color(['2a303b','212131','111527'][j]),color(mist),Y/horizon+smoke*.26)
    for depth in range(3):
        for x in range(0,W,49+depth*22):
            w=int(r.integers(46,144))
            a=horizon-int(r.uniform(71,435)/(depth*.48+1))
            box(im,x,a,w,H-a,'252733')
            box(im,x,a,w*.28,H-a,'41404c')
            box(im,x+w*.5,a-17,w*.31,17,'2e2f40')
            for n in range(3):
                line(im,[(x+17*n,a),(x+17*n,a-r.integers(14,87))],'31313f',2)
            for b in range(a+8,horizon,11):
                for u in range(x+5,x+w-5,10):
                    if r.random()<.28:box(im,u,b,5,2,r.choice(['908886','cdad8b','746b72']))
        im=blend(im,color(mist),.2+.61*np.exp(-((Y-horizon+50)/186)**2))
    if j==0:
        facade(im,r,[(-80,-120),(828,364),(840,707),(-10,890)],0)
        facade(im,r,[(1540,261),(2010,36),(2010,885),(1533,732)],0)
        for a in [118,432,596,1712]:
            for y in range(332,754,25):
                if r.random()<.5:box(im,a,y,7,r.integers(25,116),'1d1c26')
        for b in [20,86,119]:
            x=np.arange(W)
            line(im,np.c_[x,b+284*np.sin(x/700)+x*.04],'131724',3)
        for a in [995,1340]:
            glow(im,(a,700),(245,205),'923005')
            heat=clouds(a)
            fire=(1-np.abs(X-a+heat*29)/119)-(710-Y)/166+heat*.32
            mask=(Y<714)&(Y>404)&(np.abs(X-a)<208)
            im=blend(im,color('ed5214'),mask*np.clip(fire*3,0,1))
            im=blend(im,color('ffd385'),mask*(fire-.43)*2)
        for u in range(837,1510,9):
            b=int(r.uniform(12,78))
            box(im,u,717-b,14,b,'281f24')
            if r.random()<.24:line(im,[(u,711),(u-21,663-b)],'28212a',4)
    if j==1:
        glow(im,(650,471),(445,125),'201319')
        for shift in (0,16,25,79):
            line(im,[(0,642+shift),(1920,585+shift)],'262334',5)
        for a in range(0,W,70):
            line(im,[(a,642-a*.03),(a,737-a*.03)],'20212e',6)
        facade(im,r,[(1373,299),(1995,123),(1980,780),(1373,686)],1)
        for a in [1382,1502,1850]:
            line(im,[(a,348),(a,129)],'221f2c',7)
            line(im,[(a-21,141),(a+33,141)],'151924',3)
            oval(im,(a,129),(4,4),'fc4531')
            glow(im,(a,129),(30,20),'8e2421')
        for y in [305,316,333]:line(im,[(1303,y),(1920,y-148)],'272635',8)
        box(im,1401,411,124,210,'15131d')
        box(im,1402,412,99,6,'f68258')
        glow(im,(1443,419),(122,49),'723026')
    if j==2:
        facade(im,r,[(-77,-100),(592,184),(582,726),(-85,891)],2)
        facade(im,r,[(1103,158),(1556,-13),(1658,780),(1133,727)],2)
        facade(im,r,[(1514,-94),(2054,-175),(2040,901),(1641,780)],1)
        for a in (482,1110,1325):
            glow(im,(a,557),(170,300),'443035')
        for x in [192,1230,1617]:
            line(im,[(x,823),(x,391),(x+104,377)],'0f1421',9)
            line(im,[(x+64,382),(x+115,377)],'ffedc5',7)
            glow(im,(x+100,377),(108,56),'91613a')
    floor=[711,693,728][j]
    rip=noise(r,65,563)*3+noise(r,17,220)*4
    reflected=cv.remap(im,X+rip,2*floor-Y+rip*1.9,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
    ground=blend(reflected,color('191a23'),.54+.17*smoke+rip*.012)
    im[floor:]=ground[floor:]
    for a in range(-500,2650,345):
        line(im,[(vx,floor),(a,H)],'191920',3)
    for y in [739,762,796,844,938,1071]:
        line(im,[(0,y),(W,y)],'151823',3)
        line(im,[(0,y+3),(W,y+3)],'494450')
    if j==0:
        for a in r.uniform(0,W,1300):
            size=abs(a-vx)/18
            y=r.uniform(728,827)+size*1.9
            poly(im,[(a-size,y),(a-size*.36,y-size),(a+size*.75,y-size*.64),(a+size,y)],r.choice(['181720','262530','424045']),'343039',1)
        particles(im,'embers',6,240,'ffb16c')
    elif j==1:
        for y in (760,946):
            line(im,[(40,y),(1890,y-32)],'ab9b78',6)
        for a in r.uniform(40,1860,380):
            y=r.uniform(739,1070)
            oval(im,(a,y),(r.uniform(3,34),2),'767181',1)
        particles(im,'rain',21,1360,'666678')
    else:
        for a in range(0,W,286):
            poly(im,[(a,1028),(a+151,1028),(.68*(a+151)+.32*vx,925),(.68*a+.32*vx,925)],'77716a')
        particles(im,'rain',6,720,'534f63')
    im=blend(im,color(['f86427','a33242','f8ad45'][j]),np.exp(-((X-vx)/404)**2-((Y-floor)/103)**2)*.27)
    im=np.uint8(np.clip(im.astype('f')+(4*noise(r,W,H)+smoke*5)[...,None],0,255))
    mat=cv.getRotationMatrix2D((960,540),[2,-5,3][j],[1.08,1.16,1.12][j])
    return finish(cv.warpAffine(im,mat,(W,H)),k)

def abyss():
    r=rng(117)
    surf=clouds(75)
    im=blend(color('06141e'),color('6ca4af'),np.exp(-((X-686)/645)**2-Y/495)+surf*.08)
    for x in [481,550,799,865,972]:
        im=blend(im,color('95b7bb'),np.exp(-((X-x+Y*.39)/(23+Y*.073))**2-Y/520)*.44)
    for j in range(4):
        a=1604-j*171
        t=np.linspace(0,1.44,100)
        u=a-(680-81*j)*(1-np.cos(t))
        v=1140-j*43-(1265-111*j)*np.sin(t)
        for offset in (0,49):
            line(im,np.c_[u+offset,v],'12252f',33-4*j)
        for i in range(0,96,3):
            line(im,[(u[i],v[i]),(u[i+3]+49,v[i+3])],'11232a',4)
        im=blend(im,color('366375'),.19+surf*.03)
    for j in range(3):
        edge=800+j*118-(X-923)**2*(.00031+j*.00010)+surf*(72-j*8)
        stone=blend(color('030c14'),color('24414a'),surf*.36+noise(r,84,29)*.23+.29-j*.19)
        im[Y>edge]=stone[Y>edge]
    def coral(x,y,l,t,n):
        u=x+l*np.sin(t)
        v=y-l*np.cos(t)
        line(im,[(x,y),(u,v)],'591b2e' if n>3 else 'db4354',1+n*n*.37)
        if n:
            for s in (-1,1):coral(u,v,l*r.uniform(.56,.88),t+s*r.uniform(.12,.8),n-1)
    for a,b,l in [(138,994,239),(308,960,110),(1290,959,76),(1660,964,182),(1880,854,223)]:
        coral(a,b,l,r.uniform(-.34,.34),7)
        glow(im,(a,b-190),(140,240),'441016')
    for u,v,k in r.uniform([0,0,0],[1920,1080,1],(1960,3)):
        oval(im,(u,v),(1+k**12*5,1+k**12*3),'70b2b9' if k>.95 else '3d7582')
    for x,y,s in r.normal((765,376,13),(173,62,4),(67,3)):
        poly(im,[(x-s,y),(x,y-s*.23),(x+s,y),(x+1.53*s,y-s*.45),(x+s*1.45,y+s*.36),(x+s,y),(x,y+s*.25)],'17303b')
    return finish(im,17)
