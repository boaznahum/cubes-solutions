"""Line 12 (#328): barrels of the QA's own engine entered in the app, place by place: is the right one found, and a spoiled one refused?

    python3 tools/redi-barrel/qa_app_legal.py [BARRELS]      # default 1000; needs node
"""
import json, random, subprocess, sys
import qa_engine as qa, qa_app_engine as ae
JS = """import fs from 'node:fs'; const A = process.argv[1]; const {check} = await import(A + '/src/legal.js'), {solve} = await import(A + '/src/engine.js'), {RECIPES} = await import(A + '/src/recipe.js');
console.log(JSON.stringify(JSON.parse(fs.readFileSync(0, 'utf8')).map(e => { const r = check(e); return [r.barrel ? solve(r.barrel, RECIPES).map(a => a.hold + ' ' + a.moves) : null, r.why, r.wrong]; })));"""
def seen(b):
    out = {}
    for p in b.m:
        k = "corner" if 0 not in p else "end edge" if p[1] else "long edge"
        out[ae.place(b.at(p))] = dict(shape=k, colour=ae.NAMES[qa.home_colour(p)], flat=None if k == "long edge" else ae.LOOKS[tuple(int(i) for i in b.m[p] @ (0, p[1], 0))])
    return out
N, rnd = int(sys.argv[1]) if len(sys.argv) > 1 else 1000, random.Random(5); jobs, kept = [], []
for k in range(N):
    b = qa.Barrel(); ae.play(b, " ".join(rnd.choice(["1","1i","2","2i","3","3i","4","4i","y","flip"]) for _ in range(50))); e = seen(b); jobs.append(e); kept.append(("good", b))
    bad = json.loads(json.dumps(e)); kind = k % 4
    if kind == 0:                                                # two long edges exchanged: nothing else looks wrong
        p, q = rnd.sample([x for x in bad if bad[x]["shape"] == "long edge"], 2); bad[p], bad[q] = bad[q], bad[p]
    elif kind == 1:                                              # the flat side of an end edge read the other way
        p = rnd.choice([x for x in bad if bad[x]["shape"] == "end edge"]); d = dict(U="up", D="down", F="front", B="back", L="left", R="right"); bad[p]["flat"] = next(d[l] for l in p if d[l] != bad[p]["flat"])
    elif kind == 2:                                              # one colour read wrong
        p = rnd.choice(list(bad)); bad[p]["colour"] = rnd.choice([c for c in ae.NAMES.values() if c != bad[p]["colour"]])
    else: del bad[rnd.choice(list(bad))]                         # one place not entered yet
    jobs.append(bad); kept.append((("exchanged", "flat side", "colour", "missing")[kind], None))
res = json.loads(subprocess.run(["node", "--input-type=module", "-e", JS, str(ae.APP)], input=json.dumps(jobs), capture_output=True, text=True, check=True).stdout); why = {}
for (kind, b), (moves, reason, wrong) in zip(kept, res):
    if kind == "good":
        assert moves is not None, reason
        for m in moves: ae.play(b, m)
        f = next(iter(b.m.values())); assert all((r == f).all() for r in b.m.values())
    else:
        assert moves is None and (kind == "missing") == (reason == ""), (kind, reason); why.setdefault(kind, {}).setdefault(reason, 0); why[kind][reason] += 1
print("ok ", N, "barrels entered, found and solved on the QA's engine;", N, "spoiled ones refused:"); print(json.dumps(why, indent=1))
