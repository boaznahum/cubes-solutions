"""Boaz's stuck cube of 2026-12-22, drawn exactly like a step 2 list picture (same view, same outlines), to lay next to
the page's own picture: does it fit, and does a tile fill a red outline? Realistic, through real3d_guide.py.
    VENV/bin/python tools/bandaged-5x5/step2_preview_case.py OUTDIR [plain]     # OUTDIR/img/case-2.svg ... (plain: no Blender)
Pictures drawn: the ones he meets in turn (2, 7, 1, 6), each on his cube as it is then, held as the picture asks.
Only one: add its number, e.g. OUTDIR 2. Design tool; run from anywhere."""
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, REST = os.path.abspath(sys.argv[1]), sys.argv[2:]
sys.argv = sys.argv[:1]
sys.path.insert(0, HERE)
import step2_photo_cube as P  # noqa: E402  (chdirs to the guide folder)
import figures as G  # noqa: E402
M = P.M

green = M.run("y2", P.build(["B12 B22 green", "B44 B54 orange", "L14 L24 orange", "F14 F24 red", "F12 F22 blue",
                             "R12 R22 red", "R14 R24 green", "U21 U22 blue"]))      # as in his photo
STEPS = [("2", "s2-yellow-R", "y'", "r'", "y"), ("7", "s2-unblock-stand-R", "", "Fw d' Fw'", ""),
         ("1", "s2-flat-R", "Dw", "Fw d Fw'", ""), ("6", "s2-unblock-lying-L", "", "Lw' f Lw", "")]
CUBES, st = {}, green
for num, cid, hold, moves, back in STEPS:
    st = M.run(hold, st) if hold else st
    assert M.legal(moves, st, M.BARS), num
    CUBES[cid] = (num, moves, st)
    st = M.run(moves, st)
    st = M.run(back, st) if back else st
WANT = [r for r in REST if r != "plain"] or [s[0] for s in STEPS]


def main():
    os.makedirs(G.OUT, exist_ok=True)
    G.YELLOW_LAYER = set(G.YELLOW_LAYER) | {x for t in M.EDGE_TILES for x in t}      # all his long tiles in colour
    G.blocked_marks.__globals__["YELLOW_LAYER"] = G.YELLOW_LAYER
    G._needs_empty.__globals__["_needs_empty"] = G._needs_empty
    save = G.Fig.save
    for cid, (num, moves, cube) in CUBES.items():
        if num not in WANT:
            continue
        M.step2_list_cube = lambda mv, mk, c=cube: c
        G.Fig.save = lambda f, name, n=num: save(f, f"case-{n}.svg")
        G.list_fig(num, cid, moves, None)
    G.Fig.save = save


G.main = main
if "plain" in REST:
    G.OUT = os.path.join(OUT, "img")
    main()
else:
    sys.argv = [os.path.join(HERE, "real3d_guide.py"), "--out", OUT] + [f"case-{n}.svg" for n in WANT]
    runpy.run_path(sys.argv[0], run_name="real3d")
