import argparse
import sys
from pathlib import Path
from time import perf_counter

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from film import SHOTS, loader

LOOKS = {'S03': (.58,'AMIYA'), 'S07': (.54,"CH'EN"), 'S12': (.54,'MLYNAR'),
         'S17': (.47,'SKADI'), 'S19': (.74,'SHU'), 'S22': (.69,'LONE TRAIL')}


def save(path, image):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(cv2.imencode(path.suffix,image)[1].tobytes())


def capture(key, time):
    shot = SHOTS[key]
    frame = round(time*(shot.frames-1))
    render = loader(key)
    start = perf_counter()
    image = render(frame,shot.frames)
    print(f'{key} f={shot.start+frame} {perf_counter()-start:.3f} s/frame')
    return image


def sheet(path, frames):
    columns = min(len(frames),3)
    result = np.zeros((((len(frames)+columns-1)//columns)*402,columns*640,3),np.uint8)
    for index,(title,image) in enumerate(frames):
        left,top = index%columns*640,index//columns*402
        result[top:top+360,left:left+640] = cv2.resize(image,(640,360),interpolation=cv2.INTER_AREA)
        cv2.putText(result,title,(left+18,top+388),0,.63,(183,215,241),1,cv2.LINE_AA)
    save(path,result)


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--lookdev',action='store_true')
    modes.add_argument('--shot',type=str.upper,choices=SHOTS)
    modes.add_argument('--strip',type=str.upper,choices=SHOTS)
    parser.add_argument('--t',type=float,default=.5)
    parser.add_argument('--n',type=int,default=6)
    parser.add_argument('--out',type=Path)
    args = parser.parse_args()
    if not 0 <= args.t <= 1 or args.n < 1:
        parser.error('Expected 0 <= t <= 1 and n >= 1')
    if args.lookdev:
        folder = args.out or ROOT/'out/lookdev'
        frames = []
        for key,(time,name) in LOOKS.items():
            image = capture(key,time)
            save(folder/(key.lower()+'.png'),image)
            frames.append((key+'   /   '+name,image))
        sheet(folder/'lookdev_6_sheet.jpg',frames)
    elif args.shot:
        save(args.out or ROOT/'out'/f'{args.shot}.png',capture(args.shot,args.t))
    else:
        sheet(args.out or ROOT/'out'/f'{args.strip}.jpg',[
            (f'{args.strip}   /   {time:.3f}',capture(args.strip,time)) for time in np.linspace(0,1,args.n)])


if __name__ == '__main__':
    main()
