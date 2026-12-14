import numpy as np
from eng.camera import ease, Camera3D
from eng.city import city
from eng.characters import Portrait, sword
from eng.draw import particles, draw_ink_slash, draw_tapered_stroke, line
from eng.fx import sky, finish, glow, speedlines, impact_frame


def render(f, n):
    time = max(f-3,0)/(n-4)
    swing = ease(time*1.4)
    image = sky('16112e','ea7c45')
    city(image,time,12)
    particles(image,'rain',f,1240,'8a839e',part=swing)
    glow(image,(940,464),(655,468),'f89a2c')
    speedlines(image,(920,510),f,'d9955c')
    camera = Camera3D((3*np.sin(time*3),1.4,0),(0,-1,9),roll=.19-.34*time)
    angles = np.linspace(-1.65,1.65,110)
    for index in range(16):
        path,_ = camera.project(np.c_[12*np.sin(angles),-1+np.sin(angles*2+time*5)*1.7+index*.12,10-5*np.cos(angles)])
        line(image,path,'ffaf23' if index%3 else 'fffcb4',3+index%4)
    hero = Portrait(image,'mlynar',(874+235*time,249+35*np.cos(time*5)),1.27+.24*time,.13-.25*swing,time).paint()
    tip = (2040,1200-1260*swing)
    sword(hero,tip)
    arc = [(-170,970),(530,894),(1180,782),(1790,tip[1]+110),(2190,tip[1]-280)]
    draw_ink_slash(image,arc,160,'ff9521','ffed79')
    draw_tapered_stroke(image,arc,81,'ffffed')
    glow(image,(1234,762),(720,168),'dc8712')
    particles(image,'embers',f,302,'fff799')
    return impact_frame(finish(image,f),f)
