"""Does the 3x3 app solve by Boaz's simple rules (2026-12-25)? A referee that sees only the cube and the turns the app tells the reader.

    python3 rules.py ROOT               # Boaz's own cube, in both modes. ROOT: a checkout that has apps/beginner-3x3
    python3 rules.py ROOT "R U F2 ..."  # another cube: these moves on the solved cube, yellow on top, blue in front
    python3 rules.py ROOT cases         # every case of the white cross, with every colour
    python3 rules.py ROOT start         # cubes with a layer or a cross done already, in every colour
    python3 rules.py ROOT random 200 7  # 200 random cubes, seed 7 (both numbers are needed)
    python3 rules.py guide [...]        # the same cubes, solved by the guide's model.py: the referee must pass them
    python3 rules.py broken             # is the referee strict? The guide's solutions, spoiled in many ways: each must be caught

The rules are written here once more, by hand, on purpose: nothing is taken from the app, its marks or the guide's page.
Only the turning of the cube is the guide's model.py.
"""
import json
import multiprocessing
import os
import random
import subprocess
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "beginner-3x3"))
import model as M  # noqa: E402

# Boaz's cube of 2026-12-25 (six photos): yellow and middle layers done, two opposite edges of the white cross swapped
BOAZ = "U D' R' D R D' R' D R D' R' D R D' R' D R U D' R' D R D' R' D R U U L' U R U' L U R' U' L' U R U' L U R' U' y2 L' U R U' L U R' U' U F U R U' R' F' F' U' F U R U R' U' U' y' F U F' U' L' U' L U U' y' F U F' U' L' U' L U U2 y2 F U F' U' L' U' L U U' x2 F D F' D' D' R' D2 R y' F D F' D' D2 y' F D F' D' D' y' F D F' D' D' R' D2 R D F2 R' D R F F' y2 F2 R' D R F E F E' B' y y2 x2"

# ---- the rules ----
# Where to start (Boaz, 2026-12-25, as his own solver does): a layer that is done; if none, a cross that is done; if none, white.
# White wins between two that are equal. So step 1 has turns only when the start is white.
# Only in Advanced (Boaz, the same day): Beginner always starts from white.
# White cross. The edge's colour is in front. Where the edge is, the face its white is on: the moves
CROSS = {"FR R": "F'", "FL L": "F", "FR F": "U' R U", "FL F": "U L' U'", "BR B": "U' R' U", "BL B": "U L U'",
         "BR R": "U2 B U2", "BL L": "U2 B' U2", "DF D": "F2", "DF F": "F' U' R U"}
# Not in Advanced (Boaz, 2026-12-26, issue 88): no back moves for a beginner. The whole cube turns first, and back at the end
CROSS_TURNED = {"BR R": "y U2 R U2 y'", "BL L": "y' U2 L' U2 y"}
CROSS_TOP = {"UR": "R'", "UB": "U R' U'", "UL": "U2 R' U2", "UF": "U' R' U"}           # on top, wrong: down to the front right, the top back
SWAP = "R U R' U R U2 R' U"                                                          # the one swap: front and left
CYCLE = "U R U' L' U R' U' L"                                                        # the one corner cycle
OTHER = {"corners": ("D", ["R' D2 R D", "D' R' D R", "D F D' F'", "R' D' R", "B' D' B", "B D' B'", "F' D' F"]),
         "middle": ("U", ["U R U' R' U' F' U F", "U' L' U L U F U' F'"]),
         "up": ("U", ["F R U R' U' F'", "F U R U' R' F'"]),
         "twist": ("U", ["R' D' R D R' D' R D"])}                                      # the other steps: only these, and turns of one layer to set up
NAMES = {"start": "The right colour to start from", "cross": "White cross, Boaz's way", "corners": "White corners: only the guide's sequences", "middle": "Middle layer: only the guide's sequences",
         "up": "Yellow cross: only the guide's sequences", "sides": "Only one swap, front and left", "places": "Only one corner cycle, no reverse",
         "twist": "Turn the corners: only the guide's sequence", "end": "The cube is solved"}
TOP, SIDE = ["UF", "UR", "UB", "UL"], ["", "'", "2"]
is_whole = lambda m: m[0] in "xyz"  # noqa: E731


def grade(st, colour):
    """2: this colour's layer is done, 1: its cross is done, 0: neither. Done: the sides fit too."""
    up = M.face_normal_with(st, colour)
    layer = [p for p in M.PIECES if sum(a * b for a, b in zip(p, up)) == 1 and M.kind(p) != "centre"]
    if not all(M.fits(st, p) for p in layer if M.kind(p) == "edge"):
        return 0
    return 2 if all(M.fits(st, p) for p in layer) else 1


