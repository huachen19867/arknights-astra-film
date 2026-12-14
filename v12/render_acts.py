import argparse, multiprocessing, os, subprocess, time, importlib
from pathlib import Path
import imageio_ffmpeg
from timeline import ACTS, ROOT, SAMPLES_PER_FRAME

BASE = ROOT/'v12'
FF = imageio_ffmpeg.get_ffmpeg_exe()
opts = [FF,'-v','error','-y']


def chunk(bounds):
    act, start, end = bounds
    render = importlib.import_module(f'acts.act{act:02}').render
    target = BASE/f'cache/s2_{start:04}.ts'
    with subprocess.Popen(opts+['-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-',
            '-c:v','libx264','-threads','2','-preset','veryfast','-crf','13','-bf','0','-pix_fmt','yuv420p','-f','mpegts',str(target)],stdin=subprocess.PIPE) as encoder:
        for frame in range(start,end):
            encoder.stdin.write(render(frame).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError(target)
    return target.name


def join(parts,target,audio=False):
    args = opts+['-i','concat:'+'|'.join(parts)]
    if audio:
        args += ['-i',str(ROOT/'v4/master/Mandarin.wav'),'-map','0:v','-map','1:a','-af',
                 f'atrim=end_sample={ACTS[3][1]*SAMPLES_PER_FRAME},asetpts=PTS-STARTPTS','-c:a','alac']
    subprocess.run(args+['-c:v','copy','-bsf:v','setts=pts=N*3750:dts=N*3750:duration=3750','-video_track_timescale','24000','-movflags','+faststart',str(BASE/'render'/target)],cwd=BASE/'cache',check=True)


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--acts',type=int,nargs='+',choices=range(1,5),default=[1,2,3,4])
    parser.add_argument('--workers',type=int,default=min(6,os.cpu_count() or 1))
    args = parser.parse_args()
    from stage import shots, plate, avenue
    avenue()
    with multiprocessing.Pool(args.workers) as pool:
        for act in args.acts:
            start,end = ACTS[act-1]
            clock = time.perf_counter()
            for shot in shots:
                if start<=shot<end:
                    plate(shot)
            parts = pool.map(chunk,[(act,pos,min(pos+32,end)) for pos in range(start,end,32)],chunksize=1)
            join(parts,f'act{act:02}.mp4')
            print(act,round(time.perf_counter()-clock,2),flush=True)
    if set(args.acts)=={1,2,3,4}:
        join([f's2_{pos:04}.ts' for pos in range(0,1600,32)],'Acts1_4_Preview_1080p.mp4',True)
