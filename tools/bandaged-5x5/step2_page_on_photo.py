"""The page of step2_human_page.py followed on Boaz's stuck cube of 2026-12-22 (step2_photo_case.TILES): for each free slot
the case (its opposite free or occupied), which pictures fit after which Dw, and whether their moves go; then the first that
goes is played, until all 8 are up. For every guess of which unseen tile is red or blue the places are the same.
    python3 tools/bandaged-5x5/step2_page_on_photo.py
Design tool; run from anywhere."""
import os
import sys

sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_five_places as F  # noqa: E402  (chdirs to the guide folder)
import step2_photo_cube as P  # noqa: E402
M, T = F.M, F.T
TILES = ["B12 B22 green", "B44 B54 orange", "L14 L24 orange", "F14 F24 red", "F12 F22 blue", "R12 R22 red", "R14 R24 green",
         "U21 U22 blue"]
NAME = {"F": "blue", "R": "red", "B": "green", "L": "orange"}
HOLD = {"F": "", "R": "y", "B": "y2", "L": "y'"}          # which turn brings that face to the front
CASES = {True: ((5, "W2"), (7, "S2")), False: ((1, "S"), (2, "W"))}

st = P.build(TILES)
while T.down(st):
    full = {v for v in M.tile_places(st).values() if v}
    print(f"\n{len(full)} tiles up")
    go = None
    for f in "BLFR":
        for c in "RL":
            if (f, c) in full:
                continue
            opp = ({"F": "B", "B": "F", "L": "R", "R": "L"}[f], "L" if c == "R" else "R")
            free = opp not in full
            print(f" {NAME[f]} in front, the {'right' if c == 'R' else 'left'} slot is free; its opposite (on {NAME[opp[0]]}) is "
                  f"{'free: both are free' if free else 'occupied'}")
            for num, n in CASES[free]:
                for d in ("", "Dw", "Dw2", "Dw'"):
                    s = M.run(f"{HOLD[f]} {d}".strip(), st) if HOLD[f] or d else st
                    see, mv = F.PLACES[n]["RL".index(c)]
                    if T.holds(s, see):
                        ok = M.legal(mv, s, M.BARS)
                        print(f"   Picture {num} fits after {d or 'no turn'}: {mv} {'goes' if ok else 'is BLOCKED'}")
                        if ok and not go:
                            go = (num, NAME[f], d, mv, M.run(mv, s), HOLD[f])
    assert go, "none of Pictures 1, 2, 5, 7 goes"
    st = M.run({"": "", "y": "y'", "y'": "y", "y2": "y2"}[go[5]], go[4]) if go[5] else go[4]
    assert T.yellow_ok(st)
    print(f" -> {go[1]} in front, {go[2] or 'no turn'}, Picture {go[0]}: {go[3]}")
print("\nall 8 up, yellow kept")
