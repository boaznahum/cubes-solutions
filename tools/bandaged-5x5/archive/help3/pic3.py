exec(open('pic2.py').read().split("# tile 1:")[0])
S=pickle.load(open('tools/bandaged-5x5/archive/design/boaz6.pkl','rb'))
C30,S30=F.C30,F.S30
def projL(v, ox, oy, s):
    x,y,z=v
    return ox + (x + z) * C30 * s, oy + ((-x + z) * S30 - y) * s
F.proj=projL; F.VIEW=[(0,1,0),(0,0,1),(-1,0,0)]
w,h=540,300
f=F.Fig(w,h,"Blue in front, yellow on top. The orange long tile stands at the bottom of the blue face, right of centre; the empty place is at the top of the blue face, left of centre. Dw' then l' Dw' l Dw l lifts it in.")
seq="Dw' l' Dw' l Dw l"
st1=M.run(seq, S, M.BARS, check=True)
src=([(1,-2,2),(1,-1,2)],(0,0,1)); tgt=([(-1,2,2),(-1,1,2)],(0,0,1))
f.text(w/2,24,'Blue in front, yellow on top',17,True)
F.sticker_fill=mk(src,'#f08236'); F.cube(f, S, 110, 150, 18); outline(f,*src,18,110,150); outline(f,*tgt,18,110,150,dash=True)
F.sticker_fill=mk(tgt,'#f08236'); F.cube(f, st1, w-110, 150, 18); outline(f,*tgt,18,w-110,150)
f.text(w/2,96,"Dw'",19,True,mono=True); f.text(w/2,122,"l' Dw' l Dw l",19,True,mono=True)
f.arrow(w/2-60,144,w/2+60)
f.text(110,h-14,'dashed: the empty place',14,cls='muted'); f.text(w-110,h-14,'orange tile up',14,cls='muted')
f.save('tile3.svg')
