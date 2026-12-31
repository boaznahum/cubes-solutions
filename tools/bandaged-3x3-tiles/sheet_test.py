"""Solves all 2,520 exchanges of the pairs with nothing but what each cheat sheet says: steps 2 and 3, and the advanced way.

    python3 -B tools/bandaged-3x3-tiles/sheet_test.py
"""
import concurrent.futures
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles")
sys.path[:0] = [GUIDE]
import figures as F  # noqa: E402
import model as M  # noqa: E402

plain = lambda h: re.sub(r"<[^>]+>", "", h)


def read(name):
    t = open(os.path.join(GUIDE, name), encoding="utf-8").read()
    home = {p: k for k, p in re.findall(r"<b>(\d)</b> (\w{3})[,.]", re.search(r"Home of:.*?</p>", t)[0])}
    code = lambda title: re.search(rf"<h2>{title}:.*?<code>(.*?)</code>", t, re.S)[1]
    round_ = {"Loop": code("The loop"), "Top circle": code("The top circle")}
    table = lambda s: {at: int(k) for at, k in re.findall(r"at <b>(\d)</b> (\d)×", s)}
    steps = []
    for p, to, name_, goal, rest in re.findall(r"<p><strong>(\w{3}) to (\d)\.</strong> (Loop|Top circle) until it is at <b>(\d)</b>: (.*?)</p>", t):
        then = re.search(r"Then <code>(.*?)</code>", rest)
        steps.append((p, to, round_[name_], goal, table(rest), then and then[1], re.findall(r"At <b>(\d)</b>: these moves first", rest)))
    last = round_["Top circle"], table(re.search(r"<h2>Step 3:.*?</section>", t, re.S)[0])
    adv = [(p, to, {at: s for at, s in re.findall(r"<li><b>(\d)</b> <code>(.*?)</code>", ul)}) for p, to, ul in re.findall(r"\w+: (\w{3}) to (\d)\.</strong>.*?<ul>(.*?)</ul>", t, re.S)]
    assert len(steps) == 4 and len(home) == 7 and len(last[1]) == 2 and len(adv) == 5, name
    return home, steps, last, adv


def solve_all(name):
    short = {"".join(w[0].upper() for w in p.split("-")): p for p in M.PAIRS}
    at = lambda st, p: str(F.NUMBER[F.where(st, short[p])])
    everything = list(F._mixed())
    assert len(everything) == 2520
    home, steps, last, adv = read(name)
    play = lambda s, st: M.run(M.from_hand(s), st)
    assert {p: str(F.NUMBER[q]) for p, q in short.items()} == home
    turns = {"steps": [], "advanced": []}
    for st0 in everything:
        st, n = st0, 0
        for p, to, seq, goal, table, then, first in steps:
            if at(st, p) == to:
                continue
            if at(st, p) in first:
                st, n = play(then, st), n + len(then.split())
            for _ in range(table.get(at(st, p), 0)):
                st, n = play(seq, st), n + len(seq.split())
            assert at(st, p) == goal
            if then:
                st, n = play(then, st), n + len(then.split())
            assert at(st, p) == to == home[p]
        for _ in range(last[1].get(at(st, "WGO"), 0)):
            st, n = play(last[0], st), n + len(last[0].split())
        assert M.order(st) == M.order(M.SOLVED)
        turns["steps"].append(n)
        st, n = st0, 0
        for p, goal, ways in adv:
            for _ in range(3):
                if at(st, p) != goal:
                    s = ways[at(st, p)]
                    st, n = play(s, st), n + len(s.split())
            assert at(st, p) == goal
        assert M.order(st) == M.order(M.SOLVED)
        turns["advanced"].append(n)
    return (f"ok  {name}: all 2520 exchanges, " + "; ".join(f"{k} {sum(v) / 2520:.1f} turns, at most {max(v)}" for k, v in turns.items()))


if __name__ == "__main__":
    with concurrent.futures.ProcessPoolExecutor() as pool:
        print(*pool.map(solve_all, ("cheat-sheet.html", "cheat-sheet-bw.html")), sep="\n")
