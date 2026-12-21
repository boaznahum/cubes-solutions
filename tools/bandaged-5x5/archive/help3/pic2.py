import sys, pickle
sys.path.insert(0,'guides/bandaged-5x5')
sys.path.insert(0,'tools/bandaged-5x5/archive/design')
import model as M, figures as F
F.OUT='tools/bandaged-5x5/archive/help3'
def outline(f, ps, n, s, ox, oy, dash=False):
    u,v=F.axes(n)
    pa,pb=ps
    c=tuple((pa[i]+pb[i])/2+0.5*n[i] for i in range(3))
    d=[i for i in range(3) if pa[i]!=pb[i]][0]
    du=0.98 if u[d] else 0.5; dv=0.98 if v[d] else 0.5
    q=F.pts(F.quad(c,u,v,du,dv),ox,oy,s)
    da=' stroke-dasharray="6 4"' if dash else ''
    if not dash: f.p.append(f'<polygon points="{q}" class="ln" fill="none" stroke-width="7" stroke-linejoin="round"/>')
    f.p.append(f'<polygon points="{q}" class="track" fill="none" stroke-width="3.5" stroke-linejoin="round"{da}/>')
from lib import inv
A="r Dw r' Dw' r'"; Lh="l' Dw' l Dw l"
def I(s): return ' '.join(inv(s.split()))
def conj(h,a): return (h+' '+a+' '+I(h)).strip()
S=pickle.load(open('tools/bandaged-5x5/archive/design/boaz5_AB.pkl','rb'))
CENT={p for p in M.POSITIONS if M.kind(p)=='centre'}
TOPF={p for p in M.POSITIONS if p[1]==2 and M.kind(p) in ('corner','midge')}
def mk(mv, colour):
    def fill(st, slot, show, show_pos=None):
        p,n=M.STICKERS[slot]
        if p in mv[0] and n==mv[1]: return colour
        if p in CENT or (p in TOPF and n==(0,1,0)): return F.HEX[M.FACE_OF[M.STICKERS[st[slot]][1]]]
        return F.HEX['grey']
    return fill
def panel(f, st0, seq, src, tgt, colour, title, cap0, cap1, w=520, h=300):
    st1=M.run(seq, st0, M.BARS, check=True)
    f.text(w/2,24,title,17,True)
    F.sticker_fill=mk(src,colour); F.cube(f, st0, 110, 150, 18); outline(f,*src,18,110,150); outline(f,*tgt,18,110,150,dash=True)
    F.sticker_fill=mk((tgt[0],tgt[1]),colour); F.cube(f, st1, w-110, 150, 18); outline(f,*tgt,18,w-110,150)
    f.text(w/2,118,seq,19,True,mono=True); f.arrow(w/2-55,140,w/2+55)
    f.text(110,h-14,cap0,14,cls='muted'); f.text(w-110,h-14,cap1,14,cls='muted')
    return st1
# tile 1: green front (y2), Dw, then A  -- usual view (front, right, top)
t1=M.run("y2 Dw", S, M.BARS, check=True)
f=F.Fig(520,300,"Green in front, yellow on top, after Dw: the red long tile stands on the right face one column in from the front edge. r Dw r' Dw' r' lifts it into the empty place on the green face, right of centre.")
after1=panel(f,t1,A,([(2,-2,1),(2,-1,1)],(1,0,0)),([(1,2,2),(1,1,2)],(0,0,1)),'#d8312c','Tile 1: green in front, yellow on top, then Dw','dashed: the empty place','red tile up')
f.save('tile1.svg')
# tile 2: red front, Dw', then left-hand version, seen from front-left
st=M.run("y2", after1)   # back to blue front
t2=M.run("y Dw'", st, M.BARS, check=True)
C30,S30=F.C30,F.S30
def projL(v, ox, oy, s):
    x,y,z=v
    return ox + (x + z) * C30 * s, oy + ((-x + z) * S30 - y) * s
F.proj=projL; F.VIEW=[(0,1,0),(0,0,1),(-1,0,0)]
f=F.Fig(520,300,"Red in front, yellow on top, after Dw': the orange long tile stands on the left face one column in from the front edge. l' Dw' l Dw l lifts it into the empty place on the red face, left of centre.")
after2=panel(f,t2,Lh,([(-2,-2,1),(-2,-1,1)],(-1,0,0)),([(-1,2,2),(-1,1,2)],(0,0,1)),'#f08236',"Tile 2: red in front, yellow on top, then Dw'",'dashed: the empty place','orange tile up')
f.save('tile2.svg')
