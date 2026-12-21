from ysim3 import *
import ysim, ysim3
def run(lib, N):
    ysim3.OPTS=list(ysim.options(lib))
    S=pickle.load(open('ylayer_states.pkl','rb'))
    ok=0; ok_nos=0; c=collections.Counter()
    for s in S[:N]:
        g,used,st=solve3(s); ok+=g; c.update(used)
        ok_nos+= g and not any(u.startswith('sideways') for u in used)
    return ok, ok_nos, c
if __name__=="__main__":
    base=dict(LIB)
    for name,lib in [('base',base),
                     ('stand Bw',{**base,'stand':["Bw Dw' r2 Dw Bw'","Lw' Dw f2 Dw' Lw"]})]:
        print(name, run(lib,60), flush=True)
