from .stage import *
from . import chen
from .kinetic import *
if __name__=='__main__':
    app=Stage(1280,720,chen)
    for arg in sys.argv[1:]:
        j=abs(int(arg))
        actor=jog(j)
        state=actor.finish()
        if int(arg)<0:
            state.update(camera=(*actor.center[:2],1.04))
        a=np.frombuffer(app.render(j/60,state=state),np.uint8).reshape(720,1280,3)
        cv.imwrite(str(D/'review'/'drafts'/f'run{arg}.jpg'),a[:,:,::-1],[1,96])

