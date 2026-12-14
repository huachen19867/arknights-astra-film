import numpy as np
import cv2
from eng.camera import rng, ease
from eng.characters import Portrait
from eng.draw import draw_ink_slash, particles, oval, line, poly
from eng.fx import sky, god_rays, finish
from eng.palette import color


def rice(image, frame, front, growth):
    random = rng(19+front)
    for left,base,size in random.random((210 if front else 540,3)):
        left *= 1920
        level = 1140 if front else 738+340*base
        size = (.42+size)*(.48 if not front else 1.52)*np.clip(growth*2-abs(left-960)/840,.03,1)
        sway = np.sin(left*.009+frame*.044)
        tip = (left+size*(55+32*sway),level-152*size)
        ink = '865325' if front else 'b87f32'
        line(image,[(left,level),tip],ink,2)
        poly(image,[(left,level),(left-21*size,level-110*size),(left+11,level-42*size)],'226555')
        for index in range(9):
            center = (tip[0]+index*size*6,tip[1]+size*(.97*index*index-7*index+index%2*8))
            oval(image,center,(3*size,8*size),'ffdb66' if index%2 else 'eea638',angle=28-index*8)


def render(f, n):
    time = f/(n-1)
    growth = ease(time*1.55)
    image = sky('75b5ac','ffe6b1')
    oval(image,(1420,246),(146,146),'fff1b6')
    random = rng(82)
    horizontal = np.arange(-20,1960,6)
    for index,ink in enumerate(('9dc6b5','72aba0','397e79','20575a')):
        level = 507+index*76
        heights = np.interp(horizontal,np.arange(-20,2140,120),random.uniform(-320,0,18))
        heights += random.normal(0,8,len(horizontal))+26*np.sin(horizontal*.048)
        ridge = np.c_[horizontal,level+heights]
        poly(image,[*ridge,(1940,850),(0,850)],ink)
        for left,top in ridge[::3]:
            line(image,[(left,top),(left-54,top+random.uniform(24,184))],'90bc9c',2)
        cv2.rectangle(image,(0,level-28),(1920,850),color('d9dab0'),-1)
    poly(image,[(0,685),(1920,713),(1920,1080),(0,1080)],'966548')
    for left,top in random.uniform((0,710),(1920,1080),(121,2)):
        line(image,[(left,top),(left+36,top-21),(left+96,top-16)],'523a31',2)
    oval(image,(960,802),(1400*growth,411*growth),'478b64')
    for index in range(8):
        oval(image,(960,794),((growth*1290+index*161)%1310,40+index*34),'d2e693',3)
    god_rays(image,(1430,-94),'1c180b',f)
    rice(image,f,False,growth)
    for side in (-1,1):
        lift = side*100+41*np.sin(time*7+side)
        draw_ink_slash(image,[(972,790),(960+side*501,698),(960+side*843,437+lift),(960+side*642,304+lift),(960+side*487,395+lift)],87,'135658','5fdabe',34+side)
    Portrait(image,'shu',(962,273),.92+.08*time,-.06,time).paint()
    rice(image,f,True,growth)
    particles(image,'petals',f,110,'ffd245')
    return cv2.addWeighted(finish(image,f),.46,image,.54,0)
