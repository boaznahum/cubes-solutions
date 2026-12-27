"""Six photos -> the Skewb (src/assemble.js), with photos that the guide's model.py makes: a mirrored or wrongly turned face would show here, also when the app and its own test (assemble.mjs) make the same mistake.
    python3 test/photos_model.py [N, 200]
Each photo: a face looked at from outside, any way round, in any order: its centre, then its four corners clockwise. The answer must be the model's Skewb, held in any of the 24 ways.
Also: a photo that was taken in a mirror must not pass as it is."""
import json, os, random, subprocess, sys  # noqa: E401
from cube_model import HERE, LETTER, MOVES, M, squares


def photo(st, f, quarter, mirror=False):
    """[centre, four corners clockwise], seen from outside the face f."""
    right = next(v for v in M.FACES if M.dot(v, f) == 0)
    up = M.cross(f, right)                                   # looking at the face: right x up points to the eye
    at = lambda x, y: tuple(f[i] + x * right[i] + y * up[i] for i in range(3))
    ring = [at(-1, 1), at(1, 1), at(1, -1), at(-1, -1)]      # top left, top right, bottom right, bottom left
    ring = [LETTER[st[(c, f)]] for c in (ring[::-1] if mirror else ring)]
    return [LETTER[st[(f, f)]]] + ring[quarter:] + ring[:quarter]


def ways(st):
    """The 24 ways to hold it, as the app writes a Skewb."""
    return [json.dumps(squares(M.run(f"{a} {b}".strip(), dict(st))), sort_keys=True) for a in ("", "side", "side side", "side side side", "y side", "y' side") for b in ("", "y", "y2", "y'")]


if __name__ == "__main__":
    rng, tests = random.Random(11), []
    for n in range(int((sys.argv[1:] or [200])[0])):
        st = M.run(" ".join(rng.choice(MOVES) for _ in range(40)))
        six = [photo(st, f, rng.randrange(4)) for f in M.FACES]; rng.shuffle(six)
        tests.append({"six": six, "want": ways(st), "mirror": [photo(st, f, rng.randrange(4), True) for f in M.FACES]})
        assert len(set(tests[-1]["want"])) == 24
    js = """import { together } from '%s/../src/assemble.js'; import fs from 'node:fs';
    const t = JSON.parse(fs.readFileSync(0, 'utf8')), text = c => '{' + Object.keys(c).sort().map(k => JSON.stringify(k) + ': ' + JSON.stringify(c[k])).join(', ') + '}';
    const ask = six => together(six.map(p => p.map(c => Object.fromEntries([...'WYGBRO'].map(x => [x, x === c ? 0 : 45])))), six.map(p => p[0]));
    let right = 0, one = 0, mirror = 0; for (const x of t) { const r = ask(x.six), hit = r.cubes.filter(c => x.want.includes(text(c.colours))).length; if (hit === 1 && r.strain < 1e-6) right++; if (r.cubes.length === 1) one++; if (ask(x.mirror).strain > 1e-6) mirror++; }
    console.log(`${right} of ${t.length} are the model's Skewb; only one fits ${one} times; photos in a mirror noticed ${mirror} times`); process.exit(right === t.length && mirror > t.length * .9 ? 0 : 1);""" % HERE
    sys.exit(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(tests), text=True).returncode)
