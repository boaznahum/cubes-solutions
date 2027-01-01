"""Which signs, true however the cube is held, tell that step 1 is ready? Of the 440 shapes, how many show each sign, or two or three of them?
Colours of centres name the sides: white U, blue F, orange R.   python3 -B tools/bandaged-3x3-tiles/ready_signs.py"""
import itertools
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "guides/bandaged-3x3-tiles"))
import model as M

HOME = M.shape(M.SOLVED)
seen, todo = {HOME: M.SOLVED}, [M.SOLVED]
for st in todo:
    for f in M.free(st):
        for q in ("", "2", "'"):
            new = M.move(st, f + q)
            if M.shape(new) not in seen:
                seen[M.shape(new)] = new
                todo.append(new)


def small(st, f):
    """How many small tiles lie on this side: a place there with no neighbour of the same block on this side."""
    n = M.NORMAL[f]
    count = 0
    for block in M.BLOCKS:
        on = [p for p in M.block_places(st, block) if sum(a * b for a, b in zip(p, n)) == 1]
        count += len(on) == 1
    return count


def signs(st):
    corner = M.block_places(st, "single")[0]
    at = {f for f in "UDFBLR" if sum(a * b for a, b in zip(corner, M.NORMAL[f])) == 1}
    arm = {f: M.points_at(st, f) for f in "UFRB"}
    out = {"corner between white, blue, orange": at == set("UFR"), "three sides move": len(M.free(st)) == 3, "white, blue and orange move": set(M.free(st)) >= set("UFR")}
    for f in "UFRB":
        out[f"{M.COLOUR[f]} arm to {M.COLOUR[M.points_at(M.SOLVED, f)]}"] = arm[f] == M.points_at(M.SOLVED, f)
        out[f"{small(M.SOLVED, f)} small on {M.COLOUR[f]}"] = small(st, f) == small(M.SOLVED, f)
    out["corner in its place, colours right"] = at == set("UFR") and M.shape(st)[2] == HOME[2]
    out["no arm of the three points at the corner"] = all(arm[f] not in at for f in "UFR")
    return out


if __name__ == "__main__":
    assert len(seen) == 440
    table = {s: signs(st) for s, st in seen.items()}
    names = [n for n in table[HOME] if table[HOME][n]]
    print("not true on the solved cube:", [n for n in table[HOME] if not table[HOME][n]])
    for k in (1, 2, 3):
        rows = sorted((sum(all(t[n] for n in c) for t in table.values()), c) for c in itertools.combinations(names, k))
        print(f"\n{k} sign(s): shapes that show it (1 = only ready)")
        for n, c in rows[:14]:
            print(f"  {n:4}  " + " + ".join(c))
