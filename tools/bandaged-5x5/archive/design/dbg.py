from boaz import *
s=m.Solver(STATE,bars=m.BARS); s.frame()
st=m.run(' '.join(s.moves), STATE, m.BARS, check=True)
st2,used,good=shape_step(st)
pickle.dump((s.moves,used,st2),open('shape_state.pkl','wb'))
import finish2
st2=np.array(st2)
print('frame ok', (st2[finish2.FR]==finish2.FR).all(), 'wx score', finish2.sc(st2,'wx'))
out=[]
r=finish2.solve_phase(st2,'wx',out,maxit=10)
for o in out: print(o[0], len(o[1]) if o[0]=='wx' else o)
