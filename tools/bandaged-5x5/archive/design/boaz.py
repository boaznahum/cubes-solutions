import sys; sys.path.insert(0,'../align')
import os; os.chdir('../align'); from full import STATE; os.chdir('../design')
from greedy3 import step2 as shape_step
from finish2 import solve_shape, np, E_of, m, ORDER
import pickle
def pipeline(state, frame_moves):
    st=m.run(' '.join(frame_moves), state, m.BARS, check=True)
    st2,used,good=shape_step(st)
    assert good
    from wxsolve import solve_wx
    import finish2
    wx=solve_wx(np.array(st2))
    st3=np.array(st2)
    for q in wx: st3=st3[E_of(q)]
    assert finish2.sc(st3,'wx')==8
    out=[('wx',q) for q in wx]
    from dbg3 import wperm
    if wperm(st3)[0]==1:
        st3=st3[E_of(['d'])]; out.append(('parity',['d']))
    for ph in ORDER[1:]:
        st3=finish2.solve_phase(st3,ph,out)
        assert st3 is not None, out[-1]
    rest=[o[1] for o in out if o[0] in ORDER+['parity']]
    return used, rest
if __name__=="__main__":
    s=m.Solver(STATE,bars=m.BARS); s.frame()
    used,rest=pipeline(STATE, s.moves)
    allm=s.moves+[x for u in used for x in u.split()]+[x for r in rest for x in r]
    fin=m.run(' '.join(allm), STATE, m.BARS, check=True)
    # solved up to identical-looking centres?
    ok=all(m.STICKERS[fin[i]][1]==m.STICKERS[i][1] for i in range(m.NS))
    print('frame',len(s.moves),'shape',sum(len(u.split()) for u in used),'rest',sum(len(r) for r in rest),'solved-looking',ok)
    pickle.dump((s.moves,used,rest),open('boaz_solution.pkl','wb'))
