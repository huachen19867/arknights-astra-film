import numpy as np
from eng.characters import Portrait
from eng.city import city
from eng.camera import ease, rng
from eng.draw import particles, draw_tapered_stroke
from eng.fx import sky, glow, finish, god_rays


def render(f, n):
    time = f/(n-1)
    image = sky('211933','ec552e')
    city(image,time,3)
    for left, height in rng(30).uniform((0,130),(1920,650),(84,2)):
        height *= .91+.12*np.sin(left+f*.12)
        draw_tapered_stroke(image,[(left,1150),(left+50,1060-height*.6),(left,1080-height)],75,'bf3528')
    glow(image,(310,739),(680,420),'ff6923')
    god_rays(image,(1470,-320),'291324',f)
    particles(image,'snow',f,650,'cfb4aa')
    Portrait(image,'amiya',(955,563-89*ease(time*2)),2.33+.59*time,-.06+.04*time,time).paint()
    particles(image,'embers',f,162,'ffab49')
    particles(image,'embers',f,64,'fff7b3',60)
    return finish(image,f)
