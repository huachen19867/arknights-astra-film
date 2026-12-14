from stage import *


def render(frame):
    cel = stage(frame,zoom=1.18+.002*(frame%120))
    rng = np.random.default_rng(73)
    warmth = unit((frame-112)/26)*unit((212-frame)/24)
    if frame<212:
        view = cam.Camera3D((1.4*sin(frame*.017),-6+frame*.018,.52),(0,9,3.9),focal=1160)
        for depth in range(36,3,-4):
            for side in (-1,1):
                edge = side*(4+rng.random()*2)
                height = rng.uniform(4,17)
                def face(coords):
                    return view.project([(edge+side*offset,depth+back,level) for offset,back,level in coords])[0]
                wall = face([(0,0,0),(0,0,height),(0,2,height-.6),(0,2,height+.4),(0,4,height-1),(0,4,0)])
                cel.fill(wall,'#20243a')
                cel.line(wall[1:5],7,'#d2deea')
                for row in range(1,int(height)):
                    cel.line(face([(0,.3,row),(0,3.7,row)]),4,'#56617b')
                cel.fill(ellipse(wall[2],12,9),red,.5+.5*sin(frame*.15))
        fx_act.ground_crack(cel,fx_act.ground_proj(cy=995),3.3,1,lip='#b5baca')
        for idx in range(14):
            depth = (idx*3.67-frame*.065)%17+1
            pos = view.project([(sin(idx*34)*5,depth,2.6+1.9*cos(idx*4+frame*.02))])[0][0]
            crystal = Pen(cel,pos,234/depth,idx+frame*.014)
            angles = np.arange(7)*pi/3+frame*.038+idx
            girdle = np.stack([.59*np.cos(angles),.23*np.sin(angles)],1)
            for facet in np.argsort(np.sin(angles[:-1]+pi/6)):
                intensity = cos(angles[facet]+.36)
                color = '#675f85' if intensity>.78 else '#332843' if intensity>0 else '#110f20'
                left,right = girdle[facet:facet+2]
                crystal.fill([left,(.08,-1.65),right],color,.011)
                crystal.fill([left,(-.14,1.08),right],'#27233e' if intensity>.6 else '#0c0c1b',.012)
                if intensity>.87:
                    crystal.line([(.08,-1.65),left,(-.14,1.08)],'#e48a92',.009)
    if warmth:
        cel.fill([(0,0),(1920,0),(1920,1080),(0,1080)],'#b96128',.62*warmth)
        for idx in range(24):
            cel.fill(ellipse((960,605),1100-idx*41,380-idx*15),gold,.047*warmth)
        for radius in (179,303,420,544):
            angles = np.arange(13)*pi*5/6+frame*4/radius
            points = [960,530]+radius*np.stack([np.cos(angles),np.sin(angles)],1)
            cel.line(points,2,white,alpha=.77*warmth)
            cel.line(ellipse((960,530),radius,radius),3,gold,alpha=warmth)
            for point in points:
                cel.fill(ellipse(point,7,7),white,warmth)
        for idx in range(100):
            petal = Pen(cel,((idx*167+frame*5)%1960,(idx*101+frame*3)%1100),8+idx%20,idx+frame*.043)
            petal.fill([(0,0),(.5,-.4),(1.4,0),(.6,.32)],white,0,warmth)
    if frame>=200:
        lift = unit((frame-200)/62)
        spread = unit((frame-236)/54)
        pose = dict(hR=(.48,.43,-.45+.54*spread),hL=(.48,.43,-.45+.54*spread))
        actor(cel,'amiya',frame,(966+70*sin(frame*.048),568-205*lift),315-176*spread,yaw=-.45+.76*lift,pitch=-.38+.47*lift,wind=.18*sin(frame*.12),pose=pose,rings=max(0,(frame-248)//4))
    image = finish(cel,frame,'gold' if warmth else 'storm','snow' if frame<310 else None)
    if frame<120:
        particles(image,frame,'ash',160)
    if frame>=290:
        particles(image,frame,'rain',(frame-289)*18)
    return image
