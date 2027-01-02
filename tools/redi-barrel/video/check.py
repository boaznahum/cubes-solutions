"""Checks the texts of the Redi Barrel videos, before there is a film (a second).

    python3 check.py

The solve: from mixed to solved, each step ends at its goal, each recipe in it is on the page. The story: its steps come in the order of
the solve, its turns are the model's, and what it says about this solve ("two lie flat already") is so. The words: every sentence has its
Hebrew and no Hebrew is left over, no line is too long, "right" is only a direction.
"""
import html, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import solve_by_page as P  # noqa: E402

M, WIDE = P.M, 62
PAGE = html.unescape(re.sub(r"<[^>]+>", "", (HERE.parents[2] / "guides/redi-barrel/index.html").read_text()))
STEPS = dict(l.split(" ", 1) for l in (HERE / "solve.txt").read_text().splitlines())


def need(ok, what):
    if not ok: sys.exit("WRONG  " + what)


def flat(r, places): return [w for w in places if r.flat_end_looks(w) == "up"]


TOPC, TOPE = ("UFL", "UFR", "UBR", "UBL"), ("UF", "UR", "UB", "UL")
BEFORE = {"UL": "UFL", "UF": "UFR", "UR": "UBR", "UB": "UBL"}                     # each end edge at the top and the corner before it
home = lambda r: [w for w in TOPE if r.shape(w) == "end edge" and r.colour(w) == r.colour(BEFORE[w]) and r.flat_end_looks(w) == "up"]
long_home = lambda r: [w for w in ("FL", "FR", "BR", "BL") if r.shape(w) == "long edge" and r.colour(w) == r.colour("U" + w)]


def solve():
    at = {"start": M.run(STEPS["start"])}
    st = at["start"]
    for name in ("1a", "1b", "over", "2a", "2b", "3"):
        st = at[name] = M.run(STEPS[name], st)
    see = {k: P.Reader(v) for k, v in at.items()}
    need(M.solved(at["3"]), "the solve doesn't end solved")
    need(len(flat(see["1a"], TOPC)) == 4 and len(home(see["1b"])) == 4 and len(flat(see["1b"], TOPC)) == 4, "the goals of step 1")
    need(len(flat(see["2a"], TOPC)) == 4 and len(long_home(see["2b"])) == 4, "the goals of step 2")
    for name in ("over", "2a", "2b"):                        # turned back, the first end is as it was
        r = P.Reader(M.run("flip", at[name]))
        need(len(flat(r, TOPC)) == 4 and len(home(r)) == 4, f"the first end isn't done after {name}")
    # what the story says about this solve
    turns = lambda k: [m for m in STEPS[k].split() if m[0].isdigit()]
    need(len(flat(see["start"], TOPC)) == 2 and len(turns("1a")) == 2, "1a: two lie flat, one turn for each of the others")
    need(len(home(see["1a"])) == 2 and STEPS["1b"].count(P.LIFT) == 2, "1b: two are there, two are taken up")
    need(len(flat(see["over"], TOPC)) == 3 and len(turns("2a")) == 1, "2a: three lie flat, one turn")
    used = re.findall(r"\d\S* \d\S* \d\S* \d\S*", STEPS["2b"])
    need(len(used) == 4 == len(turns("2b")) / 4 and len(long_home(see["2a"])) == 0, "2b: four recipes, one for each edge")
    need(len(home(see["2b"])) == 1 and len(turns("3")) == 4, "3: one in its place, one recipe")
    for q in used + [P.LIFT, STEPS["3"]]: need(q in PAGE, f"{q} isn't on the page")
    print(f"ok  the solve: {sum(len(turns(k)) for k in STEPS if k not in ('start', 'over'))} turns, every goal is reached, every recipe is on the page")


def scripts():
    said = []
    for f in sorted(HERE.glob("part*.txt")):
        played = []
        for n, line in enumerate(f.read_text().splitlines(), 1):
            word, _, rest = line.partition(" ")
            if word == "text": said.append(rest)
            if word in ("demo", "do"): M.run(rest)
            if word in ("goal", "play"):
                need(rest.split()[0] in STEPS, f"{f.name}:{n}: no step {rest}")
                if word == "play": played.append(rest.split()[0])
            if word == "outline" and rest != "off":
                for w in rest.split(): need(M.place(w.split(":")[0]) in M.PIECES, f"{f.name}:{n}: no piece {w}")
        if f.name.startswith("part1"): need(played == [k for k in STEPS if k != "start"], f"{f.name} plays {played}")
    lines = [l for l in (HERE / "hebrew.txt").read_text().splitlines() if l and not l.startswith("#")]
    he = dict(zip(lines[::2], lines[1::2]))
    need(len(lines) % 2 == 0 and all(re.search("[א-ת]", v) and not re.search("[א-ת]", k) for k, v in he.items()), "hebrew.txt: not in pairs")
    for s in said: need(s in he, f"no Hebrew: {s}")
    for s in he: need(s in said, f"not said any more: {s}")
    for s in list(he) + list(he.values()):
        need(s.count("|") <= 1 and max(map(len, s.split("|"))) <= WIDE, f"too long: {s}")
        for m in re.finditer(r"\bright\b", s): need(re.search(r"(front|top|bottom|back) $", s[:m.start()]) or re.match(r" side| hand", s[m.end():]), f'"right" not as a direction: {s}')
    for a, b in he.items(): need(a.count("|") == b.count("|"), f"not the same number of lines: {a}")
    print(f"ok  {len(said)} sentences, each with its Hebrew")


if __name__ == "__main__":
    solve(); scripts()
