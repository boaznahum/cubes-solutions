"""States with only the yellow (top) layer of the 3x3 of chunks solved; the rest random."""
import os, sys, random, pickle
from lib1 import *
_cwd=os.getcwd(); os.chdir('../tpwork')
import twophase.solver as sv, twophase.cubie as cb
os.chdir(_cwd)
def random_lower(rng):
    """A random 3x3 state with the U layer solved, as a facelet string."""
    while True:
        cp=list(range(8)); low=[4,5,6,7]; perm=low[:]; rng.shuffle(perm)
        for a,b in zip(low,perm): cp[a]=b
        co=[0]*8
        for i in low[:-1]: co[i]=rng.randrange(3)
        co[low[-1]]=(-sum(co))%3
        ep=list(range(12)); lowe=list(range(4,12)); pe=lowe[:]; rng.shuffle(pe)
        for a,b in zip(lowe,pe): ep[a]=b
        eo=[0]*12
        for i in lowe[:-1]: eo[i]=rng.randrange(2)
        eo[lowe[-1]]=(-sum(eo))%2
        c=cb.CubieCube([cb.Corner(x) for x in cp] if False else None)
        c=cb.CubieCube(); c.cp=[cb.Corner(x) for x in cp] if hasattr(cb,'Corner') else cp
        from twophase.enums import Corner, Edge
        c.cp=[Corner(x) for x in cp]; c.co=co; c.ep=[Edge(x) for x in ep]; c.eo=eo
        if c.corner_parity()!=c.edge_parity(): continue
        return c.to_facelet_cube().to_string()
def wide(sol):
    return [t[0]+'w'+{1:'',2:'2',3:"'"}[int(t[1])] for t in sol.split('(')[0].split()]
def make(rng):
    s=m.Solver(m.scramble(rng,bars=m.BARS),bars=m.BARS); s.frame()
    fs=random_lower(rng)
    os.chdir('../tpwork'); sol=sv.solve(fs,0,2); os.chdir(_cwd)
    seq=inv(wide(sol))           # solved -> that state
    st=m.run(' '.join(seq), s.st, m.BARS, check=True)
    return st
if __name__=="__main__":
    rng=random.Random(1); out=[]
    for i in range(int(sys.argv[1])):
        out.append(make(rng)); print(i,flush=True)
    pickle.dump(out,open('ylayer_states.pkl','wb'))
