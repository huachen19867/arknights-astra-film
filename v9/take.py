"""Short, timed playblast with the corresponding sample interval of the master."""
from .sun import Sun
from .stage import FF,D,sp
def take(scene,begin,end,label):
    name=D/'review'/(label+'.mp4')
    player=scene(1920,1080)
    with sp.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-framerate','60','-i','-','-i','v4/master/Mandarin.wav','-vf','format=nv12','-c:v','h264_qsv','-b:v','16M','-af',f'atrim=start_sample={begin*800}:end_sample={end*800},asetpts=PTS-STARTPTS,afade=in:ss=0:ns=2400,afade=out:ss={(end-begin)*800-4800}:ns=4800','-c:a','aac','-b:a','256k','-movflags','faststart',name],stdin=sp.PIPE) as enc:
        with enc.stdin:
            for j in range(begin,end):enc.stdin.write(player.frame(j))
        assert enc.wait()==0
if __name__=='__main__':take(Sun,1940,2330,'rain_dialogue')

