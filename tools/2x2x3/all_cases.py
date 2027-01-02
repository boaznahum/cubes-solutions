"""Every case that a reader of the 2x2x3 guide can meet has its words, its moves and its picture on the page.

It solves mixed cubes with the moves that stand ON THE PAGE (<code data-case="...">), one case after the other, and fails when a case
has no moves there, when its picture isn't in the same part of the page, or when a cube isn't solved at the end. Then it takes each
case, and each picture, out of a copy of the page and sees that the check fails: so the check itself works.
Run: python3 tools/2x2x3/all_cases.py [HOW MANY CUBES, default 3000] [SEED]        a few seconds; model.py has all 241,920
"""
import html
import os
import random
import re
import sys
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "2x2x3")
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True
import model as M  # noqa: E402

# case: its pictures. "2" is for both layers, 2a and 2b: the same words and moves, and a picture in each part
PICTURES = {"1 over": ["over"], "1 side/side": ["two-1"], "1 side/across": ["two-2"], "1 across/side": ["two-3"], "1 across/across": ["two-4"], "1 three": ["three"],
            "2 one pair": ["pair-a", "pair-b"], "2 no pair": ["none-a", "none-b"],
            "3 two side": ["side"], "3 two across": ["across"], "3 one": ["one"], "3 none": ["nothing"],
            "adv across": ["adv-across"], "adv circle": ["adv-circle"]}
ALSO = ["goal-1", "goal-2", "goal-2a", "goal-3", "pair", "turn-over", "match", "fit-fits", "fit-turned", "fit-wrong", "count", "broken"]


class Wrong(Exception):
    pass


def read(page):
    """The moves of each case, as the page writes them; checks the pictures."""
    moves = {}
    for m in re.finditer(r'<code data-case="([^"]+)">(.*?)</code>', page):
        seq = html.unescape(m.group(2))
        seq = re.sub(r"\(([^)]*)\) ×(\d)", lambda g: " ".join([g.group(1)] * int(g.group(2))), seq)
        if m.group(1) in moves or any(t not in M.MOVES for t in seq.split()):
            raise Wrong(f"{m.group(1)}: twice, or moves that don't exist: {seq}")
        moves[m.group(1)] = seq
        words = page[m.end():]
        part = words[:re.search(r'<code data-case=|<h2', words).start()]           # up to the next case
        first = PICTURES.get(m.group(1), ["?"])[0]
        if f'src="img/{first}.svg' not in part:
            raise Wrong(f"{m.group(1)}: no picture {first} at its words")
    for case, pics in PICTURES.items():
        if case not in moves:
            raise Wrong(f"{case}: no words with moves on the page")
        for p in pics:
            if f'src="img/{p}.svg' not in page or f'srcset="img/{p}-wide.svg' not in page:
                raise Wrong(f"{case}: no picture {p}")
    for p in ALSO:
        if f'src="img/{p}.svg' not in page:
            raise Wrong(f"no picture {p}")
    last = page[page.index('id="last-layer"'):page.index('id="middle"')]           # 2b writes the sequence out again
    if last.count(f"<code>{html.escape(moves['2 one pair'], quote=False)}</code>") != 2 or moves["2 one pair"] != moves["2 no pair"]:
        raise Wrong("2b hasn't the sequence of 2a at both its cases")
    return moves


class Reader(M.Solver):
    """Does what the page says: for each case its moves from there, never those of the model. advanced: with the two shorter ways."""

    def __init__(self, st, moves, advanced=False):
        super().__init__(st)
        self.page, self.advanced = moves, advanced

    def do(self, seq, case=None):
        if not case:
            return super().do(seq)
        case = re.sub(r"^2[ab]", "2", case)
        if self.advanced and case == "2 no pair":
            case = "adv across"
        if self.advanced and case == "3 one":
            super().do(self.page["adv circle"], "adv circle")
            if len(self.fitting()) < 4:
                super().do(self.page["adv circle"])
            return
        if case not in self.page:
            raise Wrong(f"{case}: a cube came to it, and the page has no moves")
        super().do(self.page[case], case)


def check(page, cubes):
    moves, seen = read(page), Counter()
    for st in cubes:
        for advanced in (False, True):
            r = Reader(st, moves, advanced)
            try:
                r.solve()
            except AssertionError as e:
                raise Wrong(f"not solved with the moves of the page: {r.log} {e}")
            seen.update(r.log)
    if set(seen) != set(PICTURES):
        raise Wrong(f"these cases never came, or have no place: {set(seen) ^ set(PICTURES)}")
    return seen


def main():
    n, seed = (int(a) for a in (sys.argv[1:] + ["3000", "1"][len(sys.argv) - 1:]))
    rnd = random.Random(seed)
    turns = ["U", "U'", "U2", "D", "D'", "D2", "E", "E'", "E2", "R2", "L2", "F2", "B2"]
    cubes = [M.run(" ".join(rnd.choices(turns, k=40))) for _ in range(n)]
    M._made.clear()
    page = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    for name in set(re.findall(r'(?:src|srcset)="(img/[^"?]+)', page)):
        if not os.path.exists(os.path.join(ROOT, name)):
            raise Wrong(f"no file {name}")
    for case, k in sorted(check(page, cubes).items()):
        print(f"{k:6}  {case:16} {', '.join(PICTURES[case])}")
    print(f"ok  {n} mixed cubes solved with the moves of the page, each also with the advanced ways")
    spoiled = [(f"without the case {c}", re.sub(rf'<code data-case="{re.escape(c)}">.*?</code>', "", page)) for c in PICTURES]
    spoiled += [(f"without the picture {p}", page.replace(f'src="img/{p}.svg', 'src="img/x.svg')) for p in [q for v in PICTURES.values() for q in v] + ALSO]
    spoiled += [(f"with another turn in {c}", re.sub(rf'(<code data-case="{re.escape(c)}">.*?)(R2|z2)', r"\1U" if c != "1 over" else r"\1y", page, count=1)) for c in PICTURES]
    for what, bad in spoiled:
        assert bad != page, what
        try:
            check(bad, cubes[:400])
        except Wrong:
            continue
        raise Wrong(f"the check doesn't see a page {what}")
    print(f"ok  {len(spoiled)} spoiled pages, all seen")


if __name__ == "__main__":
    try:
        main()
    except Wrong as e:
        sys.exit(f"WRONG  {e}")
