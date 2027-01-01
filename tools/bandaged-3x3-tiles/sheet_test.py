"""Solves all 2,520 exchanges of the pairs with nothing but what each cheat sheet says: steps 2 and 3, the story of the guide.

    python3 -B tools/bandaged-3x3-tiles/sheet_test.py
"""
import concurrent.futures
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles")
sys.path[:0] = [GUIDE, HERE]
import figures as F  # noqa: E402
import model as M  # noqa: E402
import sheet as S  # noqa: E402

SIDE = {"top": "orange", "front": "white", "right": "blue", "left": "green", "bottom": "red", "back": "yellow"}
AT = lambda words: next(p for p in M.PAIRS if set(p.split("-")) == {SIDE[w] for w in words.lower().split()})      # "top front left" -> the home of the corner with these three centres


WORDS = [f"{a} {b} {c}" for a in ("top", "bottom") for b in ("front", "back") for c in ("left", "right") if (a, b, c) != ("top", "front", "right")]


def read_story(name):
    """Both sheets tell it as the guide does: every sub-step with its own moves, again and again until the corner lies there."""
    t = html.unescape(open(os.path.join(GUIDE, name), encoding="utf-8").read())
    assert "<strong>Orange on top, white in front, blue on the right,</strong> until the end. Green is left, red at the bottom, yellow at the back." in t
    assert "advanced" not in t.lower()
    assert not re.search(r"break-(before|after): *(page|always)", t), "a forced page break: an iPhone loses the page after it"
    steps = []
    for k, p, body in re.findall(r"<h2>Step (2\.\d|3): the ([\w-]+ corner|top layer)</h2>(.*?)</section>", t, re.S):
        p = p.replace(" corner", "") if k != "3" else re.search(r"Look for the ([\w-]+) corner", body)[1]
        to = re.search(r"Its home: <b>([a-z ]+)</b>\. Is it home already\?", body)[1]
        seq, goal, most = re.search(r"Do the (?:top )?loop, <code>([^<]*)</code> until the corner is <b>([a-z ]+)</b> \((\d) times at most\)", body).groups()
        then = re.search(r": bring it home</h3>\s*<p>Do <code>(.*?)</code>", body)
        gate = re.search(r"<strong>home gate</strong>: ([a-z ]+)\.", body)
        assert bool(gate) == bool(then) and (not gate or gate[1] == goal), (k, goal)
        into = re.search(r": is it ([a-z ]+)\?</h3>\s*<p>No: go to step 2\.1\.2\. Yes: do <code>(.*?)</code> Now it is <b>home</b>: jump to step 2\.2\.", body)
        assert bool(into) == (k == "2.1")
        steps.append((p, to, seq, to if goal == "home" else goal, then and then[1], into and into.groups(), int(most)))
    assert [s[0] for s in steps] == [*M.LAYER_ORDER, M.WGO], steps
    picture = lambda k: f"bw-home-{k}" if "bw" in name else S.HOME[k]
    for k, (p, to, seq, goal, then, *_) in enumerate(steps[:4], 1):      # the pictures of step 2: the same corner, moves and places as the text beside them
        say = html.unescape(open(os.path.join(GUIDE, "img", f"{picture(k)}.svg"), encoding="utf-8").read(1500))
        start = goal if then else next(w for w in WORDS if F.where(M.run(M.from_hand(seq), F.lying({p: AT(w)})), p) == p)
        assert f'before {then or seq}: the {p} corner goes from {start} to {to}"' in say, (k, say[:400])
        assert re.search(rf"<h2>Step 2\.{k}:(?:(?!</section>).)*img/{picture(k)}\.svg", t, re.S), k
    return steps


def solve_story(name):
    at = lambda st, p: next(w for w in WORDS if AT(w) == F.where(st, p))
    play = lambda s, st: M.run(M.from_hand(s), st)
    turns, seen = [], {}
    for st in (everything := list(F._mixed())):
        n = 0
        for p, to, seq, goal, then, into, most in read_story.steps:
            if at(st, p) == to:
                continue
            if into and at(st, p) == into[0]:               # where the loop doesn't come: straight home
                st, n = play(into[1], st), n + len(into[1].split())
                assert at(st, p) == to
                continue
            k = 0
            while at(st, p) != goal:
                st, n, k = play(seq, st), n + len(seq.split()), k + 1
                assert k <= most, (p, k)
                seen[p] = max(k, seen.get(p, 0))
            if then:
                st, n = play(then, st), n + len(then.split())
            assert at(st, p) == to and AT(to) == p
        assert M.order(st) == M.order(M.SOLVED)
        turns.append(n)
    assert len(everything) == 2520 and all(seen[p] == most for p, *_, most in read_story.steps), seen      # "at most" is really needed once
    return f"ok  {name}: all 2520 exchanges, the story of the guide {sum(turns) / 2520:.1f} turns, at most {max(turns)}"


def step_1(name):
    t = html.unescape(open(os.path.join(GUIDE, name), encoding="utf-8").read())       # step 1: every cube with its own moves; that they are enough: model.py, check_parts
    for part, seqs in M.PARTS.items():
        cubes = re.findall(rf'<b>(\d)</b><img src="img/((?:bw-)?s-{part}-\d\.svg)[^>]*><code>(.*?)</code>', t)
        assert [q for _, _, q in cubes] == seqs and [int(k) for k, _, _ in cubes] == list(range(1, len(seqs) + 1)), part
        for k, f, q in cubes:
            assert f.endswith(f"-{k}.svg") and f.startswith("bw-") == ("bw" in name) and f"The cube before {q}\"" in html.unescape(open(os.path.join(GUIDE, "img", f), encoding="utf-8").read(1500)), (f, q)


def solve_all(name):
    step_1(name)
    read_story.steps = read_story(name)
    return solve_story(name)


if __name__ == "__main__":
    with concurrent.futures.ProcessPoolExecutor() as pool:
        print(*pool.map(solve_all, ("cheat-sheet.html", "cheat-sheet-bw.html")), sep="\n")
