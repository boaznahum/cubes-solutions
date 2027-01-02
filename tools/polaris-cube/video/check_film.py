"""A finished film (film.py, with its English voice) against its script.

    python3 check_film.py PART FILM.mp4 OUT      # PART: 1 to 4. A small film (540 high) is enough

Says: does every sentence start and end when it should; does the picture rest when the script rests, and move when it moves.
Makes in OUT: PART-sheet-*.jpg, a still of every scene with its second and the last sentence; PART-times.txt, every sentence
beside every outline, goal and letter (is the piece outlined WHILE it is named?); PART.srt, for listen.py (film beside it, same name).
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

import film as F

n, mp4, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
p = ["part1-story", "part2-step1", "part3-step2", "part4-step3"][n - 1]
f = F.Film(p)
line = f.line
# sound: first loud moment near each planned start
pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mp4,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(float)
r=np.sqrt(np.convolve(pcm**2,np.ones(160)/160,'same'))[::160]; loud=r>150
offs=[];ends=[]
K=F.KNOWN
said=[(w,a/30) for w,a in f.said]
for i,(w,t) in enumerate(said):
    a=int((t-.3)*100); k=next((j for j in range(max(a,0),len(loud)) if loud[j]),None); offs.append(k/100-t)
    nxt=said[i+1][1] if i+1<len(said) else len(line)/30
    seg=np.nonzero(loud[int(t*100):int(nxt*100)])[0]; ends.append((seg[-1]/100-K[F.voices(w)[0]], nxt-t-seg[-1]/100))
print(n,'start offset min/max %.2f %.2f'%(min(offs),max(offs)),'| end minus known length min/max %.2f %.2f'%(min(e[0] for e in ends),max(e[0] for e in ends)),'| quiet before next, min %.2f'%min(e[1] for e in ends))
# picture
W,H=320,180
pr=subprocess.Popen(['ffmpeg','-v','error','-i',mp4,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
prev=None;d=[]
while True:
    b=pr.stdout.read(W*H)
    if len(b)<W*H:break
    c=np.frombuffer(b,np.uint8).astype(int)
    if prev is not None:d.append((np.abs(c-prev)>12).sum())
    prev=c
d=np.array(d); exp=np.array([line[i]!=line[i-1] for i in range(1,len(line))])
print(n,'frames',len(d)+1,'of',len(line),'| still in script but picture changes:',[(i+1,int(d[i])) for i in np.nonzero(~exp&(d>40))[0]][:15],'count',int((~exp&(d>40)).sum()),'| changes in script',int(exp.sum()),'of them seen',int((exp&(d>0)).sum()))
# longest run of scripted change without seen change
run=best=0;at=0
for i in range(len(d)):
    run=run+1 if exp[i] and d[i]==0 else 0
    if run>best:best,at=run,i+1
print(n,'longest scripted change not seen:',best,'frames, at',at)
# stills
st=F.still_frames(line); tmp=f'{out}/{n}-stills'; os.makedirs(tmp,exist_ok=True)
read=subprocess.Popen(['ffmpeg','-v','error','-i',mp4,'-vf','scale=480:270','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
for k in range(max(st)+1):                                # one by one: a list of all stills is too long for a newer ffmpeg
    raw=read.read(480*270*3)
    if k in st: Image.frombytes('RGB',(480,270),raw).save(f'{tmp}/{st.index(k)+1:03d}.png')
read.close()
cols,per=4,20; w,h=480,312
for s in range(0,len(st),per):
    big=Image.new('RGB',(cols*w,-(-len(st[s:s+per])//cols)*h),'white')
    for i,k in enumerate(st[s:s+per]):
        im=Image.open(f'{tmp}/{s+i+1:03d}.png'); cur=[a for a,t in said if t<=k/30]
        d2=ImageDraw.Draw(im.copy()); cell=Image.new('RGB',(w,h),'white'); cell.paste(im,(0,0)); d2=ImageDraw.Draw(cell)
        txt=F.voices(cur[-1])[0] if cur else '-'
        d2.text((4,272),f'{k/30:.1f}s '+txt[:72],fill='black',font_size=12); d2.text((4,288),txt[72:150],fill='black',font_size=12); d2.rectangle((0,0,w-1,h-1),outline='#999')
        big.paste(cell,(i%cols*w,i//cols*h))
    big.save(f'{out}/{n}-sheet-{s//per}.jpg',quality=85)
print(n,len(st),'stills')

# every sentence beside what is outlined, for the eye
ev, old = [(t, "SAY (%.1f s) " % K[F.voices(w)[0]] + F.voices(w)[0]) for w, t in said], None
for i, (a, b, share, _) in enumerate(line):
    marks = "%d pieces" % len(a[4]) if len(a[4]) > 2 else " ".join(x[0] + ":" + x[1][0] + "".join(map(str, x[1][1:])) for x in a[4])
    now = (marks, " ".join(e[0] for e in a[6]), a[1])
    if now != old:
        ev.append((i / 30, "      outline[%s] beside[%s] letter[%s]" % now))
        old = now
with open(f"{out}/{n}-times.txt", "w", encoding="utf-8") as t:
    t.writelines("%.1f %s\n" % e for e in sorted(ev, key=lambda e: e[0]))
stamp = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t // 60 % 60, t % 60, round(t * 1000) % 1000)  # noqa: E731
with open(f"{out}/{n}.srt", "w", encoding="utf-8") as t:
    for i, (w, at) in enumerate(said):
        t.write(f"{i + 1}\n{stamp(at)} --> {stamp(at + K[F.voices(w)[0]] + 0.15)}\n{F.voices(w)[0]}\n\n")
