"""Computer model of the Star Square-1, used to check every sequence on the page.

Model (from a photo; see README.md "Assumptions"):
  - 12 pieces: 6 on top, 6 on the bottom, all the same 60-degree wedge.
  - Top positions 0-5, clockwise seen from above, starting at right-back:
        0 RB, 1 R, 2 RF, 3 LF, 4 L, 5 LB
    Bottom positions 6-11; position 6+i is directly under top position i.
  - U  = top layer one click (60 deg) clockwise, seen from above.
  - D  = bottom layer one click clockwise, seen from below.
  - /  = right half (top 0-2 and bottom 6-8) turned 180 deg about the
         left-right axis: top RB <-> bottom RF, R <-> R, RF <-> bottom RB.
  - The centre disc turns with every "/", so a sequence keeps the disc
    only if it has an even number of "/".
  - flip = turn the whole puzzle upside down, front and back trading places,
         so the right half stays on the right: top RB <-> bottom RF,
         R <-> R, RF <-> RB, LF <-> LB, L <-> L, LB <-> LF.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""

POS = ["RB", "R", "RF", "LF", "L", "LB"]
START = tuple(range(12))
SUFFIX = {"": 1, "2": 2, "3": 3, "2'": 4, "'": 5}


def turn_u(s, k):
    t = list(s[:6])
    t = t[-k:] + t[:-k]
    return tuple(t) + s[6:]


def turn_d(s, k):
    b = list(s[6:])
    b = b[k:] + b[:k]
    return s[:6] + tuple(b)


def slash(s):
    s = list(s)
    for a, b in ((0, 8), (1, 7), (2, 6)):
        s[a], s[b] = s[b], s[a]
    return tuple(s)


def flip(s):
    s = list(s)
    for a, b in ((0, 8), (1, 7), (2, 6), (3, 11), (4, 10), (5, 9)):
        s[a], s[b] = s[b], s[a]
    return tuple(s)


def run(seq, s=START):
    """Apply a move string such as "/ D / U' D' / U /"."""
    for m in seq.split():
        if m == "/":
            s = slash(s)
        elif m == "flip":
            s = flip(s)
        else:
            k = SUFFIX[m[1:]]
            s = turn_u(s, k) if m[0] == "U" else turn_d(s, k)
    return s


def invert(seq):
    """The move string that undoes seq."""
    inv = {k: m for m, k in SUFFIX.items()}
    out = []
    for m in reversed(seq.split()):
        out.append(m if m in ("/", "flip") else m[0] + inv[6 - SUFFIX[m[1:]]])
    return " ".join(out)


def name(i):
    return ("top " if i < 6 else "bottom ") + POS[i % 6]


def moved(s):
    """{position: piece now there} for every position that changed."""
    return {i: s[i] for i in range(12) if s[i] != i}


def describe(s):
    return ", ".join(f"{name(p)} -> {name(i)}" for i, p in moved(s).items())


# The sequences on the page and what each must do: {position: piece now there}.
A = "/ D / U' D' / U /"
P = "U' D / D2 / D' / U / D2 / D / D2 / D2 /"
CHECKS = {
    # one top piece (LB) goes down to bottom RF, one bottom piece (RB) comes up to top LF
    "/ U /": {3: 6, 4: 3, 5: 4, 6: 7, 7: 8, 8: 5},
    # A: swap top RF<->LF and bottom RF<->LF
    A: {2: 3, 3: 2, 8: 9, 9: 8},
    # top 3-cycles
    f"{A} U' {A} U": {2: 3, 3: 4, 4: 2},   # RF->L, L->LF, LF->RF
    f"{A} U {A} U'": {1: 3, 2: 1, 3: 2},   # R->RF, RF->LF, LF->R
    # bottom 3-cycles
    f"{A} D' {A} D": {7: 9, 8: 7, 9: 8},
    f"{A} D {A} D'": {8: 9, 9: 10, 10: 8},
    # parity: top RF <-> LF only
    P: {2: 3, 3: 2},
    # worked examples drawn on the page (figures.py starts each from run(invert(seq)))
    "U2 D' / U /": {0: 4, 1: 5, 2: 0, 3: 11, 4: 1, 5: 2, 8: 3, 9: 8, 10: 9, 11: 10},
    f"U' {A} U' {A} U U": {3: 4, 4: 5, 5: 3},       # setup U', 3-cycle, undo with U
    "D2": {6: 8, 7: 9, 8: 10, 9: 11, 10: 6, 11: 7},  # line up the layers
    f"flip U' {P} U flip": {10: 11, 11: 10},         # bottom-only parity, upside down
}

# Worked examples. The page shows the state run(invert(EX_...)) and solves it.
EX_STEP2 = "U2 D' / U /"
EX_STEP3 = f"U' {A} U' {A} U U"
EX_ALIGN = "D2"
EX_PARITY = f"flip U' {P} U flip"


def colours_ok(s):
    return all(p < 6 for p in s[:6])


def main():
    for seq, want in CHECKS.items():
        got = moved(run(seq))
        slices = seq.split().count("/")
        assert got == want, f"{seq}: got {got}, want {want}"
        assert slices % 2 == 0, f"{seq}: odd number of slices"
        print(f"ok  {seq:45s} {slices} x /  | {describe(run(seq))}")
    # practice claims on the page
    assert run(" ".join([f"{A} U' {A} U"] * 3)) == START
    assert run(f"{P} {P}") == START
    print("ok  (A U' A U) x3 = solved, P x2 = solved")
    # Step 2 example: wrong top piece at LF, wrong bottom piece at bottom LB;
    # U2 brings the first to top LB, D' brings the second to bottom RB.
    s = run(invert(EX_STEP2))
    assert [i for i in range(6) if s[i] >= 6] == [3] and [i for i in range(6, 12) if s[i] < 6] == [11]
    s = run("U2 D'", s)
    assert s[5] >= 6 and s[6] < 6
    assert colours_ok(run("/ U /", s))
    # Step 3 example: top LF, L, LB out of order; U' moves them to RF, LF, L.
    s = run(invert(EX_STEP3))
    assert moved(s) == {3: 5, 4: 3, 5: 4}
    assert set(run("U'", s)[2:5]) == {3, 4, 5}
    # Step 4: both layers swapped -> A once; bottom-only pair -> flip, P on top.
    assert run(A, run(A)) == START
    s = run(invert(EX_PARITY))
    assert moved(s) == {10: 11, 11: 10}
    # after flip U' the swapped pair sits at top RF and LF, ready for P
    t = run("flip U'", s)
    assert run(P, t) == run("flip U'")
    print("ok  worked examples")


if __name__ == "__main__":
    main()
