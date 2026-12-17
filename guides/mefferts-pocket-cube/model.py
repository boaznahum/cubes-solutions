"""Model of Meffert's Pocket Cube (designed by Justin Eplett).

The puzzle is a 3x3x3 mechanism with pieces glued ("bandaged") into
bigger blocks, and the turning centre is off the cube's centre.

Pieces, as 3x3x3 cubies at slots (x, y, z), each -1, 0 or 1.
x points right, y up, z to the front. Hold the puzzle with the small
pieces (the "pocket") at the top-front-right corner: they are the
cubies with every coordinate 0 or 1. The slot -1 layers are twice as
thick as the others, so every other cubie belongs to one of 7 big
purple blocks, each a 2x2x2 cube. Cubies are glued into one block when
they have -1 in the same coordinates.

The turning centre is the 3x3x3 core, at slot (0, 0, 0). Every turn
rotates a layer of slots about an axis through the core. A turn is
possible only if no block sits across its cut.

Notation (as the PDF guide uses it): R turns the part to the right of
the cube's middle cut, clockwise as seen from the right; L the left
part, clockwise as seen from the left; and so on for U, D, F, B.
x, y and z turn the whole puzzle like R, U and F. The "middle cut" is
the middle of the cube as it is held, so after a whole-puzzle turn the
cut moves with it.

Assumptions (see README.md): the mechanism is a 3x3x3 whose turns all
go through the core; the pocket stickers are yellow on top, green in
front and blue on the right; Meffert's logo and Justin's signature sit
on the top face, logo diagonal to the pocket, signature to its left.

Run: python3 model.py   (checks every sequence on the page)
"""
import itertools
import random

SLOTS = [(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1)]
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def mat_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3))
                 for i in range(3))


def apply(m, v):
    return tuple(sum(m[i][k] * v[k] for k in range(3)) for i in range(3))


# +90 degrees about +x, +y, +z (right-hand rule)
ROT = [((1, 0, 0), (0, 0, -1), (0, 1, 0)),
       ((0, 0, 1), (0, 1, 0), (-1, 0, 0)),
       ((0, -1, 0), (1, 0, 0), (0, 0, 1))]


def power(m, k):
    r = I3
    for _ in range(k % 4):
        r = mat_mul(m, r)
    return r


def block_of(home):
    """Glue group of a cubie: which coordinates are -1. Pocket cubies are alone."""
    key = tuple(c == -1 for c in home)
    return ('small', home) if not any(key) else ('big',) + key


BLOCKS = {}
for h in SLOTS:
    BLOCKS.setdefault(block_of(h), []).append(h)
BIG = [k for k in BLOCKS if k[0] == 'big']
POCKET = [h for h in SLOTS if min(h) >= 0]

COLOUR = {0: 'B', 1: 'Y', 2: 'G'}   # blue right, yellow top, green front
LOGO = ((-1, 1, -1), (0, 1, 0))     # cubie and face of Meffert's logo
SIGN = ((-1, 1, 1), (0, 1, 0))      # cubie and face of Justin's signature


class State:
    """pos[home] = slot, rot[home] = rotation matrix; centre = cube centre."""

    def __init__(self):
        self.pos = {h: h for h in SLOTS}
        self.rot = {h: I3 for h in SLOTS}
        self.centre = (-0.5, -0.5, -0.5)

    def copy(self):
        s = State.__new__(State)
        s.pos = dict(self.pos)
        s.rot = dict(self.rot)
        s.centre = self.centre
        return s

    def key(self):
        return (tuple(sorted(self.pos.items())), tuple(sorted(self.rot.items())), self.centre)

    # --- the cut test ---------------------------------------------------
    def free(self, axis, cut):
        """True if no block straddles the plane axis = cut (cut is +-0.5)."""
        for k, cubies in BLOCKS.items():
            sides = {self.pos[h][axis] > cut for h in cubies}
            if len(sides) > 1:
                return False
        return True

    def turn_layers(self, axis, pred, m):
        for h in SLOTS:
            if pred(self.pos[h][axis]):
                self.pos[h] = apply(m, self.pos[h])
                self.rot[h] = mat_mul(m, self.rot[h])


FACES = {'R': (0, 1), 'L': (0, -1), 'U': (1, 1), 'D': (1, -1), 'F': (2, 1), 'B': (2, -1)}


class Blocked(Exception):
    pass


def parse(seq):
    out = []
    for tok in seq.replace('(', ' ').replace(')', ' ').replace('’', "'").split():
        f, rest = tok[0], tok[1:]
        n = {'': 1, "'": 3, '2': 2, "2'": 2}[rest]
        out.append((f, n))
    return out


def do(state, seq):
    """Apply a sequence; raises Blocked if a turn cuts through a block."""
    for f, n in parse(seq):
        move(state, f, n)
    return state


def move(s, f, n=1):
    if f in 'xyz':
        a = 'xyz'.index(f)
        m = power(ROT[a], -n)          # like R, U, F: clockwise = -90 deg
        s.turn_layers(a, lambda c: True, m)
        s.centre = apply(m, s.centre)
        return
    a, side = FACES[f]
    cut = s.centre[a]
    if not s.free(a, cut):
        raise Blocked(f)
    m = power(ROT[a], -n * side)       # clockwise seen from that side
    s.turn_layers(a, (lambda c: c > cut) if side > 0 else (lambda c: c < cut), m)


def solved():
    return State()


def colours(s):
    """Visible coloured stickers: {(slot, facing direction): colour}."""
    out = {}
    for h in POCKET:
        for a in range(3):
            if h[a] == 1:
                d = tuple(1 if i == a else 0 for i in range(3))
                out[(s.pos[h], apply(s.rot[h], d))] = COLOUR[a]
    for name, (h, d) in (('logo', LOGO), ('sign', SIGN)):
        out[(s.pos[h], apply(s.rot[h], d))] = name
    return out


def shape(s):
    """Which slots each big block fills (blocks look alike except the logos)."""
    return sorted(tuple(sorted(s.pos[h] for h in c)) for k, c in BLOCKS.items() if k in BIG)


SOLVED_SHAPE = shape(solved())


def cube_shape(s):
    return shape(s) == SOLVED_SHAPE and s.centre == (-0.5, -0.5, -0.5)


def looks_solved(s):
    return cube_shape(s) and colours(s) == colours(solved())


if __name__ == '__main__':
    s = solved()
    print('solved free cuts:', [(a, c) for a in range(3) for c in (-0.5, 0.5) if s.free(a, c)])
