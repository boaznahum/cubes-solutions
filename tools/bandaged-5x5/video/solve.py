"""Writes solve.txt: one whole solve, scramble to solved, for the story video (make.py's "play").

    python3 solve.py [scramble number]     # default 344; scramble full:1:<number> of solve_test.py

Follows the guide with only its own sequences (solve_test.py); step 2 as the page says: the first
picture from the top that matches with its red outlines clear. One line per step; every turn checked.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "bandaged-5x5"))
NUM = int(sys.argv[1]) if len(sys.argv) > 1 else 344
sys.argv = sys.argv[:1]
import model as m  # noqa: E402
import solve_test as T  # noqa: E402

YS = ["", "y", "y2", "y'"]


class Rec(T.Run):
    log = ""

    def play(self, seq, *a, **k):
        super().play(seq, *a, **k)
        self.log = T.join(self.log, seq)

    def turn(self, seq):
        super().turn(seq)
        self.log = T.join(self.log, seq)


def beginner(r, stages, ok, over=False):
    """The beginner guide's moves, two-layer. over: the cube is already turned over (HOLD5B) and stays so."""
    st = m.run(m.HOLD5B, r.st) if over else r.st        # the solver itself starts with yellow on top
    seq = T.beginner_moves(st, stages)
    if over:                               # it turns the cube over first: from here only a y is needed
        toks = seq.split()
        n = next(i for i, t in enumerate(toks) if t[0] not in "xyz")
        held = m.run(" ".join(toks[:n]), st)
        seq = T.join(next(y for y in YS if m.run(y, r.st) == held), " ".join(toks[n:]))
    r.st = m.run(seq, r.st, m.BARS, check=True)
    r.log = T.join(r.log, seq)
    r.turn(next(t for t in (YS if over else m.WHOLE_TURNS) if ok(m.run(t, r.st))))


def step2(r):
    while T.down(r.st):
        found = {}
        for cid, seq in T.candidates(r.st, "2"):
            if m.legal(seq, r.st, m.BARS):
                found.setdefault(cid, []).append(seq)
        for num, kind, _, opts in m.STEP2_LIST:
            ok = [(len(s.split()), s, c) for c, _, _ in opts for s in found.get(c, ())
                  if (len(T.down(m.run(s, r.st))) < len(T.down(r.st))) == (kind == "up")]
            if ok:
                _, s, c = min(ok)
                r.play(s, "2", [c])
                print("  step 2: Picture", num)
                break
        else:
            sys.exit("step 2: no picture fits")


def tidy(seq):
    """Join turns of the same layer that follow each other (y' y2 -> y, Dw Dw -> Dw2)."""
    out = []
    for t in seq.split():
        base, n = t.rstrip("'2"), {"": 1, "2": 2, "'": 3}[t[len(t.rstrip("'2")):]]
        if out and out[-1][0] == base:
            n = (n + out.pop()[1]) % 4
        if n:
            out.append((base, n))
    return " ".join(b + ["", "", "2", "'"][n] for b, n in out)


if __name__ == "__main__":
    r = Rec(T.make("full", 1, NUM))
    T.hold_by_centres(r)
    st, lines = r.st, [f"start full:1:{NUM} {r.log}".rstrip()]
    over = lambda q: q.turn(m.HOLD5B)  # noqa: E731  (the cube turned over: yellow at the bottom)
    for name, f in [("1", lambda q: beginner(q, ["cross", "corners"], T.yellow_ok)), ("2", step2), ("3", T.step3),
                    ("4", T.step5a), ("over", over),
                    ("5", lambda q: beginner(q, ["solve"], lambda st: m.frame_ok(m.run(m.HOLD5B, st)), True)),
                    ("6a", T.step5b), ("6b", T.step5c), ("6c", T.step5d)]:
        r.log = ""
        f(r)
        seq = tidy(r.log)
        st = m.run(seq, st, m.BARS, check=True)
        assert st == r.st, name
        print(name, sum(t[0] not in "xyz" for t in seq.split()), "turns")
        lines.append(f"{name} {seq}")
    assert m.solved(st)
    with open(os.path.join(HERE, "solve.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
