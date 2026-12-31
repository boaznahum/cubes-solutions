"""Solves all 2,520 exchanges of the pairs with nothing but what each cheat sheet says: steps 2 to 4, and the advanced way.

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
    circles = {}
    for n, a, b in re.findall(r"<h2>([\w-]+) circle:.*?<code>(.*?)</code>.*?Backwards:<br><code>(.*?)</code>", t, re.S):
        circles[n.lower()], circles[n.lower() + " backwards"] = a, b
    home = {p: k for k, p in re.findall(r"<b>(\d)</b> (\w{3})[,.]", re.search(r"Home of:.*?</p>", t)[0])}
    steps = []
    for n in "23":
        card = re.search(rf"<h2>Step {n}:.*?</section>", t, re.S)[0]
        parts = re.findall(r"<strong>(?:Then )?(\w{3}) to (\d)\.</strong> It lies:</p>\s*(<table>.*?</table>)", card)
        assert len(parts) == 2
        rows = [(p, to, {at: ([c.lower()], then.strip("✓ ")) for ats, c, then in re.findall(r"<td><b>(.*?)</b></td><td>(.*?)</td><td>(.*?)</td>", tab) for at in ats.split(", ")})
                for p, to, tab in parts]
        at, four, then = re.search(r"At <b>(\d)</b>: (.*?)\. Then it is at (\d)\.", card).groups()
        rows[1][2][at] = (four.split(", "), then)
        steps.append((rows, re.search(r"Then the (.*?) circle:", card)[1]))
    last = dict(re.findall(r"At <b>(\d)</b>: ([\w ]+)\.", re.search(r"<h2>Step 4:.*?</section>", t, re.S)[0]))
    adv = [(p, to, {at: s for at, s in re.findall(r"<li><b>(\d)</b> <code>(.*?)</code>", ul)}) for p, to, ul in re.findall(r"\w+: (\w{3}) to (\d)\.</strong>.*?<ul>(.*?)</ul>", t, re.S)]
    assert len(circles) == 6 and len(home) == 7 and len(last) == 2 and len(adv) == 5, name
    return circles, home, steps, last, adv


def solve_all(name):
    short = {"".join(w[0].upper() for w in p.split("-")): p for p in M.PAIRS}
    at = lambda st, p: str(F.NUMBER[F.where(st, short[p])])
    everything = list(F._mixed())
    assert len(everything) == 2520
    circles, home, steps, last, adv = read(name)
    assert {p: str(F.NUMBER[q]) for p, q in short.items()} == home
    turns = {"steps": [], "advanced": []}
    for st0 in everything:
        st, n = st0, 0
        for rows, both in steps:
            if all(at(st, p) == home[p] for p, _, _ in rows):
                continue
            for p, goal, ways in rows:
                for _ in range(4):
                    if at(st, p) == goal:
                        break
                    names, then = ways[at(st, p)]
                    for c in names:
                        st, n = M.run(circles[c], st), n + len(circles[c].split())
                    assert at(st, p) == then
                assert at(st, p) == goal
            st, n = M.run(circles[both], st), n + len(circles[both].split())
            assert all(at(st, p) == home[p] for p, _, _ in rows)
        if at(st, "YGR") != home["YGR"]:
            c = last[at(st, "YGR")]
            st, n = M.run(circles[c], st), n + len(circles[c].split())
        assert M.order(st) == M.order(M.SOLVED)
        turns["steps"].append(n)
        st, n = st0, 0
        for p, goal, ways in adv:
            for _ in range(3):
                if at(st, p) != goal:
                    s = ways[at(st, p)]
                    st, n = M.run(s, st), n + len(s.split())
            assert at(st, p) == goal
        assert M.order(st) == M.order(M.SOLVED)
        turns["advanced"].append(n)
    return (f"ok  {name}: all 2520 exchanges, " + "; ".join(f"{k} {sum(v) / 2520:.1f} turns, at most {max(v)}" for k, v in turns.items()))


if __name__ == "__main__":
    with concurrent.futures.ProcessPoolExecutor() as pool:
        print(*pool.map(solve_all, ("cheat-sheet.html", "cheat-sheet-bw.html")), sep="\n")
