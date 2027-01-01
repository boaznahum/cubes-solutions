#!/usr/bin/env python3
"""The app's solution against the guide's model.py, for the beginner's way and the advanced one: the same tables; every turn possible on the model's cube; each page does what it says;
the corners that are home stay; the same number of turns as the guide's method. All 440 shapes, and all 2,520 exchanges of the corners.
    python3 test/same_solution.py [N]      N mixed cubes more"""
import concurrent.futures, importlib.util, json, multiprocessing, os, random, subprocess, sys  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("model", os.path.join(HERE, "../../../guides/bandaged-3x3-tiles/model.py")); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
rnd, SIDE = random.Random(12), {tuple(n): f for f, n in M.NORMAL.items()}
_, SHAPES, _ = M.shape_graph()


def cube(st):
    tiles = [(c, [M.square(p, SIDE[tuple(n)]) for p in ps]) for c, n, ps in M.tiles(st)]
    return {"colours": {q: c[0].upper() for c, l in tiles for q in l}, "tiles": [l for _, l in tiles if len(l) == 2]}


mixed, new = {M.order(M.SOLVED)}, [dict(M.SOLVED)]
for s in new:
    for c in ("white-green", "yellow", "last"):
        t = M.run(M.CIRCLES[c], s)
        if M.order(t) not in mixed:
            mixed.add(M.order(t)); new.append(t)
assert len(new) == 2520 and len(SHAPES) == 440
starts = SHAPES + new
for i in range(int(sys.argv[1]) if len(sys.argv) > 1 else 400):
    st = rnd.choice(new)
    for _ in range(40):
        st = M.move(st, rnd.choice([m for m in M.MOVES if m[0] in M.free(st)]))
    starts.append(st)
js = """import { SOLVED } from './_solved.mjs'; import { Cube } from '../src/cube.js'; import * as X from '../src/engine.js'; import { page } from '../src/guide.js'; let text = ''; for await (const p of process.stdin) text += p;
const E = X.engine(SOLVED()), out = []; for (const j of JSON.parse(text)) for (const way of ['beginner', 'advanced']) out.push(E.solve(new Cube(j.colours, j.tiles), way).map(p => { for (const l of ['en', 'he']) if (/undefined|NaN|null/.test(JSON.stringify(page(p, l)))) throw new Error('text ' + JSON.stringify(page(p, l))); const { before, ...more } = p; return more; }));
process.stdout.write(JSON.stringify({ parts: X.PARTS, layer: X.LAYER, jaap: X.JAAP, out }));"""


def solve(ks):
    r = subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps([cube(starts[k]) for k in ks]), text=True, capture_output=True, cwd=HERE)
    assert not r.returncode, r.stdout + r.stderr
    return json.loads(r.stdout)


got = solve([0])
assert got["parts"] == M.PARTS and got["layer"] == {k: v for k, v in M.LAYER.items() if k != "turned"}, "other tables"
jaap = {p: {a: M.to_hand(s) for a, s in rows.items()} for p, rows in M.JAAP.items()}; jaap[M.WBR][M.YBO] = M.to_hand(M.JAAP_FIRST[M.WBR, M.YBO])
assert got["jaap"] == jaap, "another advanced table"
AT = {M.YGR: "DBL", M.WBR: "DFR", M.YBR: "DBR", M.WGR: "DFL", M.WGO: "UFL", M.YGO: "UBL", M.YBO: "UBR"}      # orange on top, as AT in figures.py
WHITE = {b: "".join(sorted((M.FACE_OF[n] for n in M.normals(M.BLOCKS[b][0])), key="UDFBLR".index)) for b in M.PAIRS}
LETTER = {"white": {f: f for f in "UFRB"}, "orange": M.HAND}
home = M.shape(M.SOLVED)
at = lambda st, b: M.BLOCK_OF[M.block_places(st, b)[0]]  # noqa: E731


def play(st, moves, hold):
    for m in moves:
        st = M.move(st, LETTER[hold][m[0]] + m[1:])
    return st


def judge(ks):
    cases, turns = set(), {}
    for (k, way), parts in zip(((k, w) for k in ks for w in ("beginner", "advanced")), solve(ks)["out"]):
        st, n, hold, home_now = starts[k], 0, "white", []
        for p in parts:
            cases.add((way, p["stage"], p.get("sub"), p["kind"], p.get("from"), p.get("at")))
            say = (k, p)
            if p["kind"] in ("begin", "done"):
                assert not p["moves"]
            elif p["kind"] == "hold":
                assert M.shape(st) == home and p["moves"] == (["x", "y"] if p["top"] == "white" else ["y'", "x'"]) and hold != p["top"], say
                hold = p["top"]
            elif p["stage"] == "shape":
                was, side, sub = st, p.get("side"), p["sub"]
                assert {m[0] for m in p["moves"]} <= set({"1.1": "FRB", "1.2": "RB", "1.3": "B"}.get(sub, "") if p["kind"] in ("free", "seek") else side if p["kind"] == "point" else "UFRB"), say
                st = play(st, p["moves"], "white")
                right = lambda f: M.points_at(st, f) == M.points_at(M.SOLVED, f)  # noqa: E731,B023
                if p["kind"] == "free":
                    assert side not in M.free(was) and side in M.free(st), say
                elif p["kind"] == "point":
                    assert len(p["moves"]) == 1 and M.points_at(was, side) == p["at"] and right(side), say
                elif p["kind"] == "picture":
                    assert M.shape(st) == home and " ".join(p["moves"]) in M.PARTS[{"1.2": "blue", "1.3": "orange", "1.4": "last"}[sub]], say
            else:
                place = AT if hold == "orange" else WHITE
                assert place[at(st, p["pair"])] == p["from"], say
                st = play(st, p["moves"], hold); n += len(p["moves"])
                assert M.shape(st) == home and place[at(st, p["pair"])] == p["to"] and all(at(st, b) == b for b in home_now), say
                if p["to"] == p["home"]:
                    home_now.append(p["pair"])
        assert M.solved(st), k
        if 440 <= k < 2960:
            start = {b: at(starts[k], b) for b in M.PAIRS}
            if way == "beginner":
                assert n == sum(len(M.LAYER[x].split()) for x in M.layer_way(start)), k
            turns.setdefault(way, []).append(n)
    return cases, turns


N = min(8, os.cpu_count() or 1)                          # side by side
with concurrent.futures.ProcessPoolExecutor(N, mp_context=multiprocessing.get_context("fork")) as pool:
    shares = list(pool.map(judge, [range(i, len(starts), N) for i in range(N)]))
cases, turns = set().union(*(c for c, _ in shares)), {w: [n for _, t in shares for n in t[w]] for w in ("beginner", "advanced")}
print(f"ok  {len(starts)} cubes, both ways, solved on the guide's cube, {len(cases)} different situations; steps 2 and 3: " + "; ".join(f"{w} {M.spread(t)}" for w, t in turns.items()))
