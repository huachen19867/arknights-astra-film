import numpy as np
from eng.camera import rng
from eng.characters import Portrait
from eng.draw import draw_tapered_stroke, particles, oval, line, ribbon
from eng.fx import sky, finish, glow, god_rays


def tide(image, time, front):
    random = rng(65+front)
    for side in (-1,1):
        for index in range(68):
            phase = np.linspace(0,1,87)
            angle = phase*4.7+time*.7+index*.003
            radius = (1-phase)*random.uniform(670,935)
            left = 960+side*(754+radius*np.sin(angle-1.58))
            top = 587+radius*np.cos(angle-1.58)+random.normal()*38
            top += 54*np.sin(phase*13+time*8+index*.08)+front*232
            top -= front*240*np.sin(phase*5)
            spine = np.c_[left,top]
            ink = random.choice(['50072c','a20738','f80b3a','ff6273'] if front else ['091c4e','084d83','008eb8','55fcff'])
            ribbon(image,spine,np.sin(phase*np.pi)*random.uniform(1,53 if index<25 else 6),ink)


def render(f, n):
    time = f/(n-1)
    image = sky('063862','02091f')
    glow(image,(977,240),(663,520),'007eae')
    god_rays(image,(830,-370),'164571',f)
    tide(image,time,0)
    random = rng(98)
    for side in (-1,1):
        for index in range(28):
            left,top = 960+side*random.uniform(530,1010),1030
            for step in range(9):
                end = (left+random.normal()*43,top-random.uniform(39,96))
                line(image,[(left,top),end],'380e37',21-step*2)
                draw_tapered_stroke(image,[(left,top),end,(end[0]+side*45,end[1]-68)],11,'dc154b')
                oval(image,end,(3,3),'ff7073')
                left,top = end
    particles(image,'snow',-f,770,'32d6ed')
    Portrait(image,'skadi2',(977,281+26*np.sin(time*9)),1.13+.16*time,.09*np.cos(time*7),time).paint()
    tide(image,time,1)
    for side in (-1,1):
        phase = np.linspace(0,1,120)
        for index in range(42):
            radius = (1-phase)*492+random.uniform(-67,67)
            angle = phase*5.7+time*.84-1.39
            left = 960+side*(708+radius*np.sin(angle))
            top = 756+radius*np.cos(angle)+index*2+35*np.sin(phase*8+time*9)
            ink = ('0d1d4d','084275','048ab0','51eef9','bfffff')[min(4,index//10)]
            ribbon(image,np.c_[left,top],np.sin(phase*np.pi)*random.uniform(3,44 if index<30 else 9),ink)
    particles(image,'petals',-f,150,'fa2852')
    glow(image,(305,886),(420,185),'650627')
    return finish(image,f)
