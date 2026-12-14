from render_acts import BASE, FF, ROOT, ACTS
import cv2
import numpy as np
import subprocess, wave

preview = BASE/'render/Acts1_4_Preview_1080p.mp4'
keys = [61,158,224,294,353,465,551,590,672,855,980,1182,1303,1375,1485,1589]
impact = [462,463,960,961,962,963,1160,1161]
tiles = {}
for number,(start,end) in enumerate([*ACTS[:4],(0,1600)],1):
    path = preview if number==5 else BASE/f'render/act{number:02}.mp4'
    video = cv2.VideoCapture(str(path))
    assert [video.get(key) for key in (3,4,5)]==[1920,1080,24]
    count = 0
    previous = None
    minimum = 255
    while True:
        ok,image = video.read()
        if not ok:
            break
        stamp = video.get(cv2.CAP_PROP_POS_MSEC)
        assert abs(stamp-count*1000/24)<.05,(path,count,stamp)
        if number==5:
            small = cv2.resize(image,(160,90),interpolation=cv2.INTER_AREA)
            assert np.ptp(small)>10,count
            if previous is not None:
                diff = cv2.absdiff(small,previous).mean()
                minimum = min(diff,minimum)
                assert diff>0,count
            previous = small
            if count in keys+impact:
                tile = cv2.resize(image,(480,270),interpolation=cv2.INTER_AREA)
                cv2.rectangle(tile,(0,0),(65,24),(10,10,18),-1)
                cv2.putText(tile,str(count),(6,18),0,.55,(255,244,202),1,cv2.LINE_AA)
                tiles[count] = tile
        count += 1
    video.release()
    print(path.name,count,flush=True)
    assert count==end-start
for name,frames in [('overview',keys),('impact',impact)]:
    sheet = np.vstack([np.hstack([tiles[key] for key in frames[pos:pos+4]]) for pos in range(0,len(frames),4)])
    assert cv2.imwrite(str(BASE/f'review/v12_acts1_4_{name}.jpg'),sheet,[1,96])
result = subprocess.run([FF,'-hide_banner','-i',str(preview),'-map','0:a','-af','ashowinfo','-f','s24le','-'],capture_output=True,check=True)
first = next(line for line in result.stderr.splitlines() if b'ashowinfo' in line and b'pts:' in line)
assert b'pts:0' in first.split(),first
with wave.open(str(ROOT/'v4/master/Mandarin.wav')) as audio:
    assert audio.getparams()[:3]==(2,3,48000)
    assert result.stdout==audio.readframes(3200000)
print('PCM24 equal, zero PTS; minimum adjacent MAD',minimum)
