"""The drawn barrel against the guide's own picture of it (guides/redi-barrel/barrel.py), point by point: which piece is seen there, and
whether it is its flat end, its side or a wall of it. All 16 turns (8 corners, both ways), at 0, 30, 60, 90 and 120 degrees from a solved
barrel, each also once from a mixed one; then whole mixed barrels.   python3 test/turns.py [DIR]      DIR: the pictures too, to look at

Needs numpy and NODE_PATH=$(npm root -g)."""
import concurrent.futures, json, os, pathlib, random, subprocess, sys, tempfile
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "guides/redi-barrel")]
import barrel as B, model as M
from python_solutions import how, name
B.SCALE = 48                                                 # dots for one radius; the grid is 2 * HALF * SCALE wide
VIEW = B.View(0, 32); SIZE = int(2 * B.HALF * B.SCALE)


def mixed(seed):
    rnd = random.Random(seed); st = M.start()
    for _ in range(40): st = M.turn(st, rnd.choice(M.CORNERS), rnd.choice((1, 2)))
    return st


def part_turn(st, a, degrees):                               # clockwise, looking at the corner
    k = np.array(a) / 3 ** .5; t = -np.radians(degrees); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    T = np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
    return {p: T @ np.array(r) if M.app(r, p) == a or M.kind(p) != "corner" and M.dot(a, M.app(r, p)) == 2 else np.array(r, float) for p, r in st.items()}


def truth(job):
    st, a, degrees = job; depth = label = None; groups = {}
    for p, r in part_turn(st, a, degrees).items(): groups.setdefault(tuple(np.round(r, 6).ravel()), []).append(B.ID[p])
    for r, wanted in groups.items():
        d, l = B._march(VIEW, np.array(r).reshape(3, 3), wanted, False)
        if depth is None: depth, label = d, l
        else: near = d < depth; depth = np.where(near, d, depth); label = np.where(near, l, label)
    return [int(v) for v in label.ravel()]


def main():
    jobs, asked = [], []
    for i, a in enumerate(M.CORNERS):
        for way, sign in (("", 1), ("'", -1)):
            for j, (st, degrees) in enumerate([(M.start(), d) for d in (0, 30, 60, 90, 120)] + [(mixed(2 * i + (sign < 0)), 15 + 90 * (i % 2))]):
                jobs.append((st, a, sign * degrees)); asked.append({"how": how(st), "move": name(a) + way, "part": degrees / 120})
    with concurrent.futures.ProcessPoolExecutor() as pool: labels = list(pool.map(truth, jobs, chunksize=2))
    with tempfile.TemporaryDirectory() as tmp:
        f = pathlib.Path(tmp) / "truth.json"
        f.write_text(json.dumps({"size": SIZE, "scale": B.SCALE, "black": B.BLACK, "pieces": [name(p) for p in M.PIECES], "asked": [{**q, "labels": l} for q, l in zip(asked, labels)]}))
        sys.exit(subprocess.run(["node", HERE / "turns.cjs", f, *sys.argv[1:]]).returncode)


if __name__ == "__main__": main()