def starts(st):
    """The colours from which the app may start."""
    grades = {c: grade(st, c) for c in M.COLOUR.values()}
    best = [c for c, g in grades.items() if g == max(grades.values())]
    return ["white"] if "white" in best else best


def same(m):
    """"Turn the layer until ...": the ways to do one such turn, the short one first."""
    f, k = m[0], {"": 1, "2": 2, "'": 3}[m[1:]]
    return [[m]] + ([[f] * k] if k > 1 else []) + ([[f + "'"] * (4 - k)] if k < 3 else [])


class Referee:
    def __init__(self, st, way=""):
        self.way = way
        self.st, self.bad, self.turns, self.seen = st, [], {}, set()

    def fits(self, at):
        return M.fits(self.st, M.pos(at))

    def at(self, colours):
        p = M.where(self.st, frozenset(colours))
        return next(k for k in PLACES if M.pos(k) == p)

    def play(self, moves):
        self.st = M.run(" ".join(moves), self.st)

    def fail(self, stage, where, did, rule):
        self.bad.append((stage, where, " ".join(did) or "nothing", rule))

    def start(self, told, way):
        """Which colour did the app start from? The top one in steps 1 and 2, the bottom one after that."""
        stage, moves = next(((s, m) for s, m in told if m), ("cross", []))
        n = next((i for i, m in enumerate(moves) if not is_whole(m)), len(moves))
        colour = M.centre(M.run(" ".join(moves[:n]), self.st), M.NORMAL["U" if stage in ("cross", "corners") else "D"])
        if way == "beginner":
            if colour != "white" and not M.solved(self.st):
                self.fail("start", "Beginner", [f"starts from {colour}"], "always start from white")
            return
        best = starts(self.st)
        if colour not in best and not M.solved(self.st):
            self.fail("start", f"{' or '.join(best)}: {['nothing', 'the cross', 'the layer'][grade(self.st, best[0])]} is done", [f"starts from {colour}"], f"start from {' or '.join(best)}")

    def judge(self, stage, moves):
        self.turns[stage] = sum(not is_whole(m) for m in moves)
        before = self.st
        try:
            getattr(self, stage if stage in ("cross", "sides", "places") else "other")(moves, stage)
        except StopIteration:                   # no turn makes the first piece fit: an earlier step is not done
            self.fail(stage, "a step before this one isn't done", moves, "each step starts where the one before is done")
            self.st = M.run(" ".join(moves), before)

    # one edge after the other: what must the reader be told now?
    def cross(self, moves, stage):
        moves, home = list(moves), set()
        while moves:
            if is_whole(moves[0]) and not self.turned(moves):
                self.play([moves.pop(0)])
                continue
            front = M.centre(self.st, M.NORMAL["F"])
            home = {c for c in ("blue", "red", "green", "orange") if self.fits(self.at({"white", c}))}
            if M.centre(self.st, M.NORMAL["U"]) != "white":
                return self.fail(stage, "white is not on top", moves, "white on top")
            edge = f"white-{front}"
            if front in home:
                return self.fail(stage, f"{edge} is home already", moves, "turn the whole cube to the next edge")
            say, rules = self.cross_rule(front)
            self.seen.add(say)
            n = next((len(r) for r in rules if moves[:len(r)] == r), 0)
            if n:
                self.play(moves[:n])
                del moves[:n]
            else:                               # the app has another way: let it finish this edge, and go on from there
                did = []
                while moves and not is_whole(moves[0]) and not (did and self.fits("UF") and M.colours(self.st, M.pos("UF")) == {"white", front}
                                                                and all(self.fits(self.at({"white", c})) for c in home)):
                    did.append(moves.pop(0))
                    self.play(did[-1:])
                self.fail(stage, f"{edge} {say}", did, " ".join(rules[0]))
            lost = [c for c in home if not self.fits(self.at({"white", c}))]
            if lost:
                self.fail(stage, f"after {edge}", [], f"white-{lost[0]} was home and must still be")
        if not all(self.fits(k) for k in TOP):
            self.fail(stage, "at the end of the step", [], "all four white edges home")

    def turned(self, moves):
        """Does the whole cube turn here because the edge is at the back, and not to come to the next edge?"""
        front = M.centre(self.st, M.NORMAL["F"])
        row = self.way != "advanced" and M.centre(self.st, M.NORMAL["U"]) == "white" and CROSS_TURNED.get(" ".join(self.look(self.st, {"white", front})))
        return row and moves[:5] == row.split()

    def cross_rule(self, front):
        """(where the edge is, in words; the rows that may come now). The whole way until the edge is in."""
        t, st, out = {"white", front}, self.st, []
        at, white = self.look(st, t)
        say = f"is at {at}, white on {white}"
        if at in CROSS_TOP:
            out = CROSS_TOP[at].split()
        elif at[0] == "D":
            out = [next(m for m in ("", "D", "D'", "D2") if self.look(M.run(m, st), t)[0] == "DF")]
        out = [m for m in out if m]
        at, white = self.look(M.run(" ".join(out), st), t)
        row = (CROSS if self.way == "advanced" else {**CROSS, **CROSS_TURNED})[f"{at} {white}"].split()
        return say, [turn + row for turn in (same(out[0]) if at[0] == "D" and out else [out])]

    @staticmethod
    def look(st, colours):
        p = M.where(st, frozenset(colours))
        at = next(k for k in PLACES if M.pos(k) == p)
        return at, next(f for f in at if M.col(st, p, M.NORMAL[f]) == "white")

    def follow(self, stage, moves, want):
        """want() -> (where, the rows of which one must come now) or None at the end."""
        moves = list(moves)
        for _ in range(12):
            now = want(moves)
            if not now:
                break
            where, rows = now
            row = next((x for x in rows if moves[:len(x)] == x), rows[0])
            if moves[:len(row)] != row:
                self.fail(stage, where, moves, " ".join(row))
                return self.play(moves)
            self.play(row)
            del moves[:len(row)]
        if moves:
            self.fail(stage, "the step is done", moves, "nothing more")
            self.play(moves)

    def sides(self, moves, stage):
        def want(_):
            if not self.fits("UR"):
                return "the right edge doesn't fit", same(next(m for m in ("U", "U'", "U2") if M.fits(M.run(m, self.st), M.pos("UR"))))
            if not self.fits("UB"):
                left = self.at(M.wanted(self.st, M.pos("UB"))) == "UL"
                return ("the back's edge is on the left", [f"U' {SWAP} U".split()]) if left else ("the back's edge is in front", [f"{SWAP} U' {SWAP} U".split()])
            return None if self.fits("UL") else ("left and front are swapped", [SWAP.split()])
        self.follow(stage, moves, want)

    def places(self, moves, stage):
        def want(left):
            home = [k for k in ("UFR", "UBR", "UBL", "UFL") if M.colours(self.st, M.pos(k)) == M.wanted(self.st, M.pos(k))]
            if len(home) == 4:
                return None
            if home and "UFR" not in home:
                turn = left[:1] if left and left[0][0] == "y" else ["y"]
                return "the corner that is in its place isn't at the front right", [turn]
            return (f"{len(home)} corner in its place" if home else "no corner in its place"), [CYCLE.split()]
        self.follow(stage, moves, want)

    def other(self, moves, stage):
        setup, rows = OTHER[stage]
        rows, i = sorted((r.split() for r in rows), key=len, reverse=True), 0
        while i < len(moves):
            row = next((r for r in rows if moves[i:i + len(r)] == r), None)
            if not row and not is_whole(moves[i]) and moves[i][0] != setup:
                self.fail(stage, "a sequence that isn't in the guide", moves[i:i + 10], "one of the guide's")
                break
            i += len(row) if row else 1
        self.play(moves)


