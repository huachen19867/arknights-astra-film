"""Local ASF/AMC forward kinematics. Positions are endpoints in CMU units at 120 Hz.
The source is the CMU Graphics Lab Motion Capture Database, https://mocap.cs.cmu.edu/.
"""
from pathlib import Path
from functools import lru_cache
from scipy.spatial.transform import Rotation
from scipy.interpolate import CubicSpline
import numpy as np

library=Path('../.references/cmu-motion/02')
def values(tokens):return np.asarray(tokens,dtype=float)

def skeleton():
    parents={}
    bones={}
    lines=(library/'02.asf').read_text().split(':bonedata')[1]
    boneset,tree=lines.split(':hierarchy')
    for block in boneset.split('begin')[1:]:
        props={}
        for word in block.split('end')[0].splitlines():
            words=word.split()
            if words:props[words[0]]=words[1:]
        name=props['name'][0]
        direction=values(props['direction'])*float(props['length'][0])
        frame=Rotation.from_euler('xyz',values(props['axis'][:3]),degrees=True).as_matrix()
        dof=['xyz'.index(q[-1]) for q in props.get('dof',[])]
        bones[name]=(direction,frame,dof)
    for row in tree.splitlines():
        line=row.split()
        for child in line[1:]:parents[child]=line[0]
    return parents,bones

@lru_cache(5)
def sample(number=3):
    frames=[]
    for line in (library/f'02_{number:02d}.amc').read_text().splitlines():
        tokens=line.split()
        if not tokens or tokens[0][0] in '#:':continue
        if len(tokens)==1:
            assert int(tokens[0])==len(frames)+1
            frames.append({})
        else:frames[-1][tokens[0]]=values(tokens[1:])
    n=len(frames)
    root=np.stack([x['root'] for x in frames])
    pos={'root':root[:,:3]}
    rot={'root':Rotation.from_euler('xyz',root[:,3:],degrees=True).as_matrix()}
    parents,bones=skeleton()
    def walk(name):
        if name in pos:return
        parent=parents[name]
        walk(parent)
        d,m,dof=bones[name]
        angles=np.zeros((n,3))
        if dof:angles[:,dof]=np.stack([k[name] for k in frames])
        local=Rotation.from_euler('xyz',angles,degrees=True).as_matrix()
        rot[name]=rot[parent]@m@local@m.T
        pos[name]=pos[parent]+rot[name]@d
    for name in bones:walk(name)
    return pos,rot

if __name__=='__main__':
    for number in [3,4,6]:
        p,_=sample(number)
        print('take',number,len(p['root']),np.round(p['root'][[0,-1]],2))
        for side in 'lr':
            ankle=p[side+'tibia']
            toe=p[side+'toes']
            sole=np.minimum(ankle[:,1]-.98,toe[:,1])
            print(side,'floor',round(sole.min(),3),'max height',round(sole.max(),3))
            if number==3:
                for k in range(0,len(sole),10):
                    print(k,np.round([sole[k],toe[k,2],ankle[k,2],p['root'][k,2]],2))


