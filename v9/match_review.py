"""Contact prints with the source on the left and decoded footage on the right.
Only crop and uniformly scale the two panes. No retouch or re-registration of the face.
"""
from .stage import D,cv,np
from .company import planes,measure,beat
from .signal import lineup,portrait

def shot(file,j):
    cap=cv.VideoCapture(str(D/'render'/file))
    cap.set(cv.CAP_PROP_POS_FRAMES,j)
    ok,im=cap.read()
    assert ok and abs(cap.get(cv.CAP_PROP_POS_FRAMES)-j-1)<.1
    cap.release()
    return im
def ref(i):
    src,a=planes(i)
    alpha=cv.resize(a,src.shape[:2])[:,:,None]/255.
    return (src*alpha+(1.-alpha)*np.array([59,46,39])).astype('uint8')
def crop(p,x,y,r,n):
    x,y,r=round(x),round(y),round(r)
    area=cv.copyMakeBorder(p,256,256,256,256,cv.BORDER_CONSTANT,value=[59,46,39])
    part=area[y+256-r:y+256+r,x+256-r:x+256+r]
    assert part.shape[:2]==(2*r,2*r)
    return cv.resize(part,(n,n),interpolation=cv.INTER_AREA if n<=2*r else cv.INTER_CUBIC)
def pair(i,frame,n=306):
    j=12
    im=shot('Ensemble_1080p.mp4',frame)
    st=portrait(i,j)
    if i==4:
        cx,cy,s=1053,179,1.52
        pivot=np.array([18.,154.,54.])
        vec=np.array([45.*s,9.*s,170.])
        hinge=np.array([0.,702.,0.])
    else:
        st=beat(st,i,j)
        cx,cy,s,*_=measure[i]
        pivot=np.array(st['artNeck'])
        vec=np.array([0.,0.,165.])
        hinge=np.array([0.,690.,0.])
    mx,my,z=st['camera']
    pos=st['artSkull']@(vec-pivot)+st['artChest']@(pivot-hinge)+hinge+st['artRoot']
    scale=z*1920/1672
    x,y=(pos[:2]-[mx,my])*scale+[960,540]
    a=crop(ref(i),cx,cy,332/s,n)
    b=crop(im,x,y,332*scale,n)
    return np.hstack([a,b])
def print_all():
    views=[pair(i,25*k+12) for k,i in enumerate(lineup)]
    pad=np.zeros((306,14,3),np.uint8)+21
    rows=[np.hstack([views[j],pad,views[j+1],pad,views[j+2]]) for j in range(0,12,3)]
    cv.imwrite(str(D/'review/source_vs_film.jpg'),np.vstack(rows),[1,97])
def rain():
    im=shot('Act03_Sun_4K.mp4',536)
    a=crop(ref(4),1053,190,190,688)
    b=crop(im,1600,904,739,688)
    cv.imwrite(str(D/'review/mlynar_vs_film.png'),np.hstack([a,b]))
if __name__=='__main__':
    print_all()
    if (D/'render/Act03_Sun_4K.mp4').exists():rain()
