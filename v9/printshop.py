"""Procedural texture for a fictional Kazimierz broadsheet, UV mapped to moving paper."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from functools import lru_cache
@lru_cache(None)
def font(face,size):
 return ImageFont.truetype('C:/Windows/Fonts/'+face+'.ttf',size)
def news():
 rng=np.random.default_rng(44)
 a=Image.new('RGB',(2048,1440),(191,187,175));d=ImageDraw.Draw(a)
 ink=(45,40,39)
 for j in [0,1]:
  x=1024*j+45
  for y in [36,42,171,205,1358,1366]:
   d.line((x,y,x+933,y),ink,3)
  d.text((x+13,38),'KAWALERIA' if not j else 'THE GRAND',fill=ink,font=font('timesbd',126))
  d.text((x+3,174),'KAZIMIERZ       /       NEWS OF THE MAJOR       /       SPORTS       /       MARKETS       /       VOL.  LXIII',fill=ink,font=font('times',20))
  d.text((x,219),['AN UNLIT CITY','SUNSET IN THE ARENA'][j],fill=ink,font=font('timesbd',103-22*j))
  story="""All along the avenue the lamps went out together. A sound like rain swept from the stands, gathering in strength until even the shutters shook. Then the eastern windows caught a glint of gold. The first witness was a conductor on the last tram into the Grand Knight Territory. He told our correspondent that he saw a second dawn reflected in the wet tracks. At the hour when the last of the shops close, those who work the night shift had stopped to look up. For just a moment the signs that usually cover the sky fell dark. At the gates of the arena the long line of spectators stood silent. The only sound was the flutter of a loose sheet of newsprint. By the time it came to rest the clouds were open to the east. Nobody could remember who had begun to cheer."""
  words=story.split();k=j*42;body=font('times',15)
  for c in range(5):
   X=x+188*c
   for y in range(340,1340,16):
    if (c<4 and not j or j and c>=1) and y<800:continue
    line=''
    while True:
     word=words[k%len(words)]
     if body.getlength(line+word)>176:break
     line+=word+' ';k+=1
    d.text((X,y),line.strip(),font=body,fill=ink)
  from pathlib import Path
  shot=Path('v3/assets/edition.png')
  if not j:
   # Line engraving in the back page sports section.
   wood=(54,47,42)
   d.rectangle((x,343,x+740,754),wood)
   for k in range(72):
    a0=np.pi*k/36
    d.line((x+370,552,x+370+int(191*np.cos(a0)),552+int(191*np.sin(a0))),(123,103,82),2)
   for k in [123,131,149,157,186]:
    d.ellipse((x+370-k,552-k,x+370+k,552+k),outline=(210,194,171),width=3 if k==157 else 1)
   for u in [-1,1]:
    for k in range(10):
     off=166+k*14
     y=458+k*11
     d.polygon([(x+370+u*off,y),(x+370+u*355,y-57+k*8),(x+370+u*off,y+9)],(190,171,141))
   d.polygon([(x+370,439),(x+467,490),(x+448,591),(x+370,663),(x+292,591),(x+273,490)],(205,184,152))
   d.text((x+370,541),'K',fill=wood,font=font('timesbd',143),anchor='mm')
  elif shot.exists():
   img=Image.open(shot).convert('L').resize((740,411),Image.Resampling.LANCZOS)
   if j:img=img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
   gray=np.asarray(img,dtype=float)
   Y,X=np.mgrid[0:411,0:740]
   screen=np.sin(X*2.31+Y*.52)*np.cos(Y*2.31-X*.52)
   img=Image.fromarray(np.clip(37+gray*.56+screen*29,33,193).astype('uint8'))
   a.paste(img,(x+188*j,343))
  d.text((x+188*j,758),('Championship bulletin    /    The official crest of the evening league' if not j else 'The Grand Knight Territory    /    View from the eastern avenue'),fill=ink,font=font('timesi',21))
 grain=rng.normal(0,4,(1440,2048,1)).astype('f')
 fold=np.exp(-abs(np.arange(1440)[:,None,None]-722)/5)*-14
 return np.ascontiguousarray(np.clip(np.asarray(a)+grain+fold,0,255).astype('uint8'))

