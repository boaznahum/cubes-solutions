import sys, pickle
sys.path.insert(0,'guides/bandaged-5x5')
import model as M, figures as F
F.OUT='tools/bandaged-5x5/archive/help3'
st=pickle.load(open('tools/bandaged-5x5/archive/design/boaz4_green.pkl','rb'))
st0=M.run("y'", st)
A="r Dw r' Dw' r'"
st1=M.run(A, st0, M.BARS, check=True)
SRC=[(2,-2,1),(2,-1,1)]; TGT=[(1,2,2),(1,1,2)]
def mpos(ps,n): return [p for p in ps]+[None,n] if False else ps
def outline(f, ps, n, s, ox, oy, dash=False):
    u,v=F.axes(n)
    pa,pb=ps
    c=tuple((pa[i]+pb[i])/2+0.5*n[i] for i in range(3))
    d=[i for i in range(3) if pa[i]!=pb[i]][0]
    du=0.98 if u[d] else 0.5; dv=0.98 if v[d] else 0.5
    q=F.pts(F.quad(c,u,v,du,dv),ox,oy,s)
    da=' stroke-dasharray="6 4"' if dash else ''
    f.p.append(f'<polygon points="{q}" class="ln" fill="none" stroke-width="7" stroke-linejoin="round"/>' if not dash else '')
    f.p.append(f'<polygon points="{q}" class="track" fill="none" stroke-width="3.5" stroke-linejoin="round"{da}/>')
CENT={p for p in M.POSITIONS if M.kind(p)=='centre'}
TOPF={p for p in M.POSITIONS if p[1]==2 and M.kind(p) in ('corner','midge')}
def mk(moving_pos):
    def fill(st, slot, show, show_pos=None):
        p,n=M.STICKERS[slot]
        if p in moving_pos[0] and n==moving_pos[1]: return '#d8312c'
        if p in CENT or (p in TOPF and n==(0,1,0)): return F.HEX[M.FACE_OF[M.STICKERS[st[slot]][1]]]
        return F.HEX['grey']
    return fill
w,h=520,300
f=F.Fig(w,h,"Hold orange in front, yellow on top. The red long tile stands at the bottom of the right face, next to you. r Dw r' Dw' r' lifts it into the empty place at the top of the front face, right of centre.")
f.text(w/2,24,'Orange in front, yellow on top',17,True)
F.sticker_fill=mk((SRC,(1,0,0))); F.cube(f, st0, 110, 150, 18); outline(f,SRC,(1,0,0),18,110,150); outline(f,TGT,(0,0,1),18,110,150,dash=True)
F.sticker_fill=mk((TGT,(0,0,1))); F.cube(f, st1, w-110, 150, 18); outline(f,TGT,(0,0,1),18,w-110,150)
f.text(w/2,118,"r Dw r' Dw' r'",19,True,mono=True)
f.arrow(w/2-55,140,w/2+55)
f.text(110,h-14,'dashed: the empty place',14,cls='muted')
f.text(w-110,h-14,'after: red tile up',14,cls='muted')
f.save('lift.svg')
