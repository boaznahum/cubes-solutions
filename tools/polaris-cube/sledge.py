import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "polaris-cube"))
import model as M
from itertools import permutations
def rot_name(n, f):            # whole-puzzle rotation applied to a corner name
    return M.cname(f(M.corner(n)))
ROT = {"y2": lambda p: (-p[0], p[1], -p[2]), "x2": lambda p: (p[0], -p[1], -p[2]), "z2": lambda p: (-p[0], -p[1], p[2])}
names = [M.cname(c) for c in M.CORNERS]
def report(seq):
    s = M.run(seq)
    mv = M.moved(s)
    corners = sorted({M.cname(p[0]) for p in mv if p[0] != "leaf" and p[0] != p[1]})
    stars = {M.FACE[p[0]]: s[p].split()[1] for p in mv if p[0] != "leaf" and p[0] == p[1]}
    return corners, stars, sum(p[0] == "leaf" for p in mv)
seen = set()
for A in names:
    for B in names:
        a, b = M.corner(A), M.corner(B)
        if M.dot(a, b) != -1: continue            # diagonal on a face, like WCA R and L
        S = f"{A}' {B} {A} {B}'"
        for r, f in ROT.items():
            S2 = f"{rot_name(A, f)}' {rot_name(B, f)} {rot_name(A, f)} {rot_name(B, f)}'"
            c, st, lv = report(S + " " + S2)
            if not c:
                key = (S, r)
                print(f"{S:22s} then {r} then again: corners moved {c}, stars {st}, leaves {lv}")
print("single sledgehammer, e.g.:", report("DRB' DLF DRB DLF'"))
print("--- any pair, positions only (corner colours fixable by twists) ---")
def pos_ok(s):
    return all(s[(c, M.faces_of(c)[0])].split()[1].split(".")[0] == M.cname(c) for c in M.CORNERS)
out = set()
for A in names:
    for B in names:
        if A == B: continue
        for form in ("{a}' {b} {a} {b}'", "{a} {b}' {a}' {b}"):
            S = form.format(a=A, b=B)
            for r, f in ROT.items():
                S2 = form.format(a=rot_name(A, f), b=rot_name(B, f))
                s = M.run(S + " " + S2)
                if pos_ok(s):
                    st = {M.FACE[p[0]]: s[p].split()[1] for p in M.moved(s) if p[0] != "leaf" and p[0] == p[1]}
                    rel = M.dot(M.corner(A), M.corner(B))
                    out.add((rel, r, tuple(sorted(st.items()))))
for o in sorted(out): print(o)
print("--- counts by relation ---")
from collections import Counter
print(Counter(o[0] for o in out))
print("--- strict (corner colours too) ---")
for A in names:
    for B in names:
        if M.dot(M.corner(A), M.corner(B)) != 1: continue
        for form in ("{a}' {b} {a} {b}'", "{a} {b}' {a}' {b}"):
            S = form.format(a=A, b=B)
            for r, f in ROT.items():
                S2 = form.format(a=rot_name(A, f), b=rot_name(B, f))
                s = M.run(S + " " + S2)
                if pos_ok(s):
                    st = {M.FACE[p[0]]: s[p].split()[1] for p in M.moved(s) if p[0] != "leaf" and p[0] == p[1]}
                    tw = [M.cname(c) for c in M.CORNERS if any(s[(c, x)] != M.START[(c, x)] for x in M.faces_of(c))]
                    if set(st) == {"U", "F", "D", "B"} and len(st) == 4 and st["U"] == "F":
                        print(S, "|", r, "|", S2, "| stars", st, "| corners needing a twist:", tw)
print("--- any variant fully clean (no twists needed)? ---")
n = 0
for A in names:
    for B in names:
        if A == B: continue
        for form in ("{a}' {b} {a} {b}'", "{a} {b}' {a}' {b}"):
            S = form.format(a=A, b=B)
            for r, f in list(ROT.items()):
                S2 = form.format(a=rot_name(A, f), b=rot_name(B, f))
                s = M.run(S + " " + S2)
                if all(s[p] == M.START[p] for p in M.START if p[0] != "leaf" and p[0] != p[1]):
                    n += 1
print("clean variants:", n)
print("--- clean variants by star effect ---")
from collections import defaultdict
eff = defaultdict(list)
for A in names:
    for B in names:
        if A == B: continue
        for form in ("{a}' {b} {a} {b}'", "{a} {b}' {a}' {b}"):
            S = form.format(a=A, b=B)
            for r, f in list(ROT.items()):
                S2 = form.format(a=rot_name(A, f), b=rot_name(B, f))
                s = M.run(S + " " + S2)
                if all(s[p] == M.START[p] for p in M.START if p[0] != "leaf" and p[0] != p[1]):
                    st = tuple(sorted((M.FACE[p[0]], s[p].split()[1]) for p in M.moved(s) if p[0] != "leaf" and p[0] == p[1]))
                    eff[st].append((M.dot(M.corner(A), M.corner(B)), S, r, S2))
for st, L in eff.items():
    print(st, len(L), L[0])
