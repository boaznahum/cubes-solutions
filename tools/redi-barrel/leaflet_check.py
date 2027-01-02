"""The recipes of the maker's leaflet (LEAFLET.md) on the guide's model: what each one moves, and in which end places each end edge can lie flat.

    python3 tools/redi-barrel/leaflet_check.py
"""
import os, sys; sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "redi-barrel"))
from model import *
L="""2 case1|RL'R'L
2 case2|L'RLR'
4 a|LRL'R'
4 b|R'L'RL
4 c|RL'R'L
4 d|L'RLR'
5 c1|R'LRL'
5 c2|LR'L'R
single|RL'R'L'RL'R'L'"""
import re
for l in L.split('\n'):
    n,s=l.split('|'); q=' '.join({'R':'1','L':'2'}[a]+('i' if b else '') for a,b in re.findall(r"([RL])('?)",s)); print(n,s,'=',q,'->',effect(q))
# where can one end edge lie flat?
E0=[e for e in EDGES if e[1]]
for e in E0:
    seen={(e,(0,e[1],0))};todo=list(seen)
    while todo:
        p,f=todo.pop()
        for a in CORNERS:
            if dot(a,p)==2:
                t=third(a);q=(app(t,p),app(t,f))
                if q not in seen: seen.add(q);todo.append(q)
    assert len(seen)==12
    print(name(e),COLOUR[e],'flat in',[name(p) for p,f in seen if p[1] and f==(0,p[1],0)])
