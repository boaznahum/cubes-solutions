"""Line 10 (#326): the turns that the app's engine gives, played on the QA's own engine, and the ready barrels and "Scramble".

    python3 tools/redi-barrel/qa_app_engine.py [SCRAMBLES]      # default 2000; needs node
"""
import json, pathlib, random, subprocess, sys
import numpy as np
import qa_engine as qa
APP = pathlib.Path(__file__).resolve().parents[2] / "apps/redi-barrel"
Y, FLIP = np.array([[0,0,1],[0,1,0],[-1,0,0]]), np.diag([-1,-1,1]); WHOLE = {"y": Y, "yi": Y.T, "y2": Y @ Y, "flip": FLIP}
JS = """import fs from 'node:fs'; const A = process.argv[1];
const {Barrel, PLACES} = await import(A + '/src/barrel.js'), {solve} = await import(A + '/src/engine.js'), {RECIPES} = await import(A + '/src/recipe.js'), {scramble, ready} = await import(A + '/src/bank.js');
const see = b => PLACES.map(p => [p, b.colour(p), b.shape(p), b.flat(p)]), list = b => solve(b, RECIPES).map(a => [a.hold, a.moves]);
const given = JSON.parse(fs.readFileSync(0, 'utf8')).map(s => { const b = new Barrel(); const t = b.turn(s) || b; return {see: see(b), list: list(b)}; });
const own = Array.from({length: 300}, () => list(scramble()).length), bank = JSON.parse(fs.readFileSync(A + '/cubes.json', 'utf8'));
console.log(JSON.stringify({given, own, bank: (bank.cubes || bank).map(c => [c.id, ready(c).solved(), list(ready(c)).length])}));"""
def play(b, seq):
    for w in seq.split():
        if w in WHOLE: b.m = {p: WHOLE[w] @ r for p, r in b.m.items()}
        else: b.do(w)
def place(v): return ("" if not v[1] else "U" if v[1] > 0 else "D") + ("" if not v[2] else "F" if v[2] > 0 else "B") + ("" if not v[0] else "R" if v[0] > 0 else "L")
LOOKS = {(0,1,0): "up", (0,-1,0): "down", (-1,0,0): "left", (1,0,0): "right", (0,0,1): "front", (0,0,-1): "back"}; NAMES = dict(R="red", B="blue", Y="yellow", G="green")
if __name__ == "__main__":
    N, rnd = int(sys.argv[1]) if len(sys.argv) > 1 else 2000, random.Random(99); words = ["1","1i","2","2i","3","3i","4","4i"] * 3 + list(WHOLE)
    scr = [""] + [" ".join(rnd.choice(words) for _ in range(rnd.randrange(1, 70))) for _ in range(N)]
    out = json.loads(subprocess.run(["node", "--input-type=module", "-e", JS, str(APP)], input=json.dumps(scr), capture_output=True, text=True, check=True).stdout)
    for s, o in zip(scr, out["given"]):
        b = qa.Barrel(); play(b, s); mine = {}
        for p in b.m: k = "corner" if 0 not in p else "end edge" if p[1] else "long edge"; mine[place(b.at(p))] = [NAMES[qa.home_colour(p)], k, None if k == "long edge" else LOOKS[tuple(int(i) for i in b.m[p] @ (0, p[1], 0))]]
        assert all(mine[p] == r for p, *r in o["see"]), ("seen otherwise", s)
        held = {k: v for k, v in b.m.items()}
        for hold, moves in o["list"]: play(b, hold + " " + moves)
        first = next(iter(b.m.values())); assert all((r == first).all() for r in b.m.values()), ("not solved", s)
    print("ok ", N, "scrambles: the app sees the same in all 20 places, and its turns solve the barrel on the QA's engine")
    assert all(n > 3 for n in out["own"]); print("ok  300 of its own scrambles, each has something to do; ready barrels:", out["bank"])
    assert not any(solved for _, solved, _ in out["bank"]) and out["given"][0]["list"] == []
