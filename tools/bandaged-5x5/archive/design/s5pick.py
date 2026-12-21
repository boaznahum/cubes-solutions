import pickle, collections
res = pickle.load(open('tools/bandaged-5x5/archive/design/s5comm2.pkl', 'rb'))
def face(p):
    for ax, n in ((1, 'U'), (2, 'F'), (0, 'R')):
        pass
    x, y, z = p
    if y == 2: return 'U'
    if y == -2: return 'D'
    if z == 2: return 'F'
    if z == -2: return 'B'
    if x == 2: return 'R'
    return 'L'
TARGET = {'x': [(1, 2, 1), (-1, 2, 1)], 't': [(0, 2, 1)]}
out = collections.defaultdict(list)
for seq, (k, cyc) in res.items():
    mv = seq.split()
    if any(m[0] in 'Bb' for m in mv): continue
    # cyc: home position -> where its piece went
    ups = [p for p in cyc if p[1] == 2]
    if len(ups) != 1: continue
    tgt = ups[0]
    if tgt not in TARGET[k]: continue
    src = [p for p, q in cyc.items() if q == tgt][0]
    third = cyc[tgt]
    out[(k, tgt, src)].append((seq, third))
for key in sorted(out):
    k, tgt, src = key
    best = sorted(out[key], key=lambda s: (sum(m[0] in 'MESmes' for m in s[0].split()), s[0]))
    print(k, 'target', tgt, 'source', src, face(src), len(best), '|', best[0][0], '| third', best[0][1], face(best[0][1]))
