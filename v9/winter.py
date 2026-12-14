from .stage import *
from . import amiya
if __name__=='__main__':
    app=Stage(1672,941,amiya)
    for j in sys.argv[1:]:
        a=np.frombuffer(app.render(int(j)/60),np.uint8).reshape(941,1672,3)
        cv.imwrite(str(D/'review'/'drafts'/f'ami{j}.jpg'),a[:,:,::-1],[1,96])

