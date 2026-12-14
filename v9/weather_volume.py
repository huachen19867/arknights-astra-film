"""Tileable density and direct sunlight transmission, baked for the cloud traverse."""
from pathlib import Path
import numpy as np
from scipy.ndimage import zoom

def data():
    target=Path('v9/master/cumulus.bin')
    n=128
    if target.exists() and target.stat().st_size==n**3*2:return target.read_bytes()
    rng=np.random.default_rng(1164)
    field=np.zeros((n,n,n),np.float32)
    for j,weight in enumerate([1.,.52,.29,.15,.087,.042]):
        m=4<<j
        a=rng.normal(0,1,(m,m,m)).astype('f')
        field+=weight*zoom(a,n/m,order=3,grid_mode=True,mode='grid-wrap')
    field=(field-field.mean())/field.std()
    density=np.clip(.67*(field+.23),0,1)
    optical=np.zeros_like(field)
    for i in range(1,28):
        optical+=np.roll(density,(-i,round(i*.27),round(i*.61)),axis=(0,1,2))*.128
    packed=np.stack((np.clip(.50+field*.159,0,1),np.exp(-optical)),axis=-1)
    raw=np.rint(packed*255.).astype('u1').tobytes()
    target.write_bytes(raw)
    return raw

if __name__=='__main__': print(len(data()))