PLACES = ["UF", "UR", "UB", "UL", "FR", "FL", "BR", "BL", "DF", "DR", "DB", "DL"]
PLACES = PLACES + ["UFR", "UBR", "UBL", "UFL", "DFR", "DBR", "DBL", "DFL"]


def app(root, cubes):
    """What the app tells: for each cube, for each way: (way, holding, [(stage, moves)])."""
    r = subprocess.run(["node", os.path.join(HERE, "ask_app.mjs"), root], input=json.dumps(cubes), text=True, capture_output=True)
    if r.returncode:
        sys.exit("the app gives no answer:\n" + r.stderr[-1500:])
    return [[(w["way"], w["holding"], stages(w["steps"])) for w in cube] for cube in json.loads(r.stdout)]


def stages(steps):
    out = {}
    for s in steps:
        if s["turn"]:
            out.setdefault(s["stage"], []).extend(s["turn"])
    return list(out.items())


def guide(cube):
    """The same from the guide's model.py."""
    s, out = M.Solver(M.run(cube)), []
    for stage, step in (("cross", s.cross), ("corners", s.corners), ("middle", s.middle), ("up", s.yellow_cross), ("sides", s.cross_sides), ("places", s.corner_places), ("twist", s.corner_twists)):
        n = len(s.moves)
        step()
        out.append((stage, s.moves[n:]))
    return [("the guide", "", out)]


