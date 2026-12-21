import io,contextlib,pickle
with contextlib.redirect_stdout(io.StringIO()):
    import ysim3
    from ysim6 import options6, mirror
    from ystep2 import top_ok, cur_bars, ntop, WXI, slot
    import model as m
E={'flat':["r' Dw r","Bw r Bw'"], 'side':["Bw r' Bw'","Fw d' Fw'","F' r2 F","R d2 R'","R' b2 R","F l2 F'"],
   'stand':["r Dw r' Dw' r'","Fw Rw f2 Rw' Fw'"]}
L={k:sum([[a,mirror(a)] for a in v],[]) for k,v in E.items()}; L['slice']=["r","r'","f","f'"]
ysim3.OPTS=list(options6(L))
S=pickle.load(open('ylayer_states.pkl','rb'))
def side(p):  # left/right of centre on its side face, yellow up
    x,y,z=p
    if z==2: return 'L' if x<0 else 'R'
    if z==-2: return 'L' if x>0 else 'R'
    if x==2: return 'L' if z>0 else 'R'
    return 'L' if z<0 else 'R'
HOME={i:m.BARS[i][0] for i in WXI}
for k,s in enumerate(S[:6]):
    g,used,st=ysim3.solve3(s)
    if not g: print(k,'not solved'); continue
    b=cur_bars(st)
    U=[[m.facelet(st,'U',r,c) for c in range(1,6)] for r in range(1,6)]
    wings_yellow=all(U[r][c]=='U' for r,c in [(0,1),(0,3),(4,1),(4,3),(1,0),(3,0),(1,4),(3,4)])
    inner=[U[r][c] for r in (1,2,3) for c in (1,2,3) if (r,c)!=(2,2)]
    free=[f for f in ['U','u','D','d','E','R','r','M','L','l','F','f','S','B','b'] if m.allowed(st,f,m.BARS)]
    same=all(side(slot(b[i])[0])==side(HOME[i]) for i in WXI)
    print(k,'up',ntop(b),'top frame ok',top_ok(st),'| top wings yellow',wings_yellow,'| inner top',inner,'| free',''.join(free),'| each tile on its home side of centre',same)
