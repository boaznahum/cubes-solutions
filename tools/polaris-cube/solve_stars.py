"""Shortest turn sequences that fix a given star arrangement, corners staying solved."""
import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "polaris-cube"))
import model as M
from collections import deque

places = [p for p in M.START if p[0] != "leaf"]
idx = {p: i for i, p in enumerate(places)}
names = [M.cname(c) for c in M.CORNERS]
moves = names + [n + "'" for n in names]
INV = {m: (m[:-1] if m.endswith("'") else m + "'") for m in moves}

def perm_of_state(s):
    inv = {M.START[p]: p for p in places}
    return tuple(idx[inv[s[p]]] for p in places)
P = {m: perm_of_state(M.run(m)) for m in moves}
def comp(a, b): return tuple(a[i] for i in b)
def inv(a):
    r = [0] * len(a)
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
I = tuple(range(len(places)))

def current_state(now):   # now: {face: face whose star sits there}
    s = dict(M.START)
    for f, g in now.items():
        s[(M.AXIS[f], M.AXIS[f])] = f"star {g}"
    return s

def table_to(depth):
    t = {I: ""}; fr = {I: ""}
    for _ in range(depth):
        nf = {}
        for p, s in fr.items():
            last = s.split()[-1] if s else None
            for m in moves:
                if last and m in (INV[last], last): continue
                q = comp(p, P[m])
                if q not in t:
                    t[q] = nf[q] = (s + " " + m).strip()
        fr = nf
    return t

def pure(now, depth=5):
    """S with run(S, current) == START on corners+stars, corners untouched by twists."""
    C = perm_of_state(current_state(now))
    T = inv(C)                     # need pi_C o pi_S = I
    tab = table_to(depth)
    best = None
    for p, s in tab.items():
        q = comp(inv(p), T)
        if q in tab:
            seq = (s + " " + tab[q]).strip()
            if best is None or len(seq.split()) < len(best.split()): best = seq
    return best

def with_twists(now):
    """Shortest turns ignoring corner colours (fix them after with twists)."""
    cur = current_state(now)
    def key(s):
        return (tuple(s[(c, M.faces_of(c)[0])].split()[1].split(".")[0] for c in M.CORNERS),
                tuple(s[(f, f)] for f in M.AXIS.values()))
    goal = key(M.START)
    q = deque([(cur, "")]); seen = {key(cur)}
    while q:
        s, seq = q.popleft()
        if key(s) == goal:
            return seq, s
        for m in moves:
            t = M.run(m, s)
            k = key(t)
            if k not in seen:
                seen.add(k); q.append((t, (seq + " " + m).strip()))

def twists_needed(s):
    out = []
    for c in M.CORNERS:
        n = M.cname(c)
        for k, tw in enumerate(["", n.lower(), n.lower() + "'"]):
            t = M.run(tw, s) if tw else s
            if all(t[(c, f)] == M.START[(c, f)] for f in M.faces_of(c)):
                if tw: out.append(tw)
                break
    return out

if __name__ == "__main__":
    # Boaz, 3 Dec: target U orange, R green, D red, L blue, F yellow, B white (assumed)
    # now: U red, R orange, D yellow, L green, F blue, B white
    colour_home = {"orange": "U", "green": "R", "red": "D", "blue": "L", "yellow": "F", "white": "B"}
    now_colour = {"U": "red", "R": "orange", "D": "yellow", "L": "green", "F": "blue", "B": "white"}
    now = {f: colour_home[c] for f, c in now_colour.items()}
    seq, s = with_twists(now)
    print("turns, then twists:", seq, "| twists:", twists_needed(s))
    print("pure:", pure(now))
