from pathlib import Path
import time
import cv2
import numpy as np
from cast import CAST, OperatorHead, ink
from satsuei import MOODS, grade_and_finish, beams, particles

REVIEW = Path(__file__).parent/'review'


def render(name,frame,yaw,portrait=False,width=960,height=720):
    mood = CAST[name][6]
    cel = ink.Cel(width,height,ss=1)
    size = height*(.234 if portrait else .117 if name in ('mlynar','virtuosa','texas2','kaltsit') else .133)
    center = (width*.5,height*(.655 if portrait else .37 if name=='amiya' else .315))
    if portrait:
        OperatorHead(name).pose(*center,size,yaw).draw(cel,frame)
    else:
        from cast import OperatorFig
        OperatorFig(name).draw(cel,frame,center,size,yaw)
    cel.surf.flush()
    layer = np.frombuffer(cel.surf.get_data(),np.uint8).reshape(height,width,4)
    tint = np.array(MOODS[mood][::-1])
    rows,cols = np.mgrid[:90,:160]
    field = np.exp(-((cols-102)**2/3700+(rows-34)**2/2400))
    bg = cv2.resize((field[:,:,None]*tint*.67+[23,13,12]).astype('uint8'),(width,height))
    if not portrait:
        for offset in range(-2,6):
            start = int(offset*width*.26)
            cv2.line(bg,(start,0),(start-width//3,height),tuple(tint*.17),width//23)
        bg = beams(bg,frame)
        particles(bg,frame,'embers' if mood in ('fire','gold') else 'snow',42)
    foreground = cv2.cvtColor(layer,cv2.COLOR_BGRA2BGR)
    inverse = cv2.bitwise_not(cv2.extractChannel(layer,3))
    img = cv2.add(foreground,cv2.multiply(bg,cv2.cvtColor(inverse,cv2.COLOR_GRAY2BGR),scale=1/255))
    return grade_and_finish(img,mood,grain_seed=frame)


def sheet(portrait=False):
    names = ('amiya','chen','mlynar','kaltsit') if portrait else tuple(CAST)
    tiles = []
    for index in range(12):
        name = names[index%4] if portrait else names[index]
        yaw = (index//4-1)*.45 if portrait else (.32 if index%2 else -.31)
        img = render(name,12 if portrait else index*7,yaw,portrait)
        label = name.upper() + (f'   /   {yaw:+.2f}' if portrait else '')
        cv2.putText(img,label,(26,681),cv2.FONT_HERSHEY_DUPLEX,.77,(234,231,222),1,cv2.LINE_AA)
        tiles.append(cv2.copyMakeBorder(img,3,3,3,3,cv2.BORDER_CONSTANT,value=(14,12,13)))
    output = REVIEW/('v12_head_turns.jpg' if portrait else 'v12_cast_12_sheet.jpg')
    REVIEW.mkdir(exist_ok=True)
    if not cv2.imwrite(str(output),np.vstack([np.hstack(tiles[idx:idx+4]) for idx in (0,4,8)]),[cv2.IMWRITE_JPEG_QUALITY,96]):
        raise IOError(output)


if __name__=='__main__':
    sheet(True)
    sheet()
    start = time.perf_counter()
    for index,name in enumerate(CAST):
        render(name,index,.27,width=1920,height=1080)
    print('1080p mean seconds:',(time.perf_counter()-start)/len(CAST))
