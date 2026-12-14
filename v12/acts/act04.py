from stage import *


def alley(cel,frame):
    phase = frame-1280
    view = cam.Camera3D((1.9*sin(phase*.028),-7+phase*.012,2.35),(0,6,1.73),focal=1370)
    def project(points):
        return view.project(points)[0]
    cel.fill([(0,0),(1920,0),(1920,1080),(0,1080)],'#171229',.58)
    for row in reversed(range(29)):
        depth = row*.52-3
        level = max(0,row-9)*.105
        floor = project([(-6,depth,level),(6,depth,level),(6,depth+.52,level),(-6,depth+.52,level)])
        cel.fill(floor,'#363447' if row%2 else '#292a40')
        cel.line(floor[:2],3,'#88869a')
        for col in range(-7,8):
            offset = (col+.5*(row%2))*.73
            cel.line(project([(offset,depth,level),(offset,depth+.52,level)]),3,black)
        if row%6==0:
            for side in (-1,1):
                base,top = project([(side*3.3,depth,level),(side*3.3,depth,level+3.5)])
                size = (base[1]-top[1])*.062
                cel.line([base,top],size*.39,black)
                for idx in range(13):
                    cel.fill(ellipse(top,size*(7-idx*.48),size*(7-idx*.48)),gold,.042)
                lamp = Pen(cel,top,size)
                lamp.fill([(-1,-1),(1,-1),(.57,1),(-.57,1)],'#ffdb93',.16)
                lamp.fill([(-1.4,-1),(0,-2),(1.4,-1)],black)
                cel.line([base,base+[0,size*7]],size*.64,gold,alpha=.27)
    for idx in range(7):
        depth = 1+idx%3
        across = (idx-3)*1.02
        fall = unit((phase-80-idx*4)/9)
        base,head = project([(across,depth,0),(across+fall*.61,depth,1.67-1.34*fall)])
        cel.fill(ellipse(head,27,34),black)
        cel.fill([base+[-65,0],head+[-42,21],head+[38,19],base+[69,0]],black)
        cel.line([head-[16,0],head+[12,-3]],4,red)
    if frame>=1360:
        for idx in range(48):
            age = phase-80-idx*1.55
            if age<0:
                continue
            across,depth = ((idx%7-3)*1.02,1+idx%3) if idx<7 else (3.6*sin(idx*43),-2+idx%10*.63)
            high = max(0,5-age*.75)
            tip,end = project([(across+high*.25,depth,high),(across+.51+high*.25,depth,high+2.2)])
            length = np.linalg.norm(tip-end)
            cel.line([tip,end],length*.095,blue,alpha=.23)
            prop('texas2',Pen(cel,end,length/4.55,np.arctan2(*(tip-end)[::-1])+.045),frame,'#87beff')
            if 6.7<age<16:
                old.splash(cel,tip,age-6.7,17)
        if phase<116:
            arc(cel,frame,(960,260+(phase-80)*31),-.48,'#a6cdff',74)
    if phase>=60:
        leap = unit((phase-60)/20)
        pose = fig_pose.seq(phase,[(60,'push_off'),(69,'leap'),(80,'land'),(114,'twist_open'),(180,'guard')])
        actor(cel,'texas2',frame,(420+640*leap+120*cos(phase*.07),315-124*sin(leap*pi)+25*sin(phase*.16)),62+16*leap,yaw=.43*sin(phase*.076),wind=.39,pose=pose)


def abyss(cel,frame):
    age = frame-1460
    cel.fill([(0,0),(1920,0),(1920,1080),(0,1080)],'#041529',.95)
    for idx in range(-6,7):
        center = 960+idx*192+105*sin(age*.022)
        height = 490+220*cos(idx*5)+380*unit(1-age/41)-age*.92
        tower = Pen(cel,(center,height),105+19*cos(idx))
        tower.fill([(-1,10),(-1,0),(-.65,.1),(0,-2.35),(.65,.1),(1,0),(1,10)],'#071021')
        for offset in (-.5,0,.5):
            tower.fill([(offset-.11,2),(offset-.11,.6),(offset,.29),(offset+.11,.6),(offset+.11,2)],'#224263',0)
    for idx in range(90):
        pos = ((idx*231.7+32*sin(idx+age*.04))%1920,(idx*51-age*(1+idx%6))%1100)
        cel.line(ellipse(pos,3+idx%10,3+idx%10),2,'#66bece',alpha=.52)
    if age<40:
        arc(cel,frame,(960,age*35),.11*sin(age*.12),blue,185)
    else:
        rise = unit((age-40)/67)
        for side in (-1,1):
            for idx in range(22):
                path = [(960+side*(530+idx*23+69*sin(step*.22+idx+age*.047)),1100-step*(9+idx%9)) for step in range(58)]
                cel.line(path,5+idx%6,blue if idx%3 else red,taper=(.9,.01),alpha=.47)
                cel.fill(ellipse(path[-1],5,7),white,.74)
            arc(cel,frame,(960,714+200*sin(age*.049+side)),side*.44,blue if side>0 else red,85)
        reach = (.65,.35,-.64+.88*rise)
        actor(cel,'skadi2',frame,(960+70*sin(age*.042),753-439*rise),126+43*rise,yaw=.35*cos(age*.038),wind=.27*sin(age*.084),blink=unit((age-83)/22),held=False,pose=dict(hR=reach,hL=reach))
        for idx in range(5):
            path = [(col,1160+idx*21-18*max(0,age-109)+69*sin(col*.005-age*.073)) for col in range(-10,1950,12)]
            cel.line(path,4,gold)
            cel.fill(ellipse(path[21+idx*27],18,12),gold)


def render(frame):
    cel = stage(frame)
    if frame<1460:
        alley(cel,frame)
        return finish(cel,frame)
    abyss(cel,frame)
    return beams(finish(cel,frame,'abyss',None),frame,(246,163,57))
