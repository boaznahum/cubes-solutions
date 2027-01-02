"""Line 12 (#328): barrels of the QA's own engine entered in the app, place by place: is the right one found, and a spoiled one refused?
Two middle edges exchanged, or one corner twisted, can be reached (the two edges of a colour are identical; the leaflet has a recipe for one corner): these must be solved.

    python3 tools/redi-barrel/qa_app_legal.py [BARRELS]      # default 1000; needs node
"""
import copy, itertools, json, random, subprocess, sys
import numpy as np
import qa_engine as qa, qa_app_engine as ae
JS = """import fs from 'node:fs'; const A = process.argv[1]; const {check} = await import(A + '/src/legal.js'), {solve} = await import(A + '/src/engine.js'), {RECIPES} = await import(A + '/src/recipe.js');
console.log(JSON.stringify(JSON.parse(fs.readFileSync(0, 'utf8')).map(e => { const r = check(e); return [r.barrel ? solve(r.barrel, RECIPES).map(a => a.hold + ' ' + a.moves) : null, r.why, r.wrong]; })));"""
def seen(b):
    out = {}
    for p in b.m:
        k = "corner" if 0 not in p else "edge" if p[1] else "middle edge"
        out[ae.place(b.at(p))] = dict(shape=k, colour=ae.NAMES[qa.home_colour(p)], flat=None if k != "corner" else ae.LOOKS[tuple(int(i) for i in b.m[p] @ (0, p[1], 0))])
    return out
TURNS24 = [np.array(m) for m in (np.array([[s[i] * (q[i] == j) for j in range(3)] for i in range(3)]) for q in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)) if round(np.linalg.det(m)) == 1]
N, rnd = int(sys.argv[1]) if len(sys.argv) > 1 else 1000, random.Random(5); jobs, kept = [], []
for k in range(N):
    b = ae.Hand(); ae.play(b, " ".join(rnd.choice(["R","R'","L","L'","D","D'","DBL","DBR'","y","flip"]) for _ in range(50))); jobs.append(seen(b)); kept.append(("good", b))
    s = ae.Hand(); s.m = dict(b.m); kind = ("exchanged", "twisted", "colour", "missing", "kind")[k % 5]; bad = seen(s)
    if kind == "exchanged":                                      # two middle edges
        p, q = rnd.sample([x for x in s.m if 0 in x and not x[1]], 2); at = s.at(p), s.at(q)
        s.m[p], s.m[q] = (next(m for m in TURNS24 if tuple(m @ np.array(x)) == v) for x, v in ((p, at[1]), (q, at[0]))); bad = seen(s)
    elif kind == "twisted": c = rnd.choice([x for x in s.m if 0 not in x]); s.m[c] = qa.cw(s.at(c)) @ s.m[c]; bad = seen(s)
    elif kind == "colour": p = rnd.choice(list(bad)); bad[p]["colour"] = rnd.choice([c for c in ae.NAMES.values() if c != bad[p]["colour"]])
    elif kind == "missing": del bad[rnd.choice(list(bad))]       # one place not entered yet
    else: p = rnd.choice([x for x in bad if bad[x]["shape"] == "edge"]); bad[p]["shape"] = "middle edge"      # the shape of an edge read wrong
    jobs.append(bad); kept.append((kind, s))
res = json.loads(subprocess.run(["node", "--input-type=module", "-e", JS, str(ae.APP)], input=json.dumps(jobs), capture_output=True, text=True, check=True).stdout); why = {}
for (kind, b), (moves, reason, wrong) in zip(kept, res):
    if kind in ("good", "exchanged", "twisted"):
        assert moves is not None, (kind, reason)
        for m in moves: ae.play(b, m)
        assert ae.solved(b), kind; reason = "solved"
    else: assert moves is None and (kind == "missing") == (reason == ""), (kind, reason)
    why.setdefault(kind, {}).setdefault(reason, 0); why[kind][reason] += 1
print("ok ", N, "barrels entered, and", N, "changed ones:"); print(json.dumps(why, indent=1))
