"""Everything the app takes from the guide and the clips, written into two files of the app. Nothing in them is typed by hand.

    python3 from_guide.py            # writes ../src/guide.js: pieces, outlines, colours, views, sequences, texts (needs numpy)
    python3 from_guide.py --shape    # also ../src/shape.js: the three kinds of pieces as real3d.py makes them (needs bpy)
    python3 from_guide.py --check    # writes nothing; stops if one of the two files isn't up to date

Read from: guides/polaris-cube/index.html (sentences), model.py and render.py, tools/polaris-cube/real3d.py, tools/polaris-cube/video/moves.py.
They are read from this checkout, so the check says the same here and in the workflow: merge the Guide's or the Video's branch first to build from it. Every sequence is checked against
model.py by moves.py's own check(), and must be one that model.py proves.
"""
import base64
import hashlib
import json
import html
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(HERE, "..", "src")
SEQUENCES = {"stars": "Star algorithm", "elevator": "Elevator"}      # the clips that the app plays


# The sentences that the app says in the guide's own words: name: (part of the page, how the sentence begins). A sentence that isn't there any more is an error.
SENTENCES = {
    "nothing": ("corners", "In the cube shape nothing"), "half": ("corners", "First twist every corner"), "can": ("corners", "Now the puzzle can turn"),
    "goal": ("corners", "Goal of this step: all 8 corners"), "goes": ("corners", "The corner you just did is now"),
    "beside": ("corners", "The place beside it, Down"), "four": ("corners", "The other 4 corners are in"),
    # the lessons (src/lesson.js): the puzzle and how it moves
    "face": ("check", "Look at one face while"), "parts": ("check", "It should have 13 parts: 1 star"), "parts4": ("check", "4 corner pieces"), "parts8": ("check", "8 leaves, the small"),
    "corner": ("turns", "Corner: one of"), "corner3": ("turns", "It shows three"), "star": ("turns", "Star: the piece"), "star6": ("turns", "There are 6"), "leafIs": ("turns", "Leaf: one of"), "leaf3": ("turns", "Each corner has 3 leaves"), "leaf2": ("turns", "A leaf shows two"),
    "solvedStill": ("turns", "The solved cube doesn't"), "halfFirst": ("turns", "Twist every corner half"), "gap": ("turns", "Gap: the space"), "inGap": ("turns", "In the turning position every leaf"), "halfBack": ("turns", "At the end, twist every"),
    "rotation": ("turns", "Rotation corner: the"), "full": ("turns", "Full corner: a corner"), "fullHalf": ("turns", "It is half the"), "turn": ("turns", "A turn goes around one"), "click": ("turns", "One click is a third"),
    "turns": ("turns", "Turns (the full corner): the"), "stays": ("turns", "Stays: the far"), "cut": ("turns", "Look where the cut"), "leafGoes": ("turns", "So the corner stays, but"), "built": ("turns", "The leaves step is"),
    "twist": ("turns", "In the turning position a corner also"), "twistIs": ("turns", "That is a twist"), "twistCut": ("turns", "The cut is only"), "nextGap": ("turns", "Each leaf goes to the gap of the next star. 3 clicks"), "story": ("story", "First the corners, then"),
    # Step 2: on a solved cube, and the wrong corner
    "demoHold": ("stars", "Hold the solved cube with"), "demoOpen": ("stars", "Twist all 8 corners"), "demoClose": ("stars", "Twist the corners back"), "demoThree": ("stars", "Three stars moved round"), "demoLeaves": ("stars", "Some leaves changed place"), "demoBack": ("stars", "To put the stars back"),
    "placesNot": ("stars", "L and R are places"), "placesAre": ("stars", "They are always the two corners"), "placesLook": ("stars", "The piece sitting there"), "ddUu": ("stars", "Down, down, up, up. R' and L bring"), "firstUp": ("stars", "The corner that you turned first"),
    "after4": ("stars", "Check after each four moves. The front"), "after4sides": ("stars", "So have the left"), "after4corners": ("stars", "All 8 corners are back"), "after4top": ("stars", "The four top ones"), "slips": ("stars", "Two slips do no"), "slipLeft": ("stars", "Starting with L ("), "slipUndo": ("stars", "Undoing in the wrong"),
}
STEPS = {"check": "turns", "turns": "story", "story": "corners", "corners": "stars", "stars": "leaves", "leaves": "sources"}      # the parts of the guide, and the one after each


