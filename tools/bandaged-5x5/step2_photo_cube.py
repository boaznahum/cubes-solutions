"""Boaz's cube from his photos (2026-12-21, dry run of step 2): build a model state from where
the long edge tiles are (the frame and centres home, as after step 1; the other small pieces
don't block anything and are put anywhere), then list what the page offers on it:
every step 2 picture whose condition holds, whether a tile blocks it, and what it does.
Cells are written as on the page: face, row (1 = top; on U row 5 = front edge; on D row 1 =
front edge), column (1 = left as you look at that face with yellow up; on U and D, left = left).
Usage: python3 step2_photo_cube.py   (the cube is in TILES below; PHOTOS=2 or 3 for the later photos)
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")); sys.path.insert(0, ".")
sys.argv = sys.argv[:1]
import solve_test as T, model as M

# Boaz's photos, 2026-12-21 19:13-19:19, yellow on top, blue in front.
TILES = [
    "R12 R22 red",      # right face, place left of centre, upright
    "R14 R24 blue",     # right face, place right of centre, upright
    "B12 B22 blue",     # back, place left of centre (behind front-right), upright
    "B14 B24 red",      # back, place right of centre (behind front-left), upright
    "L14 L24 green",    # left face, place right of centre, upright
    "F42 F52 orange",   # front, standing in the bottom two rows, left of centre
    "D24 D25 orange",   # bottom, flat on white along the right edge, near the front
    "U44 U54 green",    # top, flat on yellow in the front-right place's column, end at the front edge
]
# Boaz's second set of photos, 2026-12-21 evening (after trying the one-list preview; he gave up there).
TILES_2 = [
    "L14 L24 green",    # left face, place right of centre, upright
    "B12 B22 blue",     # back, both places full
    "B14 B24 red",
    "R12 R22 red",      # right face, both places full
    "R14 R24 blue",
    "R44 R54 green",    # right face, standing in the bottom two rows, right of centre (near the back)
    "F12 F22 orange",   # front, place left of centre, upright; front-right place empty
    "D14 D24 orange",   # bottom, flat on white under the front-right place, end at the front edge
]
# Boaz's photo, 2026-12-22, green in front (so orange right): two tiles not in place, the other 6 up.
# Only the places matter here; colours of the tiles not in the photo are guesses.
TILES_3 = [
    "F12 F22 green",
    "R14 R24 red",
    "B12 B22 blue", "B14 B24 blue",
    "L12 L22 red", "L14 L24 orange",
    "F44 F54 orange",   # front, standing right under the empty front-right place
    "U44 U45 blue",     # top, flat on yellow, end at the right edge, over the right face's empty left place
]
COLOUR_FACE = {"blue": "F", "green": "B", "red": "R", "orange": "L"}   # the page's colour scheme


def apply(R, v):
    return tuple(sum(R[i][k] * v[k] for k in range(3)) for i in range(3))


def pos(cell):
    return M.grid_sticker(cell[0], int(cell[1]), int(cell[2]))[0]


def build(tiles):
    target = {}                          # home position -> (new position, rotation)
    free = list(M.EDGE_TILES)
    for t in tiles:
        c1, c2, col = t.split()
        a, b = pos(c1), pos(c2)
        w, x = (a, b) if M.kind(a) == "wing" else (b, a)
        for p, q in sorted(free, key=lambda pq: M.tile_place(pq[0])[0] != COLOUR_FACE[col]):
            Rs = [R for R in M.ROTATIONS if apply(R, p) == w and apply(R, q) == x]
            if Rs:
                target[p], target[q] = (w, Rs[0]), (x, Rs[0])
                free.remove((p, q))
                break
        else:
            raise ValueError(f"no tile can lie at {t} (left stays left)")
        if M.tile_place(p)[0] != COLOUR_FACE[col]:
            print(f"note: no {col} tile fits {c1} {c2} (left stays left); another colour used")
    taken = {v[0] for v in target.values()}
    vacated = [h for h in target if h not in taken]
    for h in [h for h in M.PIECE_ST if h in taken and h not in target]:
        v = next(v for v in vacated if M.kind(v) == M.kind(h))
        vacated.remove(v)
        target[h] = (v, next(R for R in M.ROTATIONS if apply(R, h) == v))
    st = list(M.SOLVED)
    for h, (to, R) in target.items():
        for s in M.PIECE_ST[h]:
            st[M.SIDX[(to, apply(R, M.STICKERS[s][1]))]] = s
    assert sorted(st) == list(range(len(st)))
    return tuple(st)


def show(st):
    up = sorted(v for v in M.tile_places(st).values() if v)
    print("tiles up:", len(up), up, "  empty places:", sorted(M.step2_empties(st)))


if __name__ == "__main__":
    st = build({"2": TILES_2, "3": TILES_3}.get(os.environ.get("PHOTOS"), TILES))
    assert T.yellow_ok(st)
    show(st)
    n0 = len([v for v in M.tile_places(st).values() if v])
    print("\nThe page's step 2 pictures whose condition holds (hold + set-up, moves):")
    for cid, seq in sorted(set(T.candidates(st, "2"))):
        if not M.legal(seq, st, M.BARS):
            print(f"  {cid:24} {seq:32} BLOCKED"); continue
        a = M.run(seq, st)
        n = len([v for v in M.tile_places(a).values() if v])
        print(f"  {cid:24} {seq:32} tiles up {n0} -> {n}{'' if T.yellow_ok(a) else '  breaks yellow!'}")
    r = T.Run(st)
    orig = r.play
    def play(seq, step, ids=None, trailing=()):
        before = len([v for v in M.tile_places(r.st).values() if v])
        orig(seq, step, ids, trailing)
        after = len([v for v in M.tile_places(r.st).values() if v])
        print(f"  plays {ids}: {seq}   (tiles up {before} -> {after})")
    r.play = play
    print("\nThe page-only solver on this cube:")
    try:
        T.step2(r); print("\nthe page-only solver finishes step 2")
    except T.Stuck as e:
        print("\nthe page-only solver is stuck:", e)
