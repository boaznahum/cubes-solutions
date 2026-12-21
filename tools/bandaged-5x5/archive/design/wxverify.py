import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
exec("\n".join(open('wx1class.py').read().split("\n")[3:30]))
import pickle
st6=pickle.load(open('now_state.pkl','rb'))[1]   # a model state after step 3 (3x3 done, tiles up)
for s in ["R2 f2 R2","R2 b2 R2","F2 r2 F2","F2 l2 F2","R' Dw B' l2 B Dw' R","R' Dw' B' d2 B Dw R"]:
    seq=s.split()
    a=m.run(s, m.SOLVED, m.BARS, check=True)
    b=m.run(s, st6, m.BARS, check=True)
    print(s,'| legal from solved and from a real step-3 state | frame kept:',frame_ok(a), '| swaps:',[ [NAMES[k] for k in c] for c in cycles(pos_of(seq))])
