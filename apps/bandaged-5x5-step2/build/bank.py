"""Makes ../cubes.json, the ready cubes that a reader can choose instead of taking photos.   python3 build/bank.py
Every cube is a real one: scrambled, step 1 done by the guide. Only "All three colours" was not scrambled: it was reached by
legal turns backwards from a scrambled one (all_colours.mjs), and test/bank.mjs plays it forward without a blocked turn. PICKS: name, seed, number, the cases it needs (m = the mirror). Six are
those of the videos "step 2 cases, advanced" (tools/bandaged-5x5/step2_advanced_cubes.txt), the others come from the 34,000 cubes of the
watcher's run on c443c72. Together they use every case. The app solves them itself, live; test/bank.mjs says when the cases aren't these any more."""
import json, os, sys  # noqa: E401
HERE, ARGS, sys.argv = os.path.dirname(os.path.abspath(__file__)), sys.argv[1:], [sys.argv[0], "1"]
sys.path[:0] = [os.path.join(HERE, "../test"), os.path.join(HERE, "../../../tools/bandaged-5x5")]
import cube_model as C  # noqa: E402  (its names of the squares)
import step2_robot as B  # noqa: E402
M, T = B.M, B.T
PICKS = [
    ("An easy one to start", "w5000", 1874, "6 4m"),
    ("Blue first", "w1000", 1650, "9m 4m 4m"),
    ("Blue first, then a tile that lies across", "w2000", 823, "9 6m 4"),
    ("Blue three times", "w5000", 9601, "9 9 4m 6 9m 6 4m"),
    ("Grey: one up, one down", "w5000", 5117, "4 10m 4 6m"),
    ("Two up at once, then grey", "w2000", 2418, "3m 10 4m 6"),
    ("All three colours: green, blue and grey", "all_colours.json", 1, "8m 9 6m 4 10m 4 6m"),
    ("Six tiles to place, seven different cases", "w5000", 2575, "8m 5m 7 9m 6m 1 4m"),
    ("All eight tiles to place", "w5000", 4132, "6 7m 5 3 9m 5m 3m 2m 2"),
    ("All eight tiles, the long way", "x2000", 3971, "3 1m 6m 4 8 9 9m 6 2 4m"),
    ("The rarest: case 11", "w5000", 8340, "8 11 4 4m 1m"),
    ("All eight tiles, and case 11", "x5000", 2506, "7m 3 6m 7 11 3 4m 2 4m"),
    # of the 34,000: the most cases (10, only 5 cubes need so many) and the most blue ones (3)
    ("The hardest: ten cases, three of them blue", "w2000", 403, "8m 8 9 9 4m 6 9m 6 4m 6"),
]


def cube(seed, i):
    if seed.endswith(".json"):                                      # found by build/all_colours.mjs
        return json.load(open(os.path.join(HERE, seed), encoding="utf-8"))[i]
    run = T.Run(T.make("full", seed, i))
    T.step1(run)
    assert T.yellow_ok(run.st), (seed, i)
    face = {k: M.FACE_OF[M.STICKERS[run.st[k]][1]] for k in range(150)}
    return {"colours": "".join("BRGOYW"["FRBLUD".index(face[k])] for k in sorted(C.AT, key=C.AT.get)), "tiles": " ".join("-".join(p.split(" ")) for p in C.pairs(run.st))}


if __name__ == "__main__" and ARGS[:1] == ["grey"]:                  # for build/all_colours.mjs
    import re
    lines = [ln for f in ARGS[1:] for ln in open(f, encoding="utf-8") if ln.startswith("cube ") and "grey" in ln]
    print(json.dumps([cube(*(lambda a: (a[0], int(a[1])))(re.match(r"cube (\w+):(\d+)", ln).groups())) for ln in lines]))
elif __name__ == "__main__":
    out = [{"name": name, "from": f"{seed}:{i}", **cube(seed, i), "needs": needs} for name, seed, i, needs in PICKS]
    with open(os.path.join(HERE, "../cubes.json"), "w", encoding="utf-8") as f:
        f.write("[\n" + ",\n".join(json.dumps(c) for c in out) + "\n]\n")
    print(len(out), "cubes written")