def judge(job):
    cube, way, holding, told = job
    ref = Referee(M.run(f"{cube} {holding}"), way)
    if way != "the guide":                      # the guide's page always starts from white
        ref.start(told, way)
    for stage, moves in told:
        ref.judge(stage, moves)
    if not M.solved(ref.st):
        ref.fail("end", "after the last turn", [], "solved")
    return ref


def report(cube, way, holding, told):
    ref = judge((cube, way, holding, told))
    print(f"\n{way}: {sum(ref.turns.values())} turns")
    for stage, name in NAMES.items():
        bad = [b for b in ref.bad if b[0] == stage]
        note = f"({ref.turns[stage]} turns)" if ref.turns.get(stage) else "" if stage == "end" else "(not needed for this cube)"
        print(f"  {'FAILED' if bad else 'passed'}  {name} {note}")
        for _, where, did, rule in bad:
            print(f"          {where}\n            told: {did}\n            rule: {rule}")
    return not ref.bad


def many(root, cubes):
    """Many cubes: how many fail each rule, and the first cube for each kind of failure."""
    with multiprocessing.Pool() as pool:
        solved = pool.map(guide, cubes, 4) if root == "guide" else app(root, cubes)
        jobs = [(c, *w) for c, ways in zip(cubes, solved) for w in ways]
        refs, good = pool.map(judge, jobs, 4), True
    for way in dict.fromkeys(j[1] for j in jobs):
        mine = [(j[0], x) for j, x in zip(jobs, refs) if j[1] == way]
        print(f"\n{way}: {len(mine)} cubes, {sum(sum(x.turns.values()) for _, x in mine) // len(mine)} turns for one, "
              f"{len(set().union(*(x.seen for _, x in mine)))} of {len(PLACED)} places of a white edge seen")
        for stage, name in NAMES.items():
            bad = [(c, b) for c, x in mine for b in x.bad if b[0] == stage]
            good = good and not bad
            print(f"  {'FAILED' if bad else 'passed'}  {name}" + (f": {len({c for c, _ in bad})} cubes" if bad else ""))
            kinds = Counter(b[1].split(" is at ")[-1] for _, b in bad)
            for kind, n in kinds.most_common(6):
                c, (_, where, did, rule) = next(x for x in bad if x[1][1].split(" is at ")[-1] == kind)
                print(f"          {n} times: {where}\n            told: {did}\n            rule: {rule}\n            cube: {c}")
    return good


# every place and look of a white edge that isn't home: (moves that bring it home)
PLACED = [d + r for d in ("",) for k, r in CROSS.items() if k[0] != "D"]
PLACED += [" ".join(m for m in (d, CROSS[k]) if m) for d in ("", "D", "D'", "D2") for k in ("DF D", "DF F")]
PLACED += [f"{CROSS_TOP[k]} {CROSS[e]}" for k in ("UR", "UB", "UL") for e in ("FR F", "FR R")] + [f"{CROSS_TOP['UF']} {CROSS['FR R']}"]


def keep_cross(rng, n=12):
    """Turns that keep the cross on top and mix the rest."""
    return " ".join(rng.choice(["R' {} R", "F {} F'", "L {} L'", "B' {} B", "{}", "{} y"]).format(rng.choice(["D", "D'", "D2"])) for _ in range(n))


def keep_layer(rng, n=8):
    """Turns that keep the bottom layer and mix the rest."""
    return " ".join(rng.choice(["R U R' U' F' U' F", "F R U R' U' F'", SWAP, CYCLE, "R U R' U R U2 R'", "U y"]) for _ in range(n))


def every_case():
    """White on top, each colour in front in its turn, the edge taken out to each place, the rest mixed: nothing else is done."""
    rng, out = random.Random(4), []
    for n in range(4):
        for row in PLACED:
            while True:
                # y moves in keep_cross turn the cube: bring the colour to the front again
                mixed = "x2 " + keep_cross(rng)
                front = ["blue", "red", "green", "orange"][n]
                cube = next(c for c in (" ".join([mixed, *["y"] * k]) for k in range(4)) if M.centre(M.run(c), M.NORMAL["F"]) == front) + " " + M.inverse(row)
                if not any(grade(M.run(cube), c) for c in M.COLOUR.values()):
                    out.append(cube)
                    break
    return out


def done_already():
    """Every colour: its layer done, or only its cross, the rest mixed. In some, white has a cross and the other one a layer."""
    rng, out = random.Random(6), []
    for whole in ("", "x2", "x", "x'", "z", "z'"):
        for _ in range(10):
            out += [f"{whole} {keep_layer(rng)}".strip(), f"{whole} {keep_cross(rng)}".strip()]
    return out + [BOAZ]


