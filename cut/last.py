from .common import *
from plates.orbit import port
from plates.spillway import land

@lru_cache(4)
def setting(k):
    if k==20:
        im=cv.GaussianBlur(cv.resize(cv.resize(land()[0],(120,68)),SIZE),(33,33),7)
        return tint(im,'6aa997',.22)
    r=rng(k)
    if k==21:
        im=sky('5088ae','fffadd')
        im=np.uint8(np.clip(im.astype('f')+clouds(239)[...,None]*26,0,255))
        glow(im,(1265,259),(484,405),'797658')
        for j in range(2):
            for a in range(-25,W,131):
                h=int(r.uniform(198,650)+abs(a-780)*.19-j*124)
                c='778597' if not j else '5c6671'
                box(im,a,H-h,121,h,c)
                box(im,a,H-h,56,h,'e2e1d6')
                for y in range(H-h+15,H,24):box(im,a+5,y,106,7,'99afbc')
                for x in [15,36,105]:box(im,a+x,H-h,5,h,c)
            im=tint(im,'f9eed4',.36)
        return im
    if k==23:
        im=sky('110d20','b62430')
        im=np.uint8(np.clip(im.astype('f')+clouds(104)[...,None]*26,0,255))
        for layer in range(3):
            for a in range(-60,W,91):
                h=int(r.uniform(140,496)+abs(a-900)*.24-layer*66)
                w=int(r.integers(55,130))
                c=['432131','231324','120f1d'][layer]
                box(im,a,H-h,w,h,c)
                for u in range(a,a+w,19):
                    box(im,u,H-h-22,12,34,c)
                    for v in range(H-h+19,H,44):
                        if r.random()<.2:box(im,u,v,4,15,'eb864e')
                if r.random()<.35:
                    poly(im,[(a,H-h),(a+w*.48,H-h-222),(a+w,H-h)],c)
                    line(im,[(a+w*.48,H-h-274),(a+w*.48,H-h)],c,2)
            im=tint(im,'a72325',.098)
        return im
    im=sky('202849','fcd091')
    im=np.uint8(np.clip(im.astype('f')+clouds(170)[...,None]*18,0,255))
    glow(im,(1240,705),(699,252),'a66828')
    particles(im,'stars',0,490,'c1bfb9')
    for i,c in enumerate(['8b6672','5b5066','2d2a3b','181827']):
        x=np.arange(1920)
        y=764+i*93+63*np.sin(x*.004+i*2)
        for j in [11,27,78,265]:
            y+=np.interp(x,np.linspace(0,W,j),r.normal(0,29*(11/j)**.6,j))
        poly(im,[*zip(x,y),(1920,1080),(0,1080)],c)
    return im

