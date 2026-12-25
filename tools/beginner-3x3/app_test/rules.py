"""Does the 3x3 app solve by Boaz's simple rules (2026-12-25)? A referee that sees only the cube and the turns the app tells the reader.

    python3 rules.py ROOT               # Boaz's own cube, in both modes. ROOT: a checkout that has apps/beginner-3x3
    python3 rules.py ROOT "R U F2 ..."  # another cube: these moves on the solved cube, yellow on top, blue in front
    python3 rules.py guide              # the same cube, solved by the guide's model.py: the referee must pass it

The rules are written here once more, by hand, on purpose: nothing is taken from the app, its marks or the guide's page.
Only the turning of the cube is the guide's model.py.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "beginner-3x3"))
import model as M  # noqa: E402

# Boaz's cube of 2026-12-25 (six photos): yellow and middle layers done, two opposite edges of the white cross swapped
BOAZ = "U D' R' D R D' R' D R D' R' D R D' R' D R U D' R' D R D' R' D R U U L' U R U' L U R' U' L' U R U' L U R' U' y2 L' U R U' L U R' U' U F U R U' R' F' F' U' F U R U R' U' U' y' F U F' U' L' U' L U U' y' F U F' U' L' U' L U U2 y2 F U F' U' L' U' L U U' x2 F D F' D' D' R' D2 R y' F D F' D' D2 y' F D F' D' D' y' F D F' D' D' R' D2 R D F2 R' D R F F' y2 F2 R' D R F E F E' B' y y2 x2"

# ---- the rules ----
# White cross. The edge's colour is in front. Where the edge is, the face its white is on: the moves
CROSS = {"FR R": "F'", "FL L": "F", "FR F": "U' R U", "FL F": "U L' U'", "BR B": "U' R' U", "BL B": "U L U'",
         "BR R": "U2 B U2", "BL L": "U2 B' U2", "DF D": "F2", "DF F": "F' U' R U"}
CROSS_TOP = {"UR": "R'", "UB": "U R' U'", "UL": "U2 R' U2", "UF": "U' R' U"}           # on top, wrong: down to the front right, the top back
SWAP = "R U R' U R U2 R' U"                                                          # the one swap: front and left
CYCLE = "U R U' L' U R' U' L"                                                        # the one corner cycle
OTHER = {"corners": ("D", ["R' D2 R D", "D' R' D R", "D F D' F'", "R' D' R", "B' D' B", "B D' B'", "F' D' F"]),
         "middle": ("U", ["U R U' R' U' F' U F", "U' L' U L U F U' F'"]),
         "up": ("U", ["F R U R' U' F'", "F U R U' R' F'"]),
         "twist": ("U", ["R' D' R D R' D' R D"])}                                      # the other steps: only these, and turns of one layer to set up
NAMES = {"cross": "White cross, Boaz's way", "corners": "White corners: only the guide's sequences", "middle": "Middle layer: only the guide's sequences",
         "up": "Yellow cross: only the guide's sequences", "sides": "Only one swap, front and left", "places": "Only one corner cycle, no reverse",
         "twist": "Turn the corners: only the guide's sequence", "end": "The cube is solved"}
TOP, SIDE = ["UF", "UR", "UB", "UL"], ["", "'", "2"]
is_whole = lambda m: m[0] in "xyz"  # noqa: E731


class Referee:
    def __init__(self, st):
        self.st, self.bad, self.turns = st, [], {}

    def fits(self, at):
        return M.fits(self.st, M.pos(at))

    def at(self, colours):
        p = M.where(self.st, frozenset(colours))
        return next(k for k in PLACES if M.pos(k) == p)

    def play(self, moves):
        self.st = M.run(" ".join(moves), self.st)

    def fail(self, stage, where, did, rule):
        self.bad.append((stage, where, " ".join(did) or "nothing", rule))

    def judge(self, stage, moves):
        self.turns[stage] = sum(not is_whole(m) for m in moves)
        getattr(self, stage if stage in ("cross", "sides", "places") else "other")(moves, stage)

    # one edge after the other: what must the reader be told now?
    def cross(self, moves, stage):
        moves, home = list(moves), set()
        while moves:
            if is_whole(moves[0]):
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
        full = out + CROSS[f"{at} {white}"].split()
        return say, [full]

    @staticmethod
    def look(st, colours):
        p = M.where(st, frozenset(colours))
        at = next(k for k in PLACES if M.pos(k) == p)
        return at, next(f for f in at if M.col(st, p, M.NORMAL[f]) == "white")

    def follow(self, stage, moves, want):
        """want() -> (where, the row that must come now) or None at the end."""
        moves = list(moves)
        for _ in range(12):
            now = want(moves)
            if not now:
                break
            where, row = now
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
                return "the right edge doesn't fit", [next(m for m in ("U", "U'", "U2") if M.fits(M.run(m, self.st), M.pos("UR")))]
            if not self.fits("UB"):
                left = self.at(M.wanted(self.st, M.pos("UB"))) == "UL"
                return ("the back's edge is on the left", f"U' {SWAP} U".split()) if left else ("the back's edge is in front", f"{SWAP} U' {SWAP} U".split())
            return None if self.fits("UL") else ("left and front are swapped", SWAP.split())
        self.follow(stage, moves, want)

    def places(self, moves, stage):
        def want(left):
            home = [k for k in ("UFR", "UBR", "UBL", "UFL") if M.colours(self.st, M.pos(k)) == M.wanted(self.st, M.pos(k))]
            if len(home) == 4:
                return None
            if home and "UFR" not in home:
                turn = left[:1] if left and left[0][0] == "y" else ["y"]
                return "the corner that is in its place isn't at the front right", turn
            return (f"{len(home)} corner in its place" if home else "no corner in its place"), CYCLE.split()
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


def report(cube, way, holding, told):
    ref = Referee(M.run(f"{cube} {holding}"))
    for stage, moves in told:
        ref.judge(stage, moves)
    if not M.solved(ref.st):
        ref.fail("end", "after the last turn", [], "solved")
    print(f"\n{way}: {sum(ref.turns.values())} turns")
    for stage, name in NAMES.items():
        bad = [b for b in ref.bad if b[0] == stage]
        note = f"({ref.turns[stage]} turns)" if ref.turns.get(stage) else "" if stage == "end" else "(not needed for this cube)"
        print(f"  {'FAILED' if bad else 'passed'}  {name} {note}")
        for _, where, did, rule in bad:
            print(f"          {where}\n            told: {did}\n            rule: {rule}")
    return not ref.bad


if __name__ == "__main__":
    if not sys.argv[1:]:
        sys.exit(__doc__)
    cube = (sys.argv[2:] or [BOAZ])[0]
    ways = guide(cube) if sys.argv[1] == "guide" else app(sys.argv[1], [cube])[0]
    sys.exit(0 if all([report(cube, *w) for w in ways]) else 1)
