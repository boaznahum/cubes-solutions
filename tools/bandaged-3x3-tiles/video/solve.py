"""Finds the one solve that runs through all the films, by the page's own rules, and writes solve.txt.

    python3 solve.py            # prints the best few
    python3 solve.py --write    # writes the best one

Wanted: every sub-step has something to do, nothing needs a special case (those are shown on other cubes in the films of the steps),
and the whole is short. Step 1 as on the page: 1.1 to 1.3 each with the fewest turns that spoil nothing, 1.4 the page's sequence.
Steps 2 and 3: layer_way() of the guide's model.py. The scramble is the solve backwards from the solved cube.
"""
import itertools
import os
import sys

import cube as C

M = C.M
MORE = {"1.1": "UFRB", "1.2": "FRB", "1.3": "RB"}      # the faces that may turn
POINTS = {"1.1": "U", "1.2": "UF", "1.3": "UFR"}       # the centres that are right afterwards


def right(st, faces):
    return all(M.points_at(st, f) == M.points_at(M.SOLVED, f) for f in faces)


def fewest(st, part):
    """The shortest turns of this part, or None."""
    line, seen = [(st, [])], {M.shape(st)}
    for x, ms in line:
        if right(x, POINTS[part]):
            return ms
        for f in M.free(x):
            if f in MORE[part] and (not ms or ms[-1][0] != f):
                for mv in (f, f + "'", f + "2"):
                    new = M.move(x, mv)
                    if M.shape(new) not in seen:
                        seen.add(M.shape(new))
                        line.append((new, ms + [mv]))
    return None


def step1(st):
    out = {}
    for part in MORE:
        ms = fewest(st, part)
        if not ms:                         # nothing to do, or one of the page's special cubes
            return None
        st, out[part] = M.run(" ".join(ms), st), " ".join(ms)
    out["1.4"] = next((q for q in M.PARTS["last"] if M.shape(M.part_start(q)) == M.shape(st)), None)
    if not out["1.4"]:
        return None
    ends = [q.split() for q in out.values()]
    return out if all(a[-1][0] != b[0][0] for a, b in zip(ends, ends[1:])) else None      # never the same face twice running: it would look like one turn


def steps23(lies):
    """The sequences of each sub-step; None if one has nothing to do or the corner isn't in the loop."""
    names = M.layer_way(lies)
    if "straight" in names or any(names.count(n) != 1 for n in ("back", "front", "swap")):
        return None
    a, b, c = (names.index(n) for n in ("back", "front", "swap"))
    mid = names[b + 1:c]
    k = mid.count("loop")
    parts = {"2.1": names[:a + 1], "2.2": names[a + 1:b + 1], "2.3": mid[:k], "2.4": mid[k:] + ["swap"], "3": names[c + 1:]}
    return parts if min(map(len, parts.values())) and min(len(parts[x]) for x in ("2.1", "2.2", "2.4")) > 1 else None


def main():
    shapes = [x for x in (step1(st) for st in M.shape_graph()[1]) if x]
    shapes.sort(key=lambda x: (sum(len(q.split()) for q in x.values()), list(x.values())))
    ways = []
    for perm in itertools.permutations(M.PAIRS):
        if sum(a > b for a, b in itertools.combinations(perm, 2)) % 2 == 0:
            p = steps23(dict(zip(M.PAIRS, perm)))
            if p:
                ways.append(p)
    count = lambda p: sum(len(M.LAYER[n].split()) for v in p.values() for n in v)  # noqa: E731
    ways.sort(key=lambda p: (count(p), str(p)))
    print(f"{len(shapes)} ways for step 1, {len(ways)} for steps 2 and 3, both without a special case")
    for x in shapes[:6]:
        print("  ", x)
    for p in ways[:6]:
        print("  ", count(p), p)
    solve = {**shapes[0], "hold": "c", **{k: " ".join(M.LAYER[n] for n in v) for k, v in ways[0].items()}}
    solve = {"start": "c " + " ".join(m[0] + {"": "'", "'": "", "2": "2"}[m[1:]] for m in reversed(" ".join(solve.values()).split())), **solve}
    st = C.START
    for k, v in solve.items():
        st = C.run(v, st)
        print(f"{k:5} {len(v.split()):3}  {v}")
    assert st == C.run("c"), "not solved"
    if "--write" in sys.argv:
        with open(os.path.join(C.HERE, "solve.txt"), "w", encoding="utf-8") as f:
            f.write("# The solve of all films, by the page's rules: python3 solve.py --write. start: the scramble, from the solved cube; c: the new hold.\n"
                    + "".join(f"{k} {v}\n" for k, v in solve.items()))


if __name__ == "__main__":
    main()