def droplet(im,x,y,r):
    x,y,r=int(x),int(y),max(2,int(r))
    a,b=max(0,x-r),min(W,x+r+1)
    c,d=max(0,y-r),min(H,y+r+1)
    if a>=b or c>=d:return
    v,u=np.mgrid[c:d,a:b].astype('f')
    rad=((u-x)**2+(v-y)**2)/r**2
    scale=-1.42+rad*1.03
    patch=cv.remap(im,x+(u-x)*scale,y+(v-y)*scale,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
    patch=blend(patch,color('d9ffff'),.84*rad**7+.26*(v-y)/r)
    cv.copyTo(patch,np.uint8(rad<1),im[c:d,a:b])
    oval(im,(x-r*.29,y-r*.64),(r*.21,r*.066),'fffde7',angle=-21)
    oval(im,(x+r*.54,y+r*.47),(r*.06,r*.04),'a7fffe')

def rings(im,f,q):
    for j in range(5):
        rad=(147+72*j)*q
        t=np.arange(181)*pi/90+f*.018*(-1)**j
        xyz=np.c_[np.cos(t),np.sin(t),np.sin(t)*.42]*rad
        angle=f*.022+j*.64
        xyz=xyz@np.array([[cos(angle),0,sin(angle)],[0,1,0],[-sin(angle),0,cos(angle)]])+[0,0,1050]
        p,z=Camera3D(roll=f*.003).project(xyz)
        line(im,p,'cba763' if j%2 else '62dfff',2)
        for i in range(0,179,5):
            line(im,[p[i],p[i]+(p[i]-[960,540])*.074,p[i+2]],'d7f8ff',2)
    glow(im,(960,540),(332,361),'144688')

def convoy(im,f):
    r=rng(206)
    x=111+f*.84
    y=784
    ink='191828'
    poly(im,[(x,y-131),(x+331,y-134),(x+410,y-184),(x+627,y-184),(x+704,y-115),(x+968,y-82),(x+873,y+18),(x+95,y+24)],ink)
    for u in range(18,850,45):
        h=r.integers(98,170)
        box(im,x+u,y-h,39,h-98,ink)
        if u%3==0:box(im,x+u,y-h-46,7,55,ink)
        for v in range(28,87,15):
            if r.random()<.46:box(im,x+u,y-v,16,3,'c09668')
    for u,h in [(173,268),(213,324),(480,342),(559,275),(776,182)]:
        box(im,x+u,y-h,32,h-119,ink)
        line(im,[(x+u+16,y-h-92),(x+u+16,y-h)],ink,4)
        box(im,x+u-10,y-h+21,53,12,ink)
        oval(im,(x+u+16,y-h-92),(3,3),'fc5c44')
    for u in range(99,843,128):
        box(im,x+u,y-12,101,44,'11121d')
        oval(im,(x+u+48,y+23),(57,23),'11121d')
    # A continuous raised causeway supports all seven tread units.
    box(im,0,y+44,W,256,'1b1926')
    for u in range(0,W,74):
        a=u-(f*.7)%74
        line(im,[(a,y+48),(a+26,y+60)],'34303d',3)
    box(im,0,y+43,W,3,'6a4950')
    oval(im,(x+466,y+48),(491,16),'0b0f1a')
    for u in range(99,843,128):
        for v in range(5):
            oval(im,(x+u+6+v*20,y+29),(8,8),'292331')
    for i in range(79):
        d=(i*71+f*1.7)%590
        xx=x+170-d
        oval(im,(xx,y+40-sin(i*7+f*.013)*d*.087),(16+d*.116,5+d*.072),'393043')
    for i in range(3):
        xx=np.arange(W)
        yy=916+i*61+29*np.sin((xx+f*(1+i))*.007+i*2)+14*np.sin(xx*.031+f*.044)
        poly(im,[*zip(xx[::6],yy[::6]),(W,H),(0,H)],['252030','131420','0b0c13'][i])
    for u in range(14):
        a=(u*183-f*3.2)%2020-50
        h=874+u%4*19
        box(im,a,h,8,H-h,'10121b')
        box(im,a-3,h,14,7,'a4764e')

    glow(im,(1250,705),(477,175),'a86229')

def last(k,f,n):
    t=f/(n-1)
    if k==20:
        im=lens(setting(20),1.2+t*.21,-4+t*7,0,122*t)
        x=933+103*sin(4*t)
        y=567-716*ease((t-.26)/.78)
        shift=716*ease((t-.26)/.78)
        s=np.linspace(0,1,90)
        leaf=np.c_[x+(1-s)*1090,591+348*(1-s)-126*np.sin(s*pi)+shift*.94]
        ribbon(im,leaf,105*np.sin(pi*s)**.75,'3b5933')
        line(im,leaf,'edcb68',3)
        for j in range(26):
            u,v=leaf[87-j*3]
            oval(im,(u,v-29),(29,11),'a66c25',angle=-53)
            oval(im,(u+7,v-34),(21,8),'f6ce5f',angle=-53)
        droplet(im,x,y,50+92*t)
        drift(im,f,'fff4bb',193,98,-2)
        if f>190:im=mix(im,setting(21),ease((f-190)/50))
    elif k==21:
        im=lens(setting(21),1.15+.23*t,4-8*t,65*t,1-151*t)
        for j in range(16):
            x=201*j-f*1.6
            line(im,[(x-705,0),(x+125,H)],'d6ebeb',3)
        for a,b,z in rng(210).uniform((0,0,0),(W,H,1),(94,3)):
            droplet(im,a+36*sin(b+t*8),(b-f*(1+z*4))%1270-80,6+z**4*51)
        droplet(im,827+114*sin(t*pi),1032-1380*t,90+156*sin(t*pi))
        if f>177:
            b=heavens()[1].copy()
            front,mask=port()
            cv.copyTo(front,mask,b)
            im=mix(im,b,ease((f-177)/63))
    elif 23<=k<=26:
        im=lens(setting(23),1.16+.26*t,5-9*t,45-98*t,68-123*t)
        if k==23:im=mix(bg(22),im,ease(f/74))
        drift(im,f,'ff6535',55,570,-5)
        if k==23:crystals(im,f,90,False,.19+t*.69)
        if k==24:
            crystals(im,f,122,True,.13+ease((f-17)/55)*.84)
            burst(im,f,40,'bcffff')
        if k==25:
            rings(im,f,ease(f/40))
            burst(im,f,40,'ffc467')
        if k==26:
            for j in range(5):
                s=max(.01,1-f/60)
                oval(im,(960,519),((331+j*72)*s,(335+j*78)*s),'fb3047',4)
            for g in (50,68,94,130):
                burst(im,f,g,'ff593e',(960+int(351*sin(g)),481+int(227*cos(g))))
                if g<=f<g+4:im=impact_frame(im,f-g)
    elif k==27:
        idx=f//10
        im=lens(bg([3,7,12,12,7,17,2,22,22,17,2,3][idx%12]),1.18+.17*(f%10)/10,(-1)**idx*4)
        im=tint(im,'111424',.54)
        if f>=202:im=mix(im,setting(23),ease((f-202)/38))
        for j in range(min(12,idx+1)):
            a=j*pi/6+t*3
            v=np.linspace(0,1,91)
            phase=a+v*(.6+t)
            radius=(1-v)*1360+125+77*sin(f*.037)
            p=np.c_[960+np.cos(phase)*radius,540+np.sin(phase)*radius*.81]
            ribbon(im,p,5+22*np.sin(v*pi),PALETTE[j])
            line(im,p,'fff7df',2)
            oval(im,p[-1],(12,12),PALETTE[j])
        glow(im,(960,540),(192,186),'486b8c')
        if f>=240:
            w=8+int(171*ease((f-240)/57))
            box(im,960-w,0,w*2,H,'f4feff')
            glow(im,(960,531),(w*3,935),'84bfff')
            burst(im,f,247,'aef6ff')
        if f%10==0:flash(im,0,.27)
        im=tint(im,'ffffff',ease((f-295)/25))
    else:
        if f<160:
            im=cv.flip(bg(22),0)
            yy,xx=np.mgrid[:270,:480].astype('f')
            dx=xx-249
            dy=(yy-155)*3
            dist=np.hypot(dx,dy)
            wavefront=np.float32(max(0,f-5)*3.1)-dist
            delta=13*np.cos(wavefront*.24)*np.exp(-np.abs(wavefront)*.014)*(wavefront>0)
            im=cv.remap(im,cv.resize(xx*4+delta,(W,H)),cv.resize(yy*4+delta*1.7+np.sin(yy*.55+f*.04)*2,(W,H)),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
            im=tint(im,'08122a',.26)
            if f<6:droplet(im,995,110+f*95,29)
            for j in range(9):
                a=f-5-j*5
                if a>=0:
                    rad=(a+1)**.86*15
                    oval(im,(995,622),(rad,rad*.33),'94c9e3',2)
                    oval(im,(995,626),(rad,rad*.33),'0c1731',3)
            im=tint(im,'ffffff',1-ease(f/6))
            if f>100:im=mix(im,setting(28),ease((f-100)/60))
        else:
            im=setting(28).copy()
            back=im.copy()
            convoy(im,f-160)
            im=mix(back,im,ease((f-160)/32))
            im=lens(im,1.19-.19*ease((f-160)/290),0,0,0)
            drift(im,f,'ffde99',78,126,-.65)
            if f>240:
                alpha=ease((f-240)/60)*ease((454-f)/46)
                caption(im,'大 地 长 夜 与 微 光',271,77,alpha)
                caption(im,'T H E    L O N G    N I G H T',357,22,alpha*.93)
            im=tint(im,'000000',ease((f-411)/66))
    return im

