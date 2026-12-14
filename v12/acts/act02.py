from stage import *


def panels(cel,frame):
    board = manga.Art(1,1)
    board.c = cel
    elapsed = frame-500
    edges = [0,425+42*sin(elapsed*.11),813-40*sin(elapsed*.13),1450]
    for idx in range(3):
        top,bottom = edges[idx:idx+2]
        shape = [(0,top-300 if not idx else top),(1920,top-215),(1920,bottom-215),(0,bottom)]
        cel.ctx.save()
        cel._path(shape)
        cel.ctx.clip()
        cel.fill(shape,['#332342','#122b49','#111120'][idx])
        board.hatch(shape,-.23,gap=13,w=2)
        for row in range(0,420,17):
            for col in range(0,1920,19):
                if col<290 or col>1620:
                    cel.fill(ellipse((col,top+row-col*.11),3,3),black,.65)
        if not idx:
            actor(cel,'chen',frame,(400+elapsed*4,134),144,yaw=.38*sin(elapsed*.09),pose=fig_pose.seq(elapsed,[(0,'punch_wind'),(15,'punch_hit'),(70,'punch_follow')]),held=False)
            prop('chen',Pen(cel,(1050+elapsed*16,175-1.4*elapsed),102,elapsed*.32),frame,red)
        elif idx==1:
            catch = unit((elapsed-40)/18)
            if elapsed>=40:
                arc(cel,frame,(850,628),-.16,blue,44+catch*53)
            actor(cel,'amiya',frame,(1290-340*catch,454-36*sin(pi*catch)),93,guard=True,held=elapsed>=40,pose=fig_pose.seq(elapsed,[(0,'push_off'),(40,'leap'),(59,'twist_open')]),yaw=-.41+.57*catch,blade=-2.88)
        else:
            for sign,color in [(-1,red),(1,blue)]:
                arc(cel,frame,(980,922+sign*3*(elapsed-64)),sign*.32,color,36+65*unit((elapsed-60)/7))
        cel.ctx.restore()
        if idx:
            cel.line(shape[:2],35,black)
            cel.line(shape[:2],5,white)


def render(frame):
    cel = stage(frame,'neon' if frame>=620 else 'city',1.32)
    if frame<410:
        scale = 300*(1-unit((frame-365)/26))
        for idx in range(6):
            pen = Pen(cel,(960,465+60*sin(frame*.08)),scale,idx*pi/3+frame*.035)
            pen.line([(0,0),(1,0)],blue,.051)
            pen.line([(0,0),(1,0)],white,.017)
            for sign in (-1,1):
                for step in (.39,.63,.76):
                    pen.line([(step,0),(step+.15,.18*sign)],white,.024)
                pen.line([(.43,0),(.32,.23*sign),(.14,.27*sign)],blue,.028)
        if frame>=365:
            arc(cel,frame,(960,1470-41*(frame-365)),-.18,red,310)
    elif frame<500:
        age = frame-460
        close = unit((frame-435)/19)*(1-unit((frame-478)/12))
        slash = unit((age+2)/12)
        pose = fig_pose.sprint(frame/15) if frame<437 else fig_pose.seq(frame,[(437,'run_contact'),(458,'punch_wind'),(466,'punch_hit'),(499,'punch_follow')])
        actor(cel,'chen',frame,(680+unit((frame-410)/36)*326,260+close*235+32*sin(frame*.39)),72+close*252,yaw=-.41+.8*unit((age+10)/13),pitch=.14*cos(frame*.19),wind=-.35,pose=pose,blade=-.37-2.5*slash)
        if age>=0:
            cel.fill([(0,0),(1920,0),(1920,1080),(0,1080)],red,.23*(1-age/40))
            arc(cel,frame,(960,1120-age*6),-.52+.024*age,red,147)
            for idx in range(24):
                cel.fill(sumi.blob(idx*86,1070-age*9+83*sin(idx+age*.19),48+age,np.random.default_rng(idx),.35,1.4),'#fa5160',.24)
        if age in (2,3):
            image = old.pixels(cel)[:,:,:3].copy()
            mask = image[:,:,2].astype(float)>image[:,:,0]*1.7
            mono = cv2.threshold(cv2.cvtColor(image,cv2.COLOR_BGR2GRAY),94,255,age-2)[1]
            image[~mask] = mono[~mask,None]
            image[mask] = (19,0,255)
            return image
    elif frame<580:
        panels(cel,frame)
    else:
        age = frame-580
        if age<46:
            for sign in (-1,1):
                center = V([960+sign*(426+age*22),1110])
                old.fx_fire.flames(cel,[center-[510,0],center+[510,0]],1220-age*21,t=frame/24,n=14,rows=2)
                arc(cel,frame,(960,530+age*age*.74),sign*(.49+.004*age),red if sign<0 else blue,171-age*3)
        particles_layer = old.pixels(cel)[:,:,:3].copy()
        particles(particles_layer,frame,'embers',530)
        old.pixels(cel)[:,:,:3] = particles_layer
    return finish(cel,frame,'fire' if 460<=frame<500 or 580<=frame<619 else 'rain','rain' if not 500<=frame<580 else None)
