import numpy as np
from .camera import Camera3D, rng
from .draw import line, poly, oval


def city(image, time, mode):
    random = rng(34)
    gold = mode == 12
    camera = Camera3D((time*4,0,0), (2, -4 if gold else -1, 12), roll=-.18 if mode==7 else .09*time)
    for depth in (31, 20, 12, 8):
        fill = {31:'414064',20:'282947',12:'161930',8:'0b1022'}[depth]
        for index in range(-8,9):
            left = index*3.6
            if abs(left-2)<depth*.46:
                continue
            top = random.uniform(-15,-2)
            width = random.uniform(2.4,3.6)
            def project(coords):
                return camera.project([(left+across,level,depth) for across,level in coords])[0]
            poly(image,project([(0,top),(width,top),(width,15),(0,15)]),fill)
            accent = random.choice(['f66030','ffb458'] if mode==3 else ['3688ba','8362b1','e14977'])
            line(image,project([(0,top+15),(0,top),(width,top)]),accent,2)
            line(image,project([(.4,top),(.4,top-1.6)]),fill,4)
            windows = np.arange(top+.4,8,.56)
            coords = np.array([[[left+.32,level,depth],[left+width-.27,level,depth]] for level in windows])
            screen,_ = camera.project(coords)
            for segment in screen:
                if -80 < segment[0,1] < 1140 and -400 < segment[0,0] < 2000:
                    line(image,segment,accent if random.random()<.21 else '343855',2)
            if mode!=3 and depth<18:
                sign = project([(.2,top+1),(1.4,top+1),(1.4,top+5),(.2,top+5),(.2,top+1)])
                line(image,sign,accent,6)
                for mark in range(5):
                    level = top+1.4+mark*.7
                    line(image,project([(.4,level),(1,level+.23),(.55,level+.43)]),accent,4)
                if gold:
                    for across,level,flight in random.random((18,3)):
                        start = sign[0]+(sign[2]-sign[0])*[across,level]
                        center = start+(start-[960,540])*time*flight
                        poly(image,center+np.array([[-8,-14],[12,2],[1,23]])*flight,accent,'ffe7b9',1)
