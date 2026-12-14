"""Export the twelve-shot five-second passage on its original music cue."""
from .signal import Chorus
from .stage import D
from . import reels
from .check_cuts import frames
from v4 import finish
import sys
def export():
    folder=D/'master'/'company'
    folder.mkdir(exist_ok=True,parents=True)
    finish.D=reels.master=folder
    finish.ACT=reels.ACT=[256,268]
    ids=[25*k+12 for k in range(12)]
    reels.run(1,Chorus,'Ensemble',ids)
    frames(D/'render'/'Ensemble_1080p.mp4',ids,3,626,'twelve.jpg')
    frames(D/'render'/'Ensemble_1080p.mp4',[k*25+j for k in range(12) for j in [1,12,23]],6,326,'twelve_motion.jpg')
if __name__=='__main__':export()
