"""Render the new 400-frame scene and extract the matching cue from the production WAV."""
from .stage import *
import time
first=4800
split=125
frames=400
out=D/'render'
review=D/'review'
def movie():
    app=Stage(3840,2160)
    start=time.monotonic()
    dest=out/'S21_4K.mp4'
    temp=out/'S21_4K.render.mp4'
    cmd=[FF,'-hide_banner','-loglevel','error','-xerror','-y','-f','rawvideo','-pix_fmt','rgb24','-s','3840x2160','-framerate','60','-i','-','-vf','scale=out_color_matrix=bt709,format=nv12','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','hevc_qsv','-b:v','42M','-maxrate','62M','-bufsize','90M','-preset','medium','-g','120','-tag:v','hvc1','-video_track_timescale','60000',temp]
    with sp.Popen(cmd,stdin=sp.PIPE) as p:
        with p.stdin:
            for j in range(frames):
                t=j if j<split else j-split
                p.stdin.write(app.render(t/60,j<split))
                if j%80==0: print(j,round(time.monotonic()-start,1),flush=True)
        assert p.wait()==0
    temp.replace(dest)
    for small in (False,True):
        target=out/('Muelsyse_1080p.mp4' if small else 'Muelsyse_4K.mp4')
        args=['-vf','scale=1920:1080:flags=lanczos,format=nv12','-c:v','h264_qsv','-preset','slow','-b:v','11M'] if small else ['-c:v','copy','-tag:v','hvc1']
        sp.run([FF,'-v','error','-xerror','-y','-i',dest,'-i','v4/master/Mandarin.wav','-map','0:v','-map','1:a','-af',f'atrim=start_sample={first*800}:end_sample={(first+frames)*800},asetpts=PTS-STARTPTS,afade=t=in:ss=0:ns=1440,afade=t=out:ss=312800:ns=7200',*args,'-c:a','aac','-b:a','288k','-video_track_timescale','60000','-movie_timescale','60000','-movflags','+faststart',target],check=True)
        print(target,target.stat().st_size,flush=True)
if __name__=='__main__':movie()


