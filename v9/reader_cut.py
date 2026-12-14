"""Export the rain passage at production resolution, including dialogue and subtitles."""
from .stage import D, FF, sp, cv, np
from .sun import Sun
from .observe import inspect
from .check_cuts import frames
from v4 import finish
import sys
from pathlib import Path

def cut():
    full='full' in sys.argv
    n=1600 if full else 1150
    directory=D/'render'
    directory.mkdir(exist_ok=True)
    master=D/'master'/('sun' if full else 'reader')
    master.mkdir(exist_ok=True,parents=True)
    if 'mux' not in sys.argv:
        scene=Sun(3840,2160)
        finish.D=master
        finish.ACT=[64,64+n//25]
        finish.encode(1,scene.frame)
    srt=master/'rain.srt'
    srt.write_text('1\n00:00:08,753 --> 00:00:10,483\n……下雨了。\n','utf-8')
    if full:
        with srt.open('a',encoding='utf-8') as f:
            f.write('\n2\n00:00:19,953 --> 00:00:22,863\n太阳啊，请为我颔首吧！\n')
    src=master/'part1.mp4'
    dub='v4/master/Mandarin.wav'
    for small in (True,False):
        dst=directory/(('Act03_Sun_' if full else 'Mlynar_')+('1080p' if small else '4K')+'.mp4')
        vf="scale=1920:1080:flags=lanczos,subtitles="+srt.as_posix()+":force_style='Fontname=Microsoft YaHei,Fontsize=13,Outline=0.68,Shadow=0.16,MarginV=18',format=nv12"
        options=['-vf',vf,'-c:v','h264_qsv','-b:v','12M'] if small else ['-map','2:s:0','-c:v','copy','-tag:v','hvc1','-c:s','mov_text','-disposition:s:0','default']
        sp.run([FF,'-v','error','-xerror','-y','-i',src,'-i',dub,'-i',srt,
            '-map','0:v:0','-map','1:a:0','-af',f'atrim=start_sample={1600*800}:end_sample={(1600+n)*800},asetpts=PTS-STARTPTS,afade=t=in:ss=0:ns=1920,afade=t=out:ss={n*800-10560}:ns=10560',
            *options,'-c:a','aac','-b:a','288k','-video_track_timescale','60000','-movie_timescale','60000','-movflags','+faststart',dst],check=True)
        print(dst,dst.stat().st_size,flush=True)
        inspect(dst,n,[411,471,536,703,721,945] if small else [536])
        if small and full:
            frames(dst,[206,316,417,536,689,721,895,1000,1149,1160,1186,1190,1211,1255,1299,1326,1370,1418,1451,1560],4,528,'sun_pair.jpg')
        elif small:
            frames(dst,[201,321,407,411,417,441,469,507,536,549,574,626,661,689,699,710,721,740,744,823,900,938,1004,1094],4,482,'mlynar_action.jpg')
if __name__=='__main__':cut()
