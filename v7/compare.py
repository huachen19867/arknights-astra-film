"""Synchronous split screen from the actual remuxed previews, original on left."""
from .stage import D,FF,sp
def compare():
    # 33.00 through the fold, bow change, droplets and calligraphy. 20 seconds.
    cuts=[(1980,390),(4020,210),(4932,300),(6050,300)]
    graph=[]
    for k in [0,1]:
        graph.append(f'[{k}:v]split={len(cuts)}'+''.join(f'[c{k}{j}]' for j in range(len(cuts))))
    graph.append('[1:a]asplit=4[a0][a1][a2][a3]')
    for j,(start,count) in enumerate(cuts):
        for k in [0,1]:
            graph.append(f'[c{k}{j}]trim=start_frame={start}:end_frame={start+count},setpts=PTS-STARTPTS,scale=960:540:flags=lanczos[v{k}{j}]')
        graph.append(f'[v0{j}][v1{j}]hstack=inputs=2[shot{j}]')
        graph.append(f'[a{j}]atrim=start_sample={start*800}:end_sample={(start+count)*800},asetpts=PTS-STARTPTS,afade=t=in:ss=0:ns=2400,afade=t=out:ss={count*800-4800}:ns=4800[line{j}]')
    graph.append(''.join(f'[shot{j}][line{j}]' for j in range(len(cuts)))+f'concat=n={len(cuts)}:v=1:a=1[v][a]')
    target=D/'review'/'v6-left_v7-right.mp4'
    sp.run([FF,'-v','error','-xerror','-y','-i','v6/The_Long_Night_1080p.mp4','-i',D/'The_Long_Night_1080p.mp4',
             '-filter_complex',';'.join(graph),'-map','[v]','-map','[a]','-map_chapters','-1','-c:v','h264_qsv','-b:v','8200k','-c:a','aac','-b:a','224k','-movflags','+faststart',target],check=True)
    print(target,target.stat().st_size)
if __name__=='__main__':compare()
