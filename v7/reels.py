"""Render each new act separately. The files under master are picture-only for the final conform."""
import sys,subprocess as sp
from .stage import D,FF
from v3.cut import ACT
from v4 import finish
from .observe import inspect
from .trace import Winter
from .storm import Storm
master=D/'master'
master.mkdir(exist_ok=True)
review=D/'review'
def release(i,title,ids):
    first=ACT[i-1]*25
    n=ACT[i]*25-first
    src=master/f'part{i}.mp4'
    dest=D/'render'
    for small in (True,False):
        target=dest/(title+('_1080p.mp4' if small else '_4K.mp4'))
        args=['-vf','scale=1920:1080:flags=lanczos,format=nv12','-c:v','h264_qsv','-preset','slow','-b:v','11M'] if small else ['-c:v','copy','-tag:v','hvc1']
        sp.run([FF,'-v','error','-xerror','-y','-i',src,'-i','v4/master/Mandarin.wav','-map','0:v','-map','1:a','-af',f'atrim=start_sample={first*800}:end_sample={(first+n)*800},asetpts=PTS-STARTPTS,afade=t=in:ss=0:ns=1440,afade=t=out:ss={n*800-7200}:ns=7200',*args,'-c:a','aac','-b:a','288k','-video_track_timescale','60000','-movie_timescale','60000','-movflags','+faststart',target],check=True)
        print(target,target.stat().st_size,flush=True)
        inspect(target,n,ids if small else ids[len(ids)//2:len(ids)//2+1])
        if small:
            expr='+'.join(f'eq(n,{j})' for j in ids)
            sp.run([FF,'-v','error','-y','-i',target,'-vf',f"select='{expr}',scale=432:243:flags=lanczos,tile=4x{len(ids)//4}",'-frames:v','1','-q:v','2',review/(title+'.jpg')],check=True)

def run(i,scene,title,ids):
    if 'mux' not in sys.argv:
        finish.D=master
        stage=scene(3840,2160)
        finish.encode(i,stage.frame)
    release(i,title,ids)

if __name__=='__main__':
    if '4' in sys.argv:
        from .sea import Deep
        run(4,Deep,'Act04_Sea',[23,78,126,150,194,221,249,299,348,391,423,476,535,568,599,652,681,721,753,789])
    if '5' in sys.argv:
        from .music import Duet
        run(5,Duet,'Act05_Duet',[24,65,97,151,190,209,255,281,334,366,433,494,530,583,620,653,688,730,764,795])
    if '6' in sys.argv:
        from .orbit import Sky
        run(6,Sky,'Act06_Orbit',[22,87,153,225,278,316,351,391,412,521,607,672,695,709,723,749,785,824,878,965])
    if '7' in sys.argv:
        from .signal import Chorus
        run(7,Chorus,'Act07_Beacon',[48,117,161,222,264,326,397,449,504,566,613,639,663,691,709,740,762,788,819,833,858,888,919,956])
    if '8' in sys.argv:
        from .dawn import Morning
        run(8,Morning,'Act08_Dawn',[12,32,49,64,89,108,128,155,171,192,216,249,277,308,346,386])
    if '3' in sys.argv:
        from .sun import Sun
        run(3,Sun,'Act03_Sun',[28,139,198,276,333,418,482,551,626,671,718,774,822,905,941,974,1011,1097,1168,1221,1316,1386,1421,1548])
    if '2' in sys.argv:
        run(2,Storm,'Act02_Rain',[17,39,88,139,186,232,275,306,355,389,417,456,502,558,624,654,670,701,734,776])
    if '1' in sys.argv:
        run(1,Winter,'Act01_Snow',[66,132,196,268,317,352,398,448,488,534,582,628,669,710,724,760])
