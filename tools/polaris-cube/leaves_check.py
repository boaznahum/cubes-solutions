"""Check the model against Boaz's photos of his own star algorithm, leaves included.

His algorithm (hold: target face on top, the star to bring up at the back):
    Right down, Left down, Right up, Left up,
    turn the whole cube half way round (top stays on top), and the same 4 again.
In the model:  URF' ULF URF ULF'  ULB' URB ULB URB'

Run 1 started from the solved cube, held orange on top, yellow in front.
Run 2 started from the result of run 1, held orange on top, white in front.
OBS1 / OBS2 are the triangles read from his photos (tools/polaris-cube/photos):
(face, the corner's other two colours, the edge the triangle touches, colour seen).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "polaris-cube"))
from model import *

COL = {"U": "orange", "F": "yellow", "B": "white", "D": "red", "R": "green", "L": "blue"}
C2F = {v: k for k, v in COL.items()}
ALG = "URF' ULF URF ULF' ULB' URB ULB URB'"      # yellow in front
ALG2 = "ULB' URB ULB URB' URF' ULF URF ULF'"     # the same after turning the cube half way round


def nxt(c, f):
    return rot(c, f)                 # next face clockwise round corner c


def prv(c, f):
    return rot(c, rot(c, f))


def parse(piece):
    cn, fn = piece.split()[1].split(".")
    return corner(cn), AXIS[fn]


def tri(s, f, c):
    """Cube shape: the two triangles on face f at corner c -> {colour of the edge's other face: triangle colour}.

    The model's turning position is the cube with every corner twisted half a click
    anticlockwise. So the leaf in gap (c, f) shows f and the next face round c, and
    twisting back puts it on the edge between f and that next face.
    """
    pc, pf = parse(s[("leaf", c, f)])
    qc, qf = parse(s[("leaf", c, prv(c, f))])
    return {COL[FACE[nxt(c, f)]]: COL[FACE[pf]], COL[FACE[prv(c, f)]]: COL[FACE[nxt(qc, qf)]]}


def score(s, obs):
    ok = 0
    for f, x, y, e, col in obs:
        c = add(AXIS[C2F[f]], AXIS[C2F[x]], AXIS[C2F[y]])
        ok += tri(s, AXIS[C2F[f]], c)[e] == col
    return ok


OBS1 = [  # after run 1: the yellow, orange and white faces, all 8 triangles each
    ("yellow", "orange", "blue", "orange", "blue"), ("yellow", "orange", "blue", "blue", "orange"),
    ("yellow", "orange", "green", "orange", "orange"), ("yellow", "orange", "green", "green", "yellow"),
    ("yellow", "red", "green", "green", "orange"), ("yellow", "red", "green", "red", "yellow"),
    ("yellow", "red", "blue", "red", "orange"), ("yellow", "red", "blue", "blue", "yellow"),
    ("orange", "yellow", "green", "yellow", "green"), ("orange", "yellow", "green", "green", "white"),
    ("orange", "yellow", "blue", "yellow", "white"), ("orange", "yellow", "blue", "blue", "orange"),
    ("orange", "white", "blue", "blue", "white"), ("orange", "white", "blue", "white", "orange"),
    ("orange", "white", "green", "white", "white"), ("orange", "white", "green", "green", "orange"),
    ("white", "orange", "green", "orange", "green"), ("white", "orange", "green", "green", "yellow"),
    ("white", "orange", "blue", "orange", "yellow"), ("white", "orange", "blue", "blue", "white"),
    ("white", "red", "blue", "blue", "yellow"), ("white", "red", "blue", "red", "white"),
    ("white", "red", "green", "red", "yellow"), ("white", "red", "green", "green", "white"),
]
OBS2 = [  # after run 2: the orange face (8) and the yellow face (7, one is under his thumb)
    ("orange", "white", "blue", "white", "red"), ("orange", "white", "blue", "blue", "green"),
    ("orange", "white", "green", "white", "white"), ("orange", "white", "green", "green", "yellow"),
    ("orange", "yellow", "green", "green", "white"), ("orange", "yellow", "green", "yellow", "blue"),
    ("orange", "yellow", "blue", "yellow", "orange"), ("orange", "yellow", "blue", "blue", "orange"),
    ("yellow", "orange", "blue", "orange", "white"), ("yellow", "orange", "blue", "blue", "white"),
    ("yellow", "orange", "green", "orange", "orange"), ("yellow", "orange", "green", "green", "orange"),
    ("yellow", "red", "green", "green", "orange"), ("yellow", "red", "green", "red", "green"),
    ("yellow", "red", "blue", "blue", "yellow"),
]

if __name__ == "__main__":
    s1 = run(ALG)
    stars = {COL[FACE[p[0]]]: COL[s1[p].split()[1]] for p in s1 if p[0] != "leaf" and p[0] == p[1] and s1[p] != START[p]}
    print("run 1: face <- star:", stars, " corners moved:", kinds(moved(s1))[0])
    assert stars == {"orange": "white", "yellow": "orange", "white": "yellow"} and kinds(moved(s1))[0] == 0
    assert score(s1, OBS1) == len(OBS1)
    print(f"run 1: {score(s1, OBS1)} of {len(OBS1)} triangles match the photos")

    # Run 2 as the model first had it: every corner twisted the same way as in run 1.
    plain = run(ALG2, s1)
    assert kinds({p for p in moved(plain) if p[0] != "leaf"}) == (0, 0, 0)
    print(f"run 2, same twists as run 1: stars and corners solved, {score(plain, OBS2)} of {len(OBS2)} triangles match")
    # What the photo shows: going into the turning position the second time, the corners on the
    # green side (URF, URB, DRF) were twisted the other way. Same as one click clockwise more
    # on each of them before the turns, and one click back after.
    s2 = run("urf' urb' drf'", run(ALG2, run("urf urb drf", s1)))
    assert kinds({p for p in moved(s2) if p[0] != "leaf"}) == (0, 0, 0)
    assert score(s2, OBS2) == len(OBS2)
    print(f"run 2, URF URB DRF twisted the other way: stars and corners solved, {score(s2, OBS2)} of {len(OBS2)} triangles match")
