"""The sequences of at most 9 turns that exchange pairs in the ready shape, with the places by number (data/exchanges.json).

    python3 -B tools/bandaged-3x3-tiles/short_exchanges.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "../../guides/bandaged-3x3-tiles")]
import model as M
N={"white-green-red":1,"white-green-orange":2,"white-blue-red":3,"yellow-blue-red":4,"yellow-blue-orange":5,"yellow-green-orange":6,"yellow-green-red":7}
D=json.load(open(os.path.join(HERE, 'data/exchanges.json')))
def cyc(seq):
    st=M.run(seq); g={N[b]:N[M.BLOCK_OF[M.block_places(st,b)[0]]] for b in M.PAIRS}
    out=[];seen=set()
    for i in range(1,8):
        if i in seen or g[i]==i: continue
        c=[i];seen.add(i);j=g[i]
        while j!=i: c.append(j);seen.add(j);j=g[j]
        out.append("→".join(map(str,c)))
    return out
for e in D['rows']:
    if e['turns']<=9: print(e['turns'],e['seq'].ljust(28),cyc(e['seq']))
