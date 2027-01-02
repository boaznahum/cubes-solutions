"""Writes solve.txt: one whole solve, mixed to solved, for the Redi Barrel videos.

    python3 solve.py 12           # the solve of scramble number 12
    python3 solve.py --pick       # 20 seconds: the scrambles with a short solve that meets many cases of the page

The moves are the page's own method (the reader in ../solve_by_page.py). One line for each step; the end is checked on the model.
Every step begins and ends with the same two colours in front: blue and red, and after the barrel is turned over red and blue, as in
the guide's pictures. So each goal picture is the barrel of that moment, and nothing jumps.
"""
import multiprocessing, pathlib, random, sys, time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import solve_by_page as P  # noqa: E402

M = P.M


def scramble(num):
    """16 turns, the whole barrel turned between them, and back at the end."""
    r, out, y = random.Random(num), [], 0
    for k in range(4):
        last = ""
        for _ in range(4):
            last = r.choice([c for c in "1234" if c != last])
            out.append(last + r.choice(["", "i"]))
        out.append("y")
    return " ".join(out)


def tidy(moves):
    """Four quarter turns of the whole barrel that follow each other are none."""
    out = []
    for m in moves:
        out.append(m)
        if out[-4:] == ["y"] * 4: del out[-4:]
    return out


def front(st): return M.COLOUR[M.at(st, M.place("UFL"))]


def solve(num):
    """[(step, moves)] and the cases that came."""
    st, out, met = M.run(scramble(num)), [], []
    for name, part in (("1a", lambda r: P.flat_corners(r, 1)), ("1b", edges_of_first_end), ("over", lambda r: r.do("flip")),
                       ("2a", lambda r: P.flat_corners(r, 2)), ("2b", P.long_edges), ("3", P.last_end)):
        r = P.Reader(st); hold = front(st)
        part(r)
        moves = " ".join(r.log).split()
        if name != "over":
            while front(M.run(" ".join(moves), st)) != hold: moves.append("y")
        moves = tidy(moves)
        st = M.run(" ".join(moves), st)
        assert front(st) == ("red" if name in ("over", "2a", "2b", "3") else "blue")
        out.append((name, moves)); met += [c for c in r.met for _ in range(r.met[c])]
    assert M.solved(st) and M.solved(M.run(" ".join([scramble(num)] + [m for _, q in out for m in q])))
    return out, met


def edges_of_first_end(r): P.first_end(r)                    # the corners lie flat already: it only looks at them


def corner_turns(moves): return sum(m[0].isdigit() for m in moves)


def pick(first):
    until, best, num = time.time() + 18, [], first
    while time.time() < until:
        steps, met = solve(num)
        n = [corner_turns(q) for _, q in steps]
        cases = {c for c in met if "already" not in c and c != "1 corner turned" and c != "2 corner turned"}
        if met.count("1 edge in the long place under it") < 2 or n[0] < 2 or n[3] < 1 or sum(n) > 46: num += 4; continue    # each step shows its work
        best = sorted(best + [(sum(n) - 7 * len(cases), sum(n), num, n, sorted(cases))])[:4]
        num += 4
    return best


if __name__ == "__main__":
    if sys.argv[1:] == ["--pick"]:
        with multiprocessing.Pool(4) as pool:
            for _, total, num, n, cases in sorted(sum(pool.map(pick, range(4)), []))[:8]:
                print(f"scramble {num}: {total} turns, by step {n}\n   " + "; ".join(cases))
        sys.exit()
    steps, met = solve(int(sys.argv[1]))
    (HERE / "solve.txt").write_text(f"start {scramble(int(sys.argv[1]))}\n" + "".join(f"{k} {' '.join(q)}\n" for k, q in steps))
    print("wrote solve.txt:", ", ".join(f"{k}: {corner_turns(q)} turns" for k, q in steps), "| cases:", "; ".join(met))
