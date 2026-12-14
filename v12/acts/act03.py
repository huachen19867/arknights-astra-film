from stage import *
import mlynar


class Knight(OperatorHead):
    def __init__(self):
        super().__init__('mlynar')

    def draw(self,cel,frame,open=0,gaze=0,blink=0,fire=0,wind=0):
        mouth = speech_envelope()[global_frame] if 850<=global_frame<=892 else 0
        super().draw(cel,frame,mouth,gaze,blink,wind)


old.MlynarHead = mlynar.MlynarHead = Knight


class TimedKnight(mlynar.MlynarFig):
    def __init__(self,frame):
        super().__init__(384+(global_frame-964)*42/96 if 964<=global_frame<1060 else frame)


old.MlynarFig = TimedKnight
old.speech = lambda: np.zeros(460)
old.subtitle = lambda: np.zeros((96,480),np.uint8)


def render(frame):
    global global_frame
    global_frame = frame
    if frame<1060:
        local = np.interp(frame,[640,730,790,850,880,936,960,964,1060],[0,90,144,210,260,352,380,384,426])
        image = old.render(int(local))
        if 960<=frame<964:
            return image
        if abs(frame-700)<7:
            cv2.line(image,(590,315),(1380,259),(140,227,255),7-abs(frame-700))
        if frame>=964:
            particles(image,frame,'embers',140)
            image = cv2.warpAffine(image,cv2.getRotationMatrix2D((960,540),2*sin(frame*.13),1.04),(1920,1080))
        elif 730<=frame<936:
            image = cv2.warpAffine(image,cv2.getRotationMatrix2D((960,540),.7*sin(frame*.072),1.03+.012*sin(frame*.08)),(1920,1080))
        return grade_and_finish(image,'gold' if frame>=936 else 'rain',grain_seed=frame)
    cel = stage(frame,'city')
    phase = unit((frame-1060)/40)
    dawn = unit((frame-1160)/60)*(1-unit((frame-1240)/40))
    old.rays(cel,frame,V([960,240]),gold,80)
    for side in (-1,1):
        for idx in range(23):
            pos = (960+side*(phase*530+idx*39),80+100*sin(idx+frame*.06))
            cel.fill(sumi.blob(*pos,225,np.random.default_rng(idx),.24,1.8),'#252439',.77)
    for idx in range(12):
        span = phase*(60+idx*28)
        cel.fill([(960-span,0),(960+span,0),(960+span*2,1080),(960-span*2,1080)],gold,.09)
    if frame>=1100:
        drop = unit((frame-1100)/60)
        age = frame-1160
        if age>=0:
            fx_act.ground_crack(cel,fx_act.ground_proj(cy=914),3,unit(age/15),lip=gold)
            for idx in range(3):
                fx_break.shockwave(cel,960,910,unit((age-idx*8)/75),r1=2100,col=white,shade=gold)
            fx_break.debris(cel,age,(960,906),n=42,step=1)
        pose = fig_pose.seq(frame,[(1100,'float','io'),(1154,'hammer_up','snap'),(1160,'land','io'),(1279,'stand','lin')])
        size = 65+108*sin(drop*pi)**2+58*max(0,1-abs(age-20)/30)
        actor(cel,'nearl2',frame,(960+130*sin(frame*.064),235-520*(1-drop)**5+60*sin(frame*.095)),size,pose=pose,yaw=.36*cos(frame*.064),wind=-.45,blade=-1.32+2.85*unit((age+8)/8))
        if age in (0,1):
            old.rays(cel,frame,V([960,900]),white,350)
            arc(cel,frame,(960,550),1.56,gold,280)
    return finish(cel,frame,'gold' if frame<1260 else 'rain','rain' if frame>=1240 else 'embers',.68 if frame in (1160,1161) else dawn*.29)
