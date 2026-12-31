"""Checks a finished clip of intro.py, or of clips.py, against its script and the small stills (intro.py draw STILLS 540 12 --stills).

    python3 check_intro.py CLIP.mp4 STILLS SHEET.jpg
    python3 check_intro.py CLIP.mp4 STILLS SHEET.jpg 1314 1990      # and these frames of the video beside their stills: SHEET-beside.jpg
    python3 check_intro.py --clip elevator CLIP.mp4 STILLS SHEET.jpg      # a clip of clips.py
    ... --moves B,F                                       # at the end: only the stills of these moves

Prints the number of frames, the largest change where the picture should stand still, the largest step anywhere (a jump), and how
far the stills are from the video at their places (mean, of 255). SHEET.jpg: 20 frames over the whole clip, to look at.
"""
import subprocess
import sys

import numpy as np

import intro as I  # noqa: E402
from PIL import Image
if sys.argv[1] == "--clip":
    import clips as C
    clip, joiner = sys.argv[2], C.Joiner
    del sys.argv[1:3]
    C.look_from(clip)
    I.story, I.still_frames, I.Joiner = (lambda: C.story(clip)[:2]), C.still_frames, (lambda folder, height: joiner(clip, folder, height))
if "--moves" in sys.argv:                  # only the stills of these moves: intro.still_frames
    at = sys.argv.index("--moves")
    only = sys.argv[at + 1].split(",")
    del sys.argv[at:at + 2]
    every = I.still_frames
    I.still_frames = lambda line: [i for i in every(line) if line[i][0][1] in only]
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
if sys.argv[4:]:
    o = Image.new('RGB', (1920, 540 * len(sys.argv[4:])))
    for k, i in enumerate(map(int, sys.argv[4:])):
        one = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', str(i / 30), '-i', f, '-frames:v', '1', '-vf', 'scale=960:540:flags=area',
                              '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        a, b = Image.frombytes('RGB', (960, 540), one), j.frame(line[i])
        o.paste(a, (0, k * 540))
        o.paste(b, (960, k * 540))
        print(i, 'mean difference of red, green, blue', np.abs(np.asarray(a, int) - np.asarray(b, int)).mean((0, 1)).round(1))
    o.save(sys.argv[3].replace('.jpg', '-beside.jpg'), quality=90)
