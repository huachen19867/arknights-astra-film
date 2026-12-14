"""Synchronous split screen from the actual remuxed previews, original on left."""
from .stage import D,FF,sp
def compare():
    # Twenty-four seconds with matching frame numbers and sample-accurate sound cuts.
    cuts=[(1900,360),(2440,180),(4000,180),(5240,360),(6460,180),(6960,180)]
    graph=[]
    for k in [0,1]:
        graph.append(f'[{k}:v]split={len(cuts)}'+''.join(f'[c{k}{j}]' for j in range(len(cuts))))
    graph.append(f'[1:a]asplit={len(cuts)}'+''.join(f'[a{j}]' for j in range(len(cuts))))
    for j,(start,count) in enumerate(cuts):
        for k in [0,1]:
            graph.append(f'[c{k}{j}]trim=start_frame={start}:end_frame={start+count},setpts=PTS-STARTPTS,scale=960:540:flags=lanczos[v{k}{j}]')
        graph.append(f'[v0{j}][v1{j}]hstack=inputs=2[shot{j}]')
        graph.append(f'[a{j}]atrim=start_sample={start*800}:end_sample={(start+count)*800},asetpts=PTS-STARTPTS,afade=t=in:ss=0:ns=2400,afade=t=out:ss={count*800-4800}:ns=4800[line{j}]')
    graph.append(''.join(f'[shot{j}][line{j}]' for j in range(len(cuts)))+f'concat=n={len(cuts)}:v=1:a=1[v][a]')
    target=D/'review'/'v8-left_v9-right.mp4'
    sp.run([FF,'-v','error','-xerror','-y','-i','v8/The_Long_Night_1080p.mp4','-i',D/'The_Long_Night_1080p.mp4',
             '-filter_complex',';'.join(graph),'-map','[v]','-map','[a]','-map_chapters','-1','-c:v','h264_qsv','-b:v','8200k','-c:a','aac','-b:a','224k','-movflags','+faststart',target],check=True)
    print(target,target.stat().st_size,flush=True)
if __name__=='__main__':compare()

