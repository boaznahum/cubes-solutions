"""How the barrel is, move after move: to write the words and outlines of a script.

    python3 trace.py [STEP ...]        # steps of solve.txt: 1a 1b 2a 2b 3; none = all
    python3 trace.py --case NAME ...   # cases of cases.txt

One line after each move: the eight places of the end edges and the four long places, as colour + where its flat side looks
(a long edge has none: "long"), then the corners that don't lie flat.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import solve_by_page as P  # noqa: E402

M = P.M
LINES = [l.split(" ", 1) for l in (pathlib.Path(__file__).parent / "solve.txt").read_text().splitlines()]


def look(st):
    r = P.Reader(st)
    see = lambda w: f"{w}:{r.colour(w)[:2]}-" + ("long" if r.shape(w) == "long edge" else r.flat_end_looks(w))
    bad = [f"{w}:{r.colour(w)[:2]}-{r.flat_end_looks(w)}" for w in map(M.name, M.CORNERS) if r.flat_end_looks(w) not in ("up", "down")]
    return "  ".join(see(w) for w in ("UF", "UL", "UB", "UR", "FL", "FR", "BR", "BL", "DF", "DL", "DB", "DR")) + "  | not flat: " + (" ".join(bad) or "none")


def case(name):
    """One case of cases.txt, move after move."""
    _, setup, moves = next(l.split(" | ") for l in (pathlib.Path(__file__).parent / "cases.txt").read_text().splitlines() if l.startswith(name + " |"))
    st = M.run(setup); print(f"== {name}: {moves}\nstart", look(st))
    for m in moves.split():
        st = M.run(m, st); print(f"{m:5}", look(st))


if __name__ == "__main__":
    if sys.argv[1:2] == ["--case"]:
        for c in sys.argv[2:]: case(c)
        sys.exit()
    st = M.start()
    for name, seq in LINES:
        st0, show = st, not sys.argv[1:] or name in sys.argv[1:]
        if name == "start":
            st = M.run(seq, st)
            if show: print("start", look(st))
            continue
        if show: print(f"== {name}: {seq}")
        for m in seq.split():
            st = M.run(m, st)
            if show: print(f"{m:5}", look(st))
    assert M.solved(st)
