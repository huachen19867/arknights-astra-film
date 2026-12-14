import numpy as np
import cv2
from eng.camera import Camera3D, rng, ease
from eng.draw import particles, oval, poly, line, draw_tapered_stroke
from eng.fx import sky, glow, finish, god_rays


def render(f, n):
    time = f/(n-1)
    burst = max(0,(f-200)/(n-201))
    opening = ease(burst*2.7)
    image = sky('0a1237','366daa')
    random = rng(22)
    cosmos = sky('02041b','252666')
    for left, top in ((410,510),(932,295),(1640,20)):
        glow(cosmos,(left,top),(485,183),'231346')
    particles(cosmos,'stars',0,3900,'a9d3ff')
    for left,top,size in random.random((195,3)):
        left *= 1920
        top *= 1080
        size = size**4*20+2
        line(cosmos,[(left-size,top),(left+size,top)],'d6edff')
        line(cosmos,[(left,top-size),(left,top+size)],'9cc9ff')
    center = np.array([960,361])
    for radius in range(120,1600,97):
        oval(image,center,(radius,int(radius*.61)),'508abf',1)
    angles = np.linspace(0,2*np.pi,146)
    unit = np.c_[np.cos(angles),np.sin(angles)*.64]
    radius = random.uniform(700,1350,(len(angles),1))*opening
    edge = center+unit*radius
    for direction,point in zip(unit[::3],edge[::3]):
        line(image,[point,point+direction*1400],'689ee2',1)
        if f>=200:
            path = point+np.arange(10)[:,None]*direction*62+random.normal(0,21,(10,2))
            line(image,path,'b7edff',2)
    if burst:
        mask = np.zeros(image.shape[:2],np.uint8)
        cv2.fillPoly(mask,[np.int32(edge)],255)
        cv2.copyTo(cosmos,mask,image)
        line(image,edge,'defaff',4)
        camera = Camera3D(roll=.13*burst,shake=9*np.exp(-burst*17),frame=f)
        count = 2850
        angle, radius, depth, size = random.random((4,count))
        angle *= 2*np.pi
        distance = (.1+radius**.48)*opening*10
        points = np.c_[distance*np.cos(angle),distance*.65*np.sin(angle)-1.75,6+depth*12-5*burst]
        screen,order = camera.sorted(points)
        spin = angle+burst*(depth+.1)*10
        lengths = (.5+size**9*39)*opening*9/points[:,2]
        along = np.c_[np.cos(spin),np.sin(spin)]*lengths[:,None]
        across = along[:,::-1]*[-1,1]*np.sin(spin[:,None]*2)*.49
        shards = np.stack([screen-along,screen+across,screen+along,screen-across*.3],1)
        for index in order:
            left,top = screen[index]
            if -90<left<2010 and -90<top<1170:
                ink = ('1a3366','355daa','87ceff','fbffff')[index%4]
                poly(image,shards[index],ink,'c3eeff' if lengths[index]>9 else None,1)
    god_rays(image,(950,332),'172556',f)
    oval(image,(960,1950),(1930,1170),'060e27')
    for radius in (1168,1171,1178):
        oval(image,(960,1950),(1930,radius),'81dfff',3)
    for index in range(120):
        left = random.uniform(66,1840)
        height = 830+random.uniform(15,210)
        line(image,[(left,1080),(left,height)],'193969',random.integers(8,36))
    for level in (842,885,920):
        oval(image,(960,level),(575,63),'74caff',3)
        oval(image,(960,level),(462,44),'e4ffff',2)
    top = 931-570*ease(time*2)-600*ease(burst*13)
    width = 5+33*ease(time*2)+94*np.exp(-burst*8)*(f>=200)
    glow(image,(960,(top+926)/2),(width*2,535),'41aaff')
    poly(image,[(960-width,top),(960+width,top),(974,961),(946,961)],'ffffff')
    glow(image,center,(359,102),'6acaff' if f>=200 else '183b6f')
    draw_tapered_stroke(image,[(120,361),center,(1810,361)],7+opening*9,'eaffff')
    return finish(image,f)