def scrambles(n, seed):
    rng = random.Random(seed)
    return [" ".join(rng.choice("UDFBRL") + rng.choice(["", "'", "2"]) for _ in range(30)) for _ in range(n)]


# the guide's own solution, with one thing changed. A few change no cube, only the way: these must be caught too
SWAP_RIGHT = "U " + SWAP + " U'"                                    # a second swap, for front and right
BACK = "L' U R U' L U R' U'"                                         # the reverse corner sequence
SPOILS = [("cross", "U' R U", "R' D' R F2 R"), ("cross", "U' R U", "E R E'"), ("cross", "U' R U", "U' R"), ("cross", "U' U'", "U2"), ("cross", "F'", "F"), ("cross", "y U2 R U2 y'", "U2 B U2"), ("cross", "y' U2 L' U2 y", "U2 B' U2"), ("cross", "y U2 R U2 y'", "y U2 R' U2 y'"),
          ("cross", "y U2 R U2 y'", "R2 U' F' U R2"), ("cross", "y U2 R U2 y'", "U' R2 U F'"), ("cross", "y U2 R U2 y'", "y U2 R U2"), ("cross", "U' R' U F'", "F U' R U"), ("cross", "F' U' R U", "F' R' D' R F2"), ("cross", "y", ""),
          ("corners", "D' R' D R", "R' D' R D R' D' R"), ("middle", "U R U' R' U' F' U F", "R U' R' U' F' U F"), ("up", "F R U R' U' F'", "F R U R' U' R U R' U' F'"),
          ("sides", f"U' {SWAP} U", SWAP), ("sides", f"U' {SWAP} U", "R' U' R U' R' U2 R"), ("sides", f"{SWAP} U' {SWAP} U", SWAP_RIGHT), ("sides", SWAP, "R U R' U R U2 R'"),
          ("places", f"{CYCLE} {CYCLE}", BACK), ("places", f"{CYCLE} {CYCLE}", f"{CYCLE} y {CYCLE}"), ("places", CYCLE, BACK), ("places", CYCLE, ""), ("places", CYCLE, " ".join([CYCLE] * 4)),
          ("twist", "R' D' R D R' D' R D", "R' D' R D"), ("twist", "U'", "")]


def broken():
    told = guide(BOAZ)[0][2]
    from_yellow = [x for x in told if x[0] == "middle"]              # it turns the cube over first: his cube then has yellow, which is done, at the bottom
    wrong = 0
    for name, job in (("start: Advanced, from white though yellow is done", (BOAZ, "advanced", "", told)), ("start: Beginner, not from white", (BOAZ, "beginner", "", from_yellow))):
        ok = any(b[0] == "start" for b in judge(job).bad)
        wrong += not ok
        print(f"  {'caught' if ok else 'MISSED'}  {name}")
    cubes, missed = scrambles(60, 3) + every_case()[:len(PLACED)], wrong
    with multiprocessing.Pool() as pool:
        told = [ways[0][2] for ways in pool.map(guide, cubes, 4)]
        for stage, was, now in SPOILS:
            jobs = []
            for cube, steps in zip(cubes, told):
                row = f" {' '.join(dict(steps)[stage])} "
                if f" {was} " in row and len(jobs) < 8:
                    new = row.replace(f" {was} ", f" {now} ", 1).split()
                    jobs.append((cube, "", "", [(s, new if s == stage else m) for s, m in steps]))
            caught = sum(any(b[0] == stage or b[0] == "end" for b in x.bad) for x in pool.map(judge, jobs))
            ok = jobs and caught == len(jobs)
            missed += not ok
            print(f"  {'caught' if ok else 'MISSED'}  {stage}: {was} -> {now or 'left out'}  ({caught} of {len(jobs)})")
    print("each one is caught" if not missed else f"{missed} not caught")
    return not missed


if __name__ == "__main__":
    if not sys.argv[1:]:
        sys.exit(__doc__)
    root, what = sys.argv[1], sys.argv[2:] or [BOAZ]
    if root == "broken":
        sys.exit(0 if broken() else 1)
    if what[0] in ("cases", "start", "random"):
        sys.exit(0 if many(root, {"cases": every_case, "start": done_already}[what[0]]() if len(what) == 1 else scrambles(int(what[1]), int(what[2]))) else 1)
    sys.exit(0 if all([report(what[0], *w) for w in (guide(what[0]) if root == "guide" else app(root, what)[0])]) else 1)
