"""Assemble contact sheets from decoded preview frames at textual and animation cues."""
import cv2 as cv
import numpy as np
from .stage import D
from .observe import inspect

def frames(file, ids, cols, width, name, crop=None):
    cap=cv.VideoCapture(str(file))
    shots=[]
    for frame in ids:
        cap.set(cv.CAP_PROP_POS_FRAMES,frame)
        ok,im=cap.read()
        assert ok and abs(cap.get(cv.CAP_PROP_POS_FRAMES)-frame-1)<.1
        if crop:im=im[crop[0]:crop[1]]
        h,w=im.shape[:2]
        shots.append(cv.resize(im,(width,round(h*width/w)),interpolation=cv.INTER_AREA))
    cap.release()
    grid=np.vstack([np.hstack(shots[j:j+cols]) for j in range(0,len(shots),cols)])
    cv.imwrite(str(D/'review'/name),grid,[1,96])

if __name__=='__main__':
    preview=D/'The_Long_Night_1080p.mp4'
    frames(preview,[1181,2161,2861,5950,6110,6287],2,826,'subtitles.jpg',(293,1080))
    frames(preview,[1911,1912,1938,1951,1998,1999,2022,2052,2087,2125,2145,2176,
        2276,2294,2306,2326,2340,2341,2483,2484,2519,2549,2550,2567],4,386,'sun_turn.jpg')
    frames(preview,[3481,3496,3561,3575,3589,3599,3600,3615,4008,4095,4096,4139,4487,4540,4638,4670],4,386,'water_strings.jpg')
    frames(preview,[6400+25*i+12 for i in range(12)],3,518,'twelve.jpg')
    both=D/'review'/'v8-left_v9-right.mp4'
    frames(both,[51,421,717,825,979,1151,1317,1405],2,815,'compare.jpg')
    inspect(both,1440,[])


