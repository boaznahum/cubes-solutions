exec(open('pic2.py').read().split("# tile 1:")[0])
S=pickle.load(open('tools/bandaged-5x5/archive/design/boaz11_red.pkl','rb'))
C30,S30=F.C30,F.S30
projR=F.proj; VR=list(F.VIEW)
def projL(v, ox, oy, s):
    x,y,z=v
    return ox + (x + z) * C30 * s, oy + ((-x + z) * S30 - y) * s
def view(side):
    if side=='L': F.proj=projL; F.VIEW=[(0,1,0),(0,0,1),(-1,0,0)]
    else: F.proj=projR; F.VIEW=VR
def mkmulti(tiles):
    def fill(st, slot, show, show_pos=None):
        p,n=M.STICKERS[slot]
        for cells,nn,col in tiles:
            if p in cells and n==nn: return col
        if p in CENT or (p in TOPF and n==(0,1,0)): return F.HEX[M.FACE_OF[M.STICKERS[st[slot]][1]]]
        return F.HEX['grey']
    return fill
def draw(f, st, side, ox, tiles, dashed=()):
    view(side); F.sticker_fill=mkmulti(tiles); F.cube(f, st, ox, 150, 18)
    for cells,nn,col in tiles: outline(f,cells,nn,18,ox,150)
    for cells,nn in dashed: outline(f,cells,nn,18,ox,150,dash=True)
def panel(name, st0, hold, seq, before, after, vb, va, title, cap0, cap1, label):
    w,h=540,300
    s0=M.run(hold, st0) if hold else st0
    s1=M.run(seq, s0, M.BARS, check=True)
    f=F.Fig(w,h,label); f.text(w/2,24,title,17,True)
    draw(f,s0,vb,110,before[0],before[1]); draw(f,s1,va,w-110,after,())
    mv=seq.split()
    lines=[seq] if len(mv)<=4 else [' '.join(mv[:2]),' '.join(mv[2:])]
    for i,ln in enumerate(lines): f.text(w/2,118-24*(len(lines)-1)+24*i,ln,19,True,mono=True)
    f.arrow(w/2-60,140,w/2+60)
    f.text(110,h-14,cap0,14,cls='muted'); f.text(w-110,h-14,cap1,14,cls='muted')
    f.save(name+'.svg')
    return M.run((' '.join(inv(hold.split()))) if hold else '', s1) if hold else s1
OR,BL,GR='#f08236','#2f7fd0','#2fa35f'
# step 1: orange front (y'), coordinates in that hold
a=panel('p1', S, "y'", "Rw' Fw' r2 Fw Rw",
   ([([(1,-2,2),(1,-1,2)],(0,0,1),OR)], [([(2,2,1),(2,1,1)],(1,0,0))]),
   [([(2,2,1),(2,1,1)],(1,0,0),OR), ([(-2,-1,2),(-1,-1,2)],(0,0,1),BL)], 'R','R',
   '1. Orange in front, yellow on top','dashed: an empty place','orange up; blue tile from white',
   "Orange in front, yellow on top. Rw' Fw' r2 Fw Rw stands the orange long tile up at the top of the blue face, left of centre; the blue long tile from the white face comes to lie across row 4 of the orange face.")
b=panel('p2', a, "", "Dw R' b2 R",
   ([([(-2,-1,2),(-1,-1,2)],(0,0,1),GR), ([(-2,-1,-2),(-2,-1,-1)],(-1,0,0),BL)], [([(-2,2,-1),(-2,1,-1)],(-1,0,0))]),
   [([(-2,2,-1),(-2,1,-1)],(-1,0,0),GR), ([(-2,-1,2),(-1,-1,2)],(0,0,1),BL)], 'L','L',
   '2. Blue in front, yellow on top','seen from the left','green up; blue now in row 4',
   "Blue in front, yellow on top, seen from the left. Dw R' b2 R stands the green long tile up at the top of the orange face, left of centre; the blue long tile comes to lie across row 4 of the blue face, left half.")
c=panel('p3', b, "", "Lw' f Lw",
   ([([(-2,-1,2),(-1,-1,2)],(0,0,1),BL)], [([(2,2,1),(2,1,1)],(1,0,0))]),
   [([(2,2,1),(2,1,1)],(1,0,0),BL)], 'R','R',
   '3. If the red face has the empty place','dashed: the empty place','all 8 up',
   "Blue in front, yellow on top. If the empty place is on the red face, left of centre: Lw' f Lw stands the blue long tile up there.")
