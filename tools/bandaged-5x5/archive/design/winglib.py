from lib1 import *
from shapelib import effect
import pickle, collections
out=collections.defaultdict(list)
n=0
for a in ALL:
    for x in ALL:
        for y in ALL:
            if x[0].lower()==y[0].lower(): continue
            B=[x,y]+inv([x])
            for seq in ([a]+B+inv([a])+inv(B),):
                e=effect(seq)
                if e is None: continue
                wx,k=e
                if wx: continue
                if k.get('wing',0) in (3,) or (k.get('x',0)==3 and len(k)==1) or (k.get('t',0)==3 and len(k)==1):
                    key=','.join(f'{a}{b}' for a,b in sorted(k.items()))
                    out[key].append(seq); n+=1
pickle.dump(dict(out),open('cyc.pkl','wb'))
print(n,{k:len(v) for k,v in out.items()})
for k,v in out.items(): print(k,' '.join(v[0]))
