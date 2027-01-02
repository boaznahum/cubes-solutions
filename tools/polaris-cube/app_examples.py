"""The guide's examples as cubes of the app, for the links from the guide to its ready cubes (#220).

    python3 app_examples.py            # every example: its cube as the app writes it (cubes.json), the ready cube that is the same puzzle, and the app's pages
    python3 app_examples.py --short    # without the pages
    python3 app_examples.py --json     # only the cubes, as lines for the app's cubes.json, with the ids that the guide's links have

An example is the puzzle of the guide's first picture of it. Two cubes are the same puzzle when they look the same in some hold.
Needs node: the pages come from the app's own src/script.js."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, "..", "..", "apps", "polaris-cube")
sys.path.insert(0, os.path.join(HERE, "..", "..", "guides", "polaris-cube"))
import model as M  # noqa: E402

# The ids in the guide's links: an id never changes (apps/polaris-cube/src/link.js).
IDS = {"s2-st": "p14", "s2-white": "p15", "s3-ready": "p16", "s3-last": "p17", "s3-round-2": "p18", "s3-swap": "p19", "s4-wrong": "p20"}
# Front has its own three leaves, two of them swapped, and so has Right (figures.py, step3_pictures): found by solving that puzzle by the page's rules, then backwards.
SWAP = "urf' ULB' urf' ULB dlf' urf' ULB' urf' ULB dlf urf' ULB' urf' ULB"
BACKWARDS = {"y": "y y y", "y2": "y2"}


def undo(seq):
    """The undo of a sequence of the page, with y and y2 too."""
    return " ".join(BACKWARDS.get(m) or (m[:-1] if m.endswith("'") else m + "'") for m in reversed(seq.split()))


def named(seq, state):
    """A sequence of the page, done from the solved puzzle in the hold that makes it `state`, in the names of the first hold: what the app stores."""
    for hold in M.ROTATIONS:
        now, out = hold, []                                     # now: where a corner of the first hold is
        for m in seq.split():
            if m in M.WHOLE:
                now = (lambda a, b: lambda v: b(a(v)))(now, M.WHOLE[m])
                continue
            name = M.LETTERS[m.rstrip("'")]
            home = M.cname(next(c for c in M.CORNERS if now(c) == M.corner(name)))
            out.append((home.lower() if name.islower() else home) + ("'" if m.endswith("'") else ""))
        if same(M.run(" ".join(out)), state):
            return " ".join(out)
    raise AssertionError("no hold makes this puzzle")


def stars(holds):
    """The undo of the star moves in these holds, the last one first."""
    back = " ".join(m[:-1] if m.endswith("'") else m + "'" for m in reversed(M.STAR_ALG.split()))
    return " ".join(M.in_hold(back, *h) for h in holds[::-1])


def swapped():
    """The puzzle of the figure s3-swap, as figures.py makes it."""
    s, front, right, at = dict(M.START), M.corner("DLF"), M.corner("URF"), M.AXIS
    for c, a, b in ((front, "L", "F"), (right, "U", "R")):
        s[("leaf", c, at[a])], s[("leaf", c, at[b])] = M.START[("leaf", c, at[b])], M.START[("leaf", c, at[a])]
    return s


def examples():
    """[(name, the figures, its moves from the solved puzzle, the guide's own puzzle)]"""
    chain, hidden = M.step1_chain()[0][0], M.step1_hidden()[0][0]
    page = [("Step 1, the whole example", "s1-ex", M.STEP1_MOVES, chain),
            ("Step 1, corner 2 is hidden", "s1-hid", M.STEP1_HIDDEN + " y R y R'", hidden)]
    page += [(name, figures, seq, M.play(undo(seq))) for name, figures, seq in (
        ("Step 3, both corners get ready, the elevator", "s3-ready", M.GET_READY + " " + M.ELEVATOR),
        ("Step 3, the very end", "s3-last", M.LAST), ("Step 3, the very end, the other way", "s3-round-2", M.LAST_BACK))]
    out = [(name, figures, named(undo(seq), state), state) for name, figures, seq, state in page]
    out += [("Step 3, two leaves swapped", "s3-swap", SWAP, swapped()), ("The end, a corner closes wrong", "s4-wrong", "ulf'", M.run("ulf'"))]
    return out + [(name, figures, stars(holds), M.star_example(holds)[0][0]) for name, figures, holds in (
        ("Step 2, none in place, to the end", "s2-st", M.STAR_STORY), ("Step 2, white opposite its home", "s2-white", M.STAR_WHITE))]


def same(a, b):
    """The same puzzle, in some hold?"""
    return any(M.whole(a, r) == b for r in M.ROTATIONS)


CODE = """import { pathToFileURL } from 'node:url';
const at = f => import(pathToFileURL(process.argv[1] + '/src/' + f)); const [{ unpacked }, { script }] = [await at('pack.js'), await at('script.js')];
for (const s of script(unpacked(process.argv[2]), 'beginner')) console.log(`    ${s.stage} ${s.round} | ${s.title} | ${s.part} | ${(s.sequence || []).join(' ')} | ${s.turn.map(m => m.what).join(' ')}`);"""


if __name__ == "__main__":
    bank = json.load(open(os.path.join(APP, "cubes.json"), encoding="utf-8"))
    have = [(c["id"], c["name"], M.run(c["cube"].split("~")[0].replace("_", " "))) for c in bank]
    if "--json" in sys.argv:
        new = {IDS[f]: (n, m) for n, f, m, _ in examples() if f in IDS}
        sys.exit(print(",\n".join(f' {{\n  "id": "{i}",\n  "name": "{new[i][0]}",\n  "cube": "{"_".join(new[i][1].split())}~UF~0"\n }}' for i in sorted(new))))
    for name, figures, moves, state in examples():
        print(f"\n{name} ({figures})")
        assert same(M.run(moves), state), "not the guide's puzzle"
        cube = "_".join(moves.split()) + "~UF~0"
        print("  " + cube)
        print("  ready:", [i + " " + n for i, n, s in have if same(s, state)] or "none")
        if "--short" not in sys.argv:
            print(subprocess.run(["node", "--input-type=module", "-e", CODE, APP, cube], check=True, capture_output=True, text=True).stdout.rstrip())
