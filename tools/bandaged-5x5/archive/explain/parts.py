import sys,os
sys.path.insert(0,'guides/bandaged-5x5')
import figures as F, model as M
F.OUT=os.getcwd()
W,H=900,420
f=F.Fig(W,H,"3x3 parts")
# flat face
c,gap=44,14
off=[0,c,2*c+gap,3*c+2*gap,4*c+2*gap]
x0,y0=40,70
f.text(x0+(5*c+2*gap)/2,30,"One face",17,True)
size=5*c+2*gap
f.p.append(f'<rect x="{x0-6}" y="{y0-6}" width="{size+12}" height="{size+12}" rx="8" class="body"/>')
COL={'corner':'#f08a24','edge':'#2f7fd0','centre':'#f2d21b'}
def kind(r,k):
    br=0 if r<2 else (1 if r==2 else 2); bk=0 if k<2 else (1 if k==2 else 2)
    if br==1 and bk==1: return 'centre'
    if br==1 or bk==1: return 'edge'
    return 'corner'
for r in range(5):
    for k in range(5):
        kd=kind(r,k)
        f.p.append(f'<rect x="{x0+off[k]+3}" y="{y0+off[r]+3}" width="{c-6}" height="{c-6}" rx="5" fill="{COL[kd]}" class="ln" stroke-width="1"/>')
        if r in (0,2,4) and k in (0,2,4):
            f.p.append(f'<circle cx="{x0+off[k]+c/2}" cy="{y0+off[r]+c/2}" r="7" fill="#1f1f1c"/>')
ly=y0+size+34
for i,(kd,txt) in enumerate([('corner','corner: 2 x 2 tiles'),('edge','edge: 2 x 1 tiles'),('centre','centre: 1 tile')]):
    yy=ly+24*i
    f.p.append(f'<rect x="{x0}" y="{yy-14}" width="18" height="18" rx="3" fill="{COL[kd]}" class="ln" stroke-width="1"/>')
    f.text(x0+28,yy,txt,15,anchor="start")
f.p.append(f'<circle cx="{x0+9}" cy="{ly+72-5}" r="7" fill="#1f1f1c"/>')
f.text(x0+28,ly+72,"the tile to watch",15,anchor="start")
# 3D chunks on solved cube
def chunk(cx,title,sel,sub):
    f.text(cx,30,title,17,True)
    F.cube(f,M.SOLVED,cx,190,20,show=sel)
    f.text(cx,330,sub[0],15); f.text(cx,352,sub[1],15)
chunk(450,"A 3x3 corner",lambda p:p[0]>=1 and p[1]>=1 and p[2]>=1,("the 2x2x2 chunk","at a corner"))
chunk(640,"A 3x3 edge",lambda p:p[0]==0 and p[1]>=1 and p[2]>=1,("the 1x2x2 chunk in","the middle of an edge"))
chunk(820,"A 3x3 centre",lambda p:p==(0,2,0),("the middle tile","of a face"))
f.text(635,395,"Two-layer turns move each chunk as one piece.",15,cls="muted")
f.save("parts.svg")
