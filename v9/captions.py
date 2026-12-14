"""Local chapter exports share the full-length film's subtitle timing."""
from pathlib import Path
import re
def milliseconds(t):
    h,m,s,f=map(int,re.split(r'[:,]',t))
    return ((h*60+m)*60+s)*1000+f
def clock(n):
    minutes,ms=divmod(n,60000)
    return f'{minutes//60:02d}:{minutes%60:02d}:{ms//1000:02d},{ms%1000:03d}'
def local_track(folder,i,start,n):
    begin=round(start*1000/60)
    end=round((start+n)*1000/60)
    out=[]
    for cue in Path('v4/master/Mandarin.srt').read_text('utf-8-sig').strip().split('\n\n'):
        _,span,line=cue.split('\n',2)
        a,b=map(milliseconds,span.split(' --> '))
        if a<end and b>begin:
            out.append(f'{len(out)+1}\n{clock(max(a-begin,0))} --> {clock(min(b,end)-begin)}\n{line}')
    if not out:return None
    srt=folder/f'part{i}.srt'
    srt.write_text('\n\n'.join(out)+'\n','utf-8')
    return srt
def options(sub,small):
    files=['-i',sub] if sub else []
    if small:
        vf='scale=1920:1080:flags=lanczos'
        if sub:vf+=",subtitles="+sub.as_posix()+":force_style='Fontname=Microsoft YaHei,Fontsize=13,Outline=0.68,Shadow=0.16,MarginV=18'"
        args=['-vf',vf+',format=nv12','-c:v','h264_qsv','-preset','slow','-b:v','12M']
    else:
        args=['-c:v','copy','-tag:v','hvc1']
        if sub:args+=['-map','2:s:0','-c:s','mov_text','-disposition:s:0','default']
    return files,args
