import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "polaris-cube"))
import model as M
from collections import deque

places = list(M.START)
cpl = [p for p in places if p[0] != "leaf" and p[0] != p[1]]
corner_pos = M.CORNERS
faces = list(M.AXIS.values())
names = [M.cname(c) for c in corner_pos]
moves = names + [n + "'" for n in names]

def piece_of(label):  # "corner URF.U" -> "URF"; "star U" -> "U"
    return label.split()[1].split(".")[0]

# abstract action of each move: corner position perm + star perm
def action(m):
    s = M.run(m)
    cp = tuple(piece_of(s[(c, M.faces_of(c)[0])]) for c in corner_pos)
    st = tuple(piece_of(s[(f, f)]) for f in faces)
    return cp, st
start_cp = tuple(M.cname(c) for c in corner_pos)
start_st = tuple(M.FACE[f] for f in faces)
# position perms as index maps: new[i] = old[pi[i]]
act = {}
for m in moves:
    cp, st = action(m)
    act[m] = ([start_cp.index(x) for x in cp], [start_st.index(x) for x in st])

def apply(state, m):
    cp, st = state; pc, ps = act[m]
    return tuple(cp[i] for i in pc), tuple(st[i] for i in ps)

S0 = (start_cp, start_st)
prev = {S0: None}
q = deque([S0])
while q:
    x = q.popleft()
    for m in moves:
        y = apply(x, m)
        if y not in prev:
            prev[y] = (x, m); q.append(y)
print("reachable (corner positions, stars):", len(prev))
def path(y):
    out = []
    while prev[y]:
        x, m = prev[y]; out.append(m); y = x
    return " ".join(reversed(out))
solved_c = [y for y in prev if y[0] == start_cp]
print("star arrangements with corners in place:", len(solved_c))
import itertools
from collections import Counter
def cyc(st):
    seen=set(); out=[]
    for i in range(6):
        if i in seen: continue
        j=i; c=[]
        while j not in seen:
            seen.add(j); c.append(start_st[j]); j=start_st.index(st[j])
        if len(c)>1: out.append("".join(c))
    return out
res = sorted(solved_c, key=lambda y: len(path(y).split()))
for y in res[:40]:
    print(cyc(y[1]), len(path(y).split()), path(y))
# corners-only: how many corner position states
print("corner position states:", len({y[0] for y in prev}))