sys.path[:0] = [os.path.join(ROOT, "tools/polaris-cube/video"), os.path.join(ROOT, "tools/polaris-cube"), os.path.join(ROOT, "guides/polaris-cube")]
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


def words():
    """The words of these parts as they stand on the page, without the pictures."""
    with open(os.path.join(ROOT, "guides/polaris-cube/index.html"), encoding="utf-8") as f:
        page = f.read()
    out = {}
    for name, after in STEPS.items():
        part = page[page.index(f'<h2 id="{name}">'):page.index(f'<h2 id="{after}">')]
        part = re.sub(r'<figure.*?</figure>|<p class="back">.*?</p>', " ", part, flags=re.S)
        out[name] = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</(p|li|h\d|td)>", " ", part)))).strip()
    return out


def sentences(text):
    out = {}
    for name, (part, begins) in SENTENCES.items():
        found = re.findall(re.escape(begins) + r"[^.]*\.", text[part])
        assert len(found) == 1, f"{len(found)} sentences in the guide's part '{part}' begin with: {begins}"
        out[name] = found[0]
    return out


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
    text = words()
    data = {"pieces": pieces, "colours": {k: list(v) for k, v in P.COLOUR.items()}, "dark": list(P.DARK), "grey": list(P.GREY),
            "view": {"yaw": P.VIEW[0], "pitch": P.VIEW[1]}, "light": {"watts": [P.LIGHT * w for w in (900, 950, 850, P.BELOW)], "sky": P.WORLD}, "clips": clips, "seconds": moves.SECONDS, "pause": moves.PAUSE,
            "says": sentences(text), "words": {k: hashlib.sha256(v.encode()).hexdigest()[:12] for k, v in text.items()}}
    lines = ",\n".join(f"  {json.dumps(k)}: " + ("{\n" + ",\n".join(f"    {json.dumps(n)}: {json.dumps(p)}" for n, p in v.items()) + "\n  }"
                                                  if k in ("pieces", "clips", "says") else json.dumps(v)) for k, v in data.items())
    return ("// Made by build/from_guide.py from the guide's model.py and real3d.py and the clips' moves.py. Don't change it by hand.\n"
            "// Directions: right, up, front; the solved cube goes from -1 to 1. A matrix is written row by row.\n"
            f"export const GUIDE = {{\n{lines}\n}};\n")


def stamp():
    """Which real3d.py the stored pieces come from."""
    with open(os.path.join(ROOT, "tools/polaris-cube/real3d.py"), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]


def shape():
    """One star, one corner and one leaf as real3d.py builds them, with their round edges and all that goes with them (their
    children: the skirts below the stars, the thin plates in the hairlines), and how big the dark ball inside is."""
    import bpy  # noqa: I001   (first: bmesh comes with it)
    import bmesh
    made = P.build()
    for o in [made[q] for q in FIRST.values()]:                 # points that lie on each other: the rounding of the lips breaks on them (points that are no numbers)
        b = bmesh.new()
        b.from_mesh(o.data)
        bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5)
        b.to_mesh(o.data)
        b.free()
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


def known(text):
    """The marks of the guide's words in a guide.js."""
    m = re.search(r'^  "words": (\{.*\})', text, re.M)
    return json.loads(m[1]) if m else {}


def main():
    text, path, solid = guide(), os.path.join(SRC, "guide.js"), os.path.join(SRC, "shape.js")
    if "--check" in sys.argv:
        new, old = known(text), known(open(path).read())
        for k in new:
            assert new[k] == old.get(k), f"The guide has other words now in '{k}'. Read them, and src/engine.js and src/say.js: do they still say the same? Then python3 build/from_guide.py"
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
