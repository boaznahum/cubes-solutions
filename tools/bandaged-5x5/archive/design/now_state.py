import io,contextlib,pickle
with contextlib.redirect_stdout(io.StringIO()):
    import ysim3
    from ysim6 import options6, mirror
    from ystep2 import top_ok, cur_bars, ntop
    import model as m
E={'flat':["r' Dw r","Bw r Bw'"], 'side':["Bw r' Bw'","Fw d' Fw'","F' r2 F","R d2 R'","R' b2 R","F l2 F'"],
   'stand':["r Dw r' Dw' r'","Fw Rw f2 Rw' Fw'"]}
L={k:sum([[a,mirror(a)] for a in v],[]) for k,v in E.items()}; L['slice']=["r","r'","f","f'"]
ysim3.OPTS=list(options6(L))
S=pickle.load(open('ylayer_states.pkl','rb'))
g,used,st=ysim3.solve3(S[1])
print('after step 2: up',ntop(cur_bars(st)),'top ok',top_ok(st))
s=m.Solver(st, bars=m.BARS); s.frame()
print('after step 3: frame ok',m.frame_ok(s.st),'up',ntop(cur_bars(s.st)),'moves',len(s.moves))
pickle.dump((st,s.st),open('now_state.pkl','wb'))
