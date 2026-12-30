"""Checks a finished clip of intro.py against its script and the small stills (intro.py draw STILLS 540 12 --stills).

    python3 check_intro.py CLIP.mp4 STILLS SHEET.jpg

Prints the number of frames, the largest change where the picture should stand still, the largest step anywhere (a jump), and how
far the stills are from the video at their places (mean, of 255). SHEET.jpg: 20 frames over the whole clip, to look at.
"""
import subprocess
import sys

import numpy as np

import intro as I  # noqa: E402
from PIL import Image
W,H=480,270
f=sys.argv[1]
raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(np.int16)
line=I.story()[1]; print(len(v),len(line))
d=np.abs(np.diff(v,axis=0)).mean((1,2,3))
still=[i for i in range(1,len(line)) if line[i]==line[i-1]]
print('largest change where it stands still',d[[i-1 for i in still]].max().round(2),'largest step anywhere',d.max().round(2),'at',round(d.argmax()/30,1),'s')
b=v[:, [0,1,H-2,H-1]].astype(int); print('border rows vs background, max mean',np.abs(b-np.array(I.BACK)).max(-1).mean((1,2)).max().round(2))
j=I.Joiner(sys.argv[2],540)
w=[]
for i in I.still_frames(line):
    s=np.asarray(j.frame(line[i]).resize((W,H),Image.BOX),int); w.append((round(float(np.abs(s-v[i]).mean()),2),i))
print('stills against the video, worst',sorted(w)[-4:],len(w))
o=Image.new('RGB',(W*4,H*5))
for k,t in enumerate(np.linspace(0,len(v)-1,20).astype(int)): o.paste(Image.fromarray(v[t].astype('uint8')),(k%4*W,k//4*H))
o.save(sys.argv[3],quality=88)
