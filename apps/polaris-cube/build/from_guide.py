"""Everything the app takes from the guide and the clips, written into two files of the app. Nothing in them is typed by hand.

    python3 from_guide.py            # writes ../src/guide.js: pieces, outlines, colours, views, sequences, texts (needs numpy)
    python3 from_guide.py --shape    # also ../src/shape.js: the three kinds of pieces as real3d.py makes them (needs bpy)
    python3 from_guide.py --check    # writes nothing; stops if one of the two files isn't up to date

Read from: guides/polaris-cube/model.py and render.py, tools/polaris-cube/real3d.py, tools/polaris-cube/video/moves.py.
Each file is read from the branch it is made on (BRANCH, git fetch it first), and from this checkout when that branch is gone. Every sequence is checked against
model.py by moves.py's own check(), and must be one that model.py proves.
"""
import base64
import hashlib
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(HERE, "..", "src")
GUIDE, VIDEO = "origin/claude/role-polaris-guide", "origin/claude/role-polaris-video"
BRANCH = {"guides/polaris-cube/model.py": GUIDE, "guides/polaris-cube/render.py": GUIDE,
          "tools/polaris-cube/real3d.py": GUIDE, "tools/polaris-cube/video/moves.py": VIDEO}
SEQUENCES = {"stars": "Star algorithm", "elevator": "Elevator"}      # the clips that the app plays


def sources():
    """The four files side by side in a temporary folder, as in the repository."""
    top = tempfile.mkdtemp()
    for name, branch in BRANCH.items():
        got = subprocess.run(["git", "show", f"{branch}:{name}"], cwd=ROOT, capture_output=True)
        data = got.stdout if not got.returncode else open(os.path.join(ROOT, name), "rb").read()
        os.makedirs(os.path.dirname(os.path.join(top, name)), exist_ok=True)
        with open(os.path.join(top, name), "wb") as f:
            f.write(data)
    return top


TOP = sources()
sys.path[:0] = [os.path.join(TOP, "tools/polaris-cube/video"), os.path.join(TOP, "tools/polaris-cube"), os.path.join(TOP, "guides/polaris-cube")]
sys.dont_write_bytecode = True
import model  # noqa: E402
import moves  # noqa: E402
import real3d as P  # noqa: E402

FACE = model.FACE
FIRST = {"star": ("star", (0, 0, 1)), "corner": ("corner", (1, 1, 1)), "leaf": ("leaf", (1, 1, 1), (0, 0, 1))}      # the one of each kind that is stored


def called(q):
    """real3d.py's name of a piece -> the app's: star:F, corner:URF, leaf:ULB.L."""
    return q[0] + ":" + (FACE[q[1]] if q[0] == "star" else model.cname(q[1]) + (f".{FACE[q[2]]}" if q[0] == "leaf" else ""))


def rotations():
    """The 24 ways to hold a cube."""
    axes = [np.array(v) for v in model.AXIS.values()]
    return [np.array([a, b, np.cross(a, b)]).T for a in axes for b in axes if a @ b == 0]


def from_first(q):
    """The rotation that takes the stored piece of this kind to piece q."""
    a = FIRST[q[0]]
    return next(r for r in rotations() if all(tuple(int(x) for x in r @ np.array(v)) == tuple(w) for v, w in zip(a[1:], q[1:])))


def number(x):
    x = round(float(x), 6)
    return int(x) if x == int(x) else x


def guide():
    P.check()
    pieces = {}
    for q, faces in P.OUTLINES.items():
        r = from_first(q)
        order = [FACE[tuple(int(x) for x in r @ np.array(model.AXIS[letter]))] for letter, _ in P.OUTLINES[FIRST[q[0]]]]
        assert sorted(order) == sorted(letter for letter, _ in faces), q
        pieces[called(q)] = {"spin": [int(x) for x in r.flatten()], "colours": "".join(order),
                             "middle": [number(x) for x in P.MIDDLE[q]],
                             "faces": {letter: [number(x) for v in pts for x in v] for letter, pts in faces}}
    clips = {}
    for clip, title in SEQUENCES.items():
        moves.check(clip)
        view, steps = moves.CLIPS[clip]
        end = moves.rests(clip)[-1][0]
        assert end == model.STAR_ALG or end in model.LEAF_CHECKS, f"{clip}: {end} is not proved by model.py"
        clips[clip] = {"title": title, "moves": end, "yaw": view[0], "pitch": view[1],
                       "steps": [{"kind": s[0], "what": s[1], "text": s[2]} for s in steps if s[0] not in ("rest", "tour")]}
    data = {"pieces": pieces, "colours": {k: list(v) for k, v in P.COLOUR.items()}, "dark": list(P.DARK), "grey": list(P.GREY),
            "light": {"watts": [P.LIGHT * w for w in (900, 950, 850, P.BELOW)], "sky": P.WORLD}, "clips": clips, "seconds": moves.SECONDS, "pause": moves.PAUSE}
    lines = ",\n".join(f"  {json.dumps(k)}: " + ("{\n" + ",\n".join(f"    {json.dumps(n)}: {json.dumps(p)}" for n, p in v.items()) + "\n  }"
                                                  if k in ("pieces", "clips") else json.dumps(v)) for k, v in data.items())
    return ("// Made by build/from_guide.py from the guide's model.py and real3d.py and the clips' moves.py. Don't change it by hand.\n"
            "// Directions: right, up, front; the solved cube goes from -1 to 1. A matrix is written row by row.\n"
            f"export const GUIDE = {{\n{lines}\n}};\n")


