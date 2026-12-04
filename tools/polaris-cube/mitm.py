import sys, itertools
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "polaris-cube"))
import model as M
places = [p for p in M.START if p[0] != "leaf"]          # 24 corner stickers + 6 stars
idx = {p: i for i, p in enumerate(places)}
names = [M.cname(c) for c in M.CORNERS]
moves = names + [n + "'" for n in names]
def perm_of(seq):
    s = M.run(seq)
    inv = {M.START[p]: p for p in places}
    return tuple(idx[inv[s[p]]] for p in places)          # pi(p) = where the piece now at p started
P = {m: perm_of(m) for m in moves}
def comp(a, b):  # pi_a o pi_b : seq a then b
    return tuple(a[b[i]] for i in range(len(a)))
def inv(a):
    r = [0]*len(a)
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
I = tuple(range(len(places)))
inverse_name = {m: (m[:-1] if m.endswith("'") else m + "'") for m in moves}
table = {I: ""}
frontier = {I: ""}
for d in range(4):
    nf = {}
    for p, s in frontier.items():
        last = s.split()[-1] if s else None
        for m in moves:
            if last and (m == inverse_name[last] or m == last): continue
            q = comp(p, P[m])
            if q not in table:
                t = (s + " " + m).strip()
                table[q] = t; nf[q] = t
    frontier = nf
print("table", len(table))
stars = [p for p in places if p[0] == p[1]]
def target(cycle):  # stars: piece at stars[cycle[i]] comes from stars[cycle[i-1]]... any 3-cycle
    t = list(I)
    for i in range(len(cycle)):
        t[idx[stars[cycle[i]]]] = idx[stars[cycle[i-1]]]
    return tuple(t)
def best(T):
    found = None
    for p, s in table.items():
        q = comp(inv(p), T)
        if q in table:
            seq = (s + " " + table[q]).strip()
            if found is None or len(seq.split()) < len(found.split()): found = seq
    return found
fn = [M.FACE[p[0]] for p in stars]
res = []
for c in itertools.combinations(range(6), 3):
    for cyc in (c, (c[0], c[2], c[1])):
        b = best(target(cyc))
        res.append((len(b.split()) if b else 99, "".join(fn[i] for i in cyc), b))
for c in sorted(res)[:12]: print(c)
# 2-2 swaps
res2 = []
for a, b in itertools.combinations(range(6), 2):
    for c, d in itertools.combinations([x for x in range(6) if x not in (a, b)], 2):
        if (c, d) < (a, b): continue
        T = list(I)
        for x, y in ((a, b), (c, d)):
            T[idx[stars[x]]], T[idx[stars[y]]] = idx[stars[y]], idx[stars[x]]
        bb = best(tuple(T))
        res2.append((len(bb.split()) if bb else 99, f"{fn[a]}{fn[b]}+{fn[c]}{fn[d]}", bb))
for c in sorted(res2)[:15]: print(c)
