import sys,os
sys.path.insert(0,'guides/bandaged-5x5'); sys.path.insert(0,'../align')
cwd=os.getcwd(); os.chdir('../align'); from full import STATE; os.chdir(cwd)
import figures as F, model as M
F.OUT=cwd
show=F.shower("1")
W,H=760,400
f=F.Fig(W,H,"step 1 explained")
# panel 1: one face as a 3x3
f.text(130,24,"One face, seen as a 3x3",16,True)
x0,y0,c=40,50,36
sizes=[2,1,2]
for r in range(5):
    for k in range(5):
        col=F.HEX["F"] if (r in (0,2,4) and k in (0,2,4)) else F.HEX["grey"]
        f.p.append(f'<rect x="{x0+k*c+2}" y="{y0+r*c+2}" width="{c-4}" height="{c-4}" rx="4" fill="{col}" class="ln" stroke-width="1"/>')
# thick block lines 2-1-2
for b in (0,2,3,5):
    f.p.append(f'<line x1="{x0+b*c}" y1="{y0}" x2="{x0+b*c}" y2="{y0+5*c}" class="ln" stroke-width="4"/>')
    f.p.append(f'<line x1="{x0}" y1="{y0+b*c}" x2="{x0+5*c}" y2="{y0+b*c}" class="ln" stroke-width="4"/>')
for i,s in enumerate(["Thick lines: the 3x3.","Turn a face + the layer","next to it = one 3x3 turn.","Watch only the 9 coloured","tiles: corner, edge middle,","centre."]):
    f.text(130,y0+5*c+28+20*i,s,14)
# panel 2: his cube now, frame only
f.text(400,24,"Your cube now",16,True)
F.unit(f,STATE,400,40,show=show,s=16,c=18)
f.arrow(490,140,560)
f.text(640,24,"Goal of step 1",16,True)
F.unit(f,M.SOLVED,640,40,show=show,s=16,c=18)
f.save("step1_explained.svg")
