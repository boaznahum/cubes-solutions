"""Step 2: the one way three loose tiles can lie (and its mirror) in which no picture of the list "S- W- L L2+ W2+ U S2 Y L2"
fits (found by step2_one_loop.py CACHE ends, LOOSE=3): what does fit there with the slot conditions left out, and what
blocks the pictures that would? Then the ways out: each picture's moves done there anyway (a free slot in front or not), if no
turn is blocked and yellow stays: tiles up after them, and the pictures of the list that fit next.
    python3 tools/bandaged-5x5/step2_hole.py CACHE.json          Design tool; run from anywhere."""
import os
import sys

sys.argv = [sys.argv[0], os.path.abspath(sys.argv[1]), "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_one_loop as L  # noqa: E402
import step2_photo_cube as P  # noqa: E402
F, M, T, R = L.F, L.M, L.T, L.R
HOLES = [["B45 B44", "D52 D42", "L52 L42"], ["B54 B44", "D41 D42", "L41 L42"]]
if __name__ == "__main__":
    for side, low in zip("RL", HOLES):
        up = [R.grid(tuple(t)) for n, t in L.SLOT.items() if n not in {(f, side) for f in "BFR"}]
        st = P.build([f"{x} {c}" for x, c in zip(up + low, ["blue", "blue", "green", "green", "red", "red", "orange", "orange"])])
        print("\nloose:", low, "free: right-hand" if side == "R" else "free: left-hand", "slots of B F R")
        print(" fits, any slot condition:", [(n, mv, L.ups(M.run(mv, s)) - L.ups(st)) for n, s, mv in L.fits(st)])
        for y, _ in F.HOLDS:
            for d in ("", "Dw", "Dw2", "Dw'"):
                s = M.run(f"{y} {d}".strip(), st) if y or d else st
                lie = L.spots(s)
                for n, v in F.PLACES.items():
                    for k, (see, mv) in enumerate(v):
                        if T.holds(s, see) and lie & set(R.RED[n, k]):
                            print(f"   [{y or '-'} {d or '-'}] {n}{'RL'[k]} {mv}: red filled at", [R.grid(x) for x in lie & set(R.RED[n, k])])
        out = {}
        for y, back in F.HOLDS:
            for d in ("", "Dw", "Dw2", "Dw'"):
                s = M.run(f"{y} {d}".strip(), st) if y or d else st
                for n, v in F.PLACES.items():
                    for k, (see, mv) in enumerate(v):
                        if not M.legal(mv, s, M.BARS):
                            continue
                        e = M.run(mv, s)
                        slot = tuple(L.SLOT[tuple(see[0].split()[1:])]) in L.spots(s)
                        nxt = sorted({x[0] for x in L.fits(e)})
                        if any(T.yellow_ok(M.run(h, e) if h else e) for h, _ in F.HOLDS) and L.shape(e) != L.shape(st):
                            out.setdefault((n, "slot occupied" if slot else "slot free"), []).append((L.ups(e) - L.ups(st), f"[{y or '-'} {d or '-'}] {mv}", nxt))
        for key, ways in sorted(out.items()):
            best = max(w[0] for w in ways)
            print(" way out:", key, len(ways), "ways, tiles", sorted({w[0] for w in ways}), "| without a next picture:", sum(not w[2] for w in ways),
                  "| e.g.", next(w for w in ways if w[0] == best))
