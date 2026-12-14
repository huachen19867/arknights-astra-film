import numpy as np
from eng.camera import ease, rng
from eng.city import city
from eng.characters import Portrait, sword
from eng.draw import particles, draw_ink_slash, draw_tapered_stroke
from eng.fx import sky, finish, glow, speedlines


def render(f, n):
    time = f/(n-1)
    dash = ease((time-.16)*1.65)
    image = sky('05091a','315f8c')
    city(image,time*3,7)
    glow(image,(1040,325),(770,420),'144484')
    particles(image,'rain',f,1600,'477099')
    speedlines(image,(520,485),f,'446599')
    hero = Portrait(image,'chen',(1220-776*dash,301+84*np.sin(time*5)),1.61+.38*dash,-.53+.24*dash,time).paint()
    tip = (2030,1220-1250*dash)
    sword(hero,tip)
    level = tip[1]
    arc = [(-270,440+time*690),(350,971),(1080,848),(1750,level+166),(2060,level-260)]
    draw_ink_slash(image,arc,102,'ab0229','ff4233',21)
    draw_tapered_stroke(image,arc,18,'fff3b3')
    for left,base,size in rng(84).random((46,3)):
        top = 959-left*left*385-(base+time*3)%1*174
        draw_tapered_stroke(image,[(left*1920,top),(left*1920+25,top-60),(left*1920+12,top-size*121)],4,'fd655e')
    glow(image,(1370,level+224),(578,143),'aa121b')
    particles(image,'rain',f,210,'adceeb',43)
    return finish(image,f)
