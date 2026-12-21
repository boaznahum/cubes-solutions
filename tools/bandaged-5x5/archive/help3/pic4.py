exec(open('pic2.py').read().split("# tile 1:")[0])
S=pickle.load(open('tools/bandaged-5x5/archive/design/boaz8.pkl','rb'))
C30,S30=F.C30,F.S30
projR=F.proj; VR=list(F.VIEW)
def projL(v, ox, oy, s):
    x,y,z=v
    return ox + (x + z) * C30 * s, oy + ((-x + z) * S30 - y) * s
def view(side):
    if side=='L': F.proj=projL; F.VIEW=[(0,1,0),(0,0,1),(-1,0,0)]
    else: F.proj=projR; F.VIEW=VR
def panel(name, st0, seq, src, tgt, colour, title, label):
    w,h=540,300
    st1=M.run(seq, st0, M.BARS, check=True)
    f=F.Fig(w,h,label)
    f.text(w/2,24,title,17,True)
    view('L'); F.sticker_fill=mk(src,colour); F.cube(f, st0, 110, 150, 18); outline(f,*src,18,110,150)
    view('R'); F.sticker_fill=mk(tgt,colour); F.cube(f, st1, w-110, 150, 18); outline(f,*tgt,18,w-110,150)
    f.text(w/2,118,seq,19,True,mono=True); f.arrow(w/2-60,140,w/2+60)
    f.text(110,h-14,'seen from the left',14,cls='muted'); f.text(w-110,h-14,'seen from the right',14,cls='muted')
    f.save(name+'.svg')
    return st1
mid=panel('fix1', S, "R d2 R'", ([(-2,-1,2),(-2,-1,1)],(-1,0,0)), ([(2,2,-1),(2,1,-1)],(1,0,0)), '#2fa35f',
          '1. Blue in front, yellow on top', "Blue in front, yellow on top. The green long tile lies across row 4 of the orange face, near the front. R d2 R' stands it up at the top of the red face, right of centre.")
panel('fix2', mid, "Dw Lw' f Lw", ([(-2,-1,-2),(-2,-1,-1)],(-1,0,0)), ([(2,2,1),(2,1,1)],(1,0,0)), '#2f7fd0',
      '2. Still blue in front, yellow on top', "Still blue in front. The blue long tile now lies across row 4 of the orange face, near the back. Dw Lw' f Lw stands it up at the top of the red face, left of centre.")
