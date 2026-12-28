"""Two swapped corners of the last layer and "the cycle twice": which versions work? (Boaz's own way, way B of guides/2x2/README.md)

Every version is played on the model of the guide, from every pair of swapped corners, over all holds. A version: hold,
the cycle (from any of its 8 starts, as written, backwards, mirrored), a turn of the top, the same cycle, a turn of the top.
    python3 tools/2x2/swap_test.py [PICTURE.svg]
"""
import importlib.util
import itertools
import pathlib
import sys
from collections import defaultdict

spec = importlib.util.spec_from_file_location("model2", pathlib.Path(__file__).resolve().parents[2] / "guides/2x2/model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
TOP, HOLDS, TURNS = m.TOP, ("", "y", "y2", "y'"), ("", "U", "U2", "U'")
PAIRS = {"+".join(p): p for p in itertools.combinations(TOP, 2)}
ACROSS = {"UFR+UBL", "UBR+UFL"}


def effect(seq, hold=""):
    """seq in a hold, the cube put back after it: {where a top corner was: where it is now}, yellow stays up, the lower layer stays."""
    back = {"": "", "y": "y'", "y2": "y2", "y'": "y"}[hold]
    st = m.run(f"{hold} {seq} {back}")
    home = {m.colours(m.SOLVED, m.pos(k)): k for k in TOP}
    goes = {home[m.colours(st, m.pos(k))]: k for k in TOP if m.colours(st, m.pos(k)) in home}
    up = sum(m.col(st, m.pos(k), m.NORMAL["U"]) == m.col(m.SOLVED, m.pos(k), m.NORMAL["U"]) for k in TOP)
    low = all(st[p] == m.SOLVED[p] for p in m.SOLVED if p[1] < 0)
    return goes, up, low


TURNED = {t: effect(t)[0] for t in TURNS}


def solves(goes, pair, last):
    """Two corners stand swapped; seq, then a last turn of the top: is each corner in its place?"""
    a, b = pair
    stands = {k: k for k in TOP} | {a: b, b: a}                       # the corner of place k stands at stands[k]
    return all(TURNED[last][goes[stands[k]]] == k for k in TOP)


def mirror(seq):
    """Left and right exchanged."""
    return " ".join({"R": "L", "L": "R"}.get(x[0], x[0]) + ("2" if x.endswith("2") else "" if x.endswith("'") else "'") for x in seq.split())


def show(name, seq):
    print(f"\n{name}\n  {seq}")
    for h in HOLDS:
        goes, up, low = effect(seq, h)
        assert low
        done = [f"{p}{' then ' + t if t else ' (no last turn)'}" for p, q in PAIRS.items() for t in TURNS if solves(goes, q, t)]
        print(f"  hold {h or '-':2}: puts right the swapped pair: {', '.join(done) or 'none'}; yellow stays up on {up} of 4")


def picture(out):
    """Both versions step by step, from above; a tick on each corner in its place."""
    sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "guides/2x2")]
    import figures as F
    C, S = m.CYCLE, m.SWAP_FRONT
    rows = [("Two swapped side by side, held at the left", f"U' {S} U", [("", "start"), (C, "the cycle"), ("U2", "U2"), (C, "the cycle"), ("U'", "U': all in place")]),
            ("Two swapped across, any hold", f"{S} U {S} U' {S}", [("", "start"), (C, "the cycle"), ("U'", "U'"), (C, "the cycle"), ("U2", "turn U until it fits: U2")])]
    f = F.Fig(1240, 640, "Two ways to swap two corners with the cycle twice")
    for i, (title, st, steps) in enumerate(rows):
        f.text(20, 34 + i * 315, title, 19, True, anchor="start")
        st = m.run(st)
        for k, (seq, name) in enumerate(steps):
            st = m.run(seq, st)
            f.text(130 + k * 245, 66 + i * 315, name, 15)
            F.top(f, st, 130 + k * 245, 170 + i * 315, good=[F.pos(c) for c in F.right(st)])
        assert len(F.right(st)) == 4
    f.text(20, 628, "The cycle: " + C.replace("'", "\u2032") + ".  Yellow turns on the corners; the next step of the guide puts that right.", 14, cls="muted", anchor="start")
    pathlib.Path(out).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f.w} {f.h}" width="{f.w}" height="{f.h}">{F.STYLE}<rect width="100%" height="100%" fill="#fff"/>' + "\n".join(f.p) + "</svg>")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        picture(sys.argv[1]); sys.exit()
    C = m.CYCLE
    show("Version 1: the cycle, U2, the cycle, U'", f"{C} U2 {C} U'")
    show("Version 2: the cycle, U', the cycle, U'", f"{C} U' {C} U'")
    show("For comparison, the Rubik's sequence", m.SWAP_FRONT)
    show("For comparison, our way A for a pair side by side: U, then the cycle", f"U {C}")          # U U at the beginning is U2

    print("\nAll kinds of the cycle: 8 starts, as written, backwards, mirrored, both; the same cycle twice; the middle turn; with any last turn")
    base = {"as written": C, "backwards": m.inverse(C), "mirrored": mirror(C), "mirrored, backwards": m.inverse(mirror(C))}
    kinds = {}
    for (n, s), k in itertools.product(base.items(), range(8)):
        l = s.split()
        kinds[n, k] = " ".join(l[k:] + l[:k])
    for mid in TURNS:
        good = defaultdict(set)
        for (kind, k), s in kinds.items():
            if not effect(s)[2] or len(effect(s)[0]) < 4:             # this start leaves the lower layer broken
                continue
            for h in HOLDS:
                goes, up, low = effect(f"{s} {mid} {s}", h)
                for p, q in PAIRS.items():
                    for t in TURNS:
                        if low and solves(goes, q, t):
                            good["across" if p in ACROSS else "side by side"].add((kind, k, h, p, t, up))
        text = "; ".join(f"{w}: {len(v)} versions, {len({x[3] for x in v})} pairs, last turn {sorted({x[4] or 'none' for x in v})}" for w, v in good.items())
        print(f"  {'middle ' + (mid or 'none'):12} {text or 'no version puts any pair right'}")
    print("  starts that keep the lower layer:", sorted({(n, k) for (n, k), s in kinds.items() if effect(s)[2]}))
