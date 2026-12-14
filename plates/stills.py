from .orbit import OUT,cv,np,render
from .locations import street,abyss
from .spillway import render as spillway

def autumn():
    return spillway(126)

if __name__=='__main__':
    tiles=[]
    for k,fn in [(3,street),(7,street),(12,street),(17,abyss),(19,autumn),(22,render)]:
        im=fn(k) if fn==street else fn(268) if k==22 else fn()
        cv.imwrite(str(OUT/f'S{k:02d}.png'),im)
        tile=cv.copyMakeBorder(cv.resize(im,(512,288),interpolation=cv.INTER_AREA),0,34,0,0,cv.BORDER_CONSTANT,value=(23,19,14))
        cv.putText(tile,f'S{k:02d}   /   ENVIRONMENT', (16,310),cv.FONT_HERSHEY_SIMPLEX,.47,(214,211,203),1,cv.LINE_AA)
        tiles.append(tile)
    cv.imwrite(str(OUT/'sheet.jpg'),np.vstack([np.hstack(tiles[:3]),np.hstack(tiles[3:])]))


