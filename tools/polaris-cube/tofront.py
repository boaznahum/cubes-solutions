import solve_stars as S, model as M
S.moves = ["URF","ULF","DRF","DLF","URF'","ULF'","DRF'","DLF'"]
tab = S.table_to(6)
st = {f: S.idx[(M.AXIS[f], M.AXIS[f])] for f in "UDFBLR"}
def effect(mapping):            # mapping: star from face a ends at face b
    T = list(S.I)
    for a, b in mapping.items():
        T[st[b]] = st[a]        # place b now holds piece from a
    return tuple(T)
def shortest(T):
    best = None
    for p, s in tab.items():
        q = S.comp(S.inv(p), T)
        if q in tab:
            seq = (s + " " + tab[q]).strip()
            if best is None or len(seq.split()) < len(best.split()): best = seq
    return best
cands = []
for X in "DLRB":
    cands.append((f"U→F→{X}→U", {"U": "F", "F": X, X: "U"}))
for a, b in (("D","B"), ("L","R"), ("D","L"), ("D","R"), ("B","L"), ("B","R")):
    cands.append((f"U↔F + {a}↔{b}", {"U": "F", "F": "U", a: b, b: a}))
for name, m in cands:
    b = shortest(effect(m))
    print(f"{name:14s}", len(b.split()) if b else "-", b)
