"""Conform all eight v9 reels. Preserve the Mandarin dub, original score, soft captions and chapters."""
from pathlib import Path
import sys,shutil
from v4 import deliver as film
root=Path('v9')
film.D=root/'master'
film.OUT=root/'The_Long_Night_4K.mp4'
film.SMALL=root/'The_Long_Night_1080p.mp4'
film.check=root/'review'
def main():
    actions=sys.argv[1:] or ['mux','preview','check','small']
    if 'mux' in actions:
        for fname in ('Mandarin.wav','Mandarin.srt'):
            shutil.copyfile(Path('v4/master')/fname,film.D/fname)
        film.mux()
    if 'preview' in actions:film.preview()
    if 'check' in actions:film.verify(film.OUT)
    if 'small' in actions:film.verify(film.SMALL)
if __name__=='__main__':main()