def stamp():
    """Which real3d.py the stored pieces come from."""
    with open(os.path.join(TOP, "tools/polaris-cube/real3d.py"), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]


def shape():
    """One star, one corner and one leaf as real3d.py builds them, with their round edges and all that goes with them (their
    children: the skirts below the stars, the thin plates in the hairlines), and how big the dark ball inside is."""
    import bpy
    made = P.build()
    graph = bpy.context.evaluated_depsgraph_get()
    ball = [o for o in bpy.context.scene.objects if o.type == "MESH" and not o.parent and o not in made.values()]
    assert len(ball) == 1, ball                                 # nothing else in the picture that the app doesn't know
    beside = lambda o: 0 if o.parent is made[FIRST["leaf"]] else next(k for k in range(3) if np.allclose(P.spin((1, 1, 1), 120 * k) @ (0, 0, 1), model.AXIS[o["leaf"]]))      # noqa: E731   the leaf at this strip, counted from the stored one anticlockwise round the corner
    out = {}
    for kind, q in FIRST.items():
        seen, points, index = {}, [], []
        paint = [m.name for m in made[q].data.materials]
        for o in [made[q], *made[q].children_recursive]:
            mesh = o.evaluated_get(graph).to_mesh()
            mesh.calc_loop_triangles()
            part = [paint.index(m.name.removesuffix(" dark")) + (3 + 3 * beside(o) if m.name.endswith(" dark") else 0) if m else None for m in o.data.materials]      # a child has one of the colours of its piece, or its dark shade; a cut leaves an empty place in the list, which no triangle may use
            for t in mesh.loop_triangles:
                for loop, v in zip(t.loops, t.vertices):
                    p, n = mesh.vertices[v].co, mesh.corner_normals[loop].vector
                    key = (*(round(x * 32000) for x in (p[0], p[2], -p[1])), part[t.material_index], *(round(x * 127) for x in (n[0], n[2], -n[1])))
                    if key not in seen:
                        seen[key] = len(points)
                        points.append(key)
                    index.append(seen[key])
        assert len(points) < 65536
        a = np.array(points)
        data = np.zeros(len(points), np.dtype([("at", "<i2", 4), ("normal", "i1", 4)]))
        data["at"], data["normal"][:, :3] = a[:, :4], a[:, 4:]
        code = lambda x: base64.b64encode(x.tobytes()).decode()  # noqa: E731
        out[kind] = f"  {kind}: {{\n    points: '{code(data)}',\n    triangles: '{code(np.array(index, '<u2'))}',\n  }},\n"
        print(f"{kind}: {len(points)} points, {len(index) // 3} triangles")
    return (f"// Made by build/from_guide.py --shape from the guide's real3d.py ({stamp()}). Don't change it by hand.\n"
            "// A point: four whole numbers of 2 bytes (right, up, front, each 32000 for 1; number of the coloured face; 3 and more: a dark strip in a hairline, 3 + 3 x its number of the leaf + the coloured face), then its normal, 4 of 1 byte (127 for 1). inside: how big the dark ball is.\n"
            f"export const SHAPE = {{\n{''.join(out.values())}  inside: {number(ball[0].dimensions[0] / 2)},\n}};\n")


def main():
    text, path, solid = guide(), os.path.join(SRC, "guide.js"), os.path.join(SRC, "shape.js")
    if "--check" in sys.argv:
        assert open(path).read() == text, "src/guide.js is old: python3 build/from_guide.py"
        assert stamp() in open(solid).readline(), "src/shape.js is old: python3 build/from_guide.py --shape"
        print("src/guide.js and src/shape.js are up to date")
        return
    with open(path, "w") as f:
        f.write(text)
    if "--shape" in sys.argv:
        made = shape()                                          # takes a while: the old file stays until the new one is whole
        with open(solid, "w") as f:
            f.write(made)


if __name__ == "__main__":
    main()
