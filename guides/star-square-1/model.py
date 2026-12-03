"""Computer model of the Star Square-1, used to check every sequence on the page.

How it is held (see the page, "How to hold it"): the star face points at you,
the slice line runs up and down, and the slice turns the right half.

Model (from a photo; see README.md "Assumptions"):
  - 12 pieces: 6 in the front layer (the star face), 6 in the back layer,
    all the same 60-degree wedge.
  - Front positions 0-5, clockwise seen from the front, starting at right-up:
        0 RU, 1 R, 2 RD, 3 LD, 4 L, 5 LU
    Back positions 6-11; position 6+i is directly behind front position i.
  - F  = front layer one click (60 deg) clockwise, seen from the front.
  - B  = back layer one click clockwise, seen from the back
         (so it looks anticlockwise from where you sit).
  - /  = right half (front 0-2 and back 6-8) turned 180 deg about the
         left-right axis: front RU <-> back RD, R <-> R, RD <-> back RU.
  - The centre disc turns with every "/", so a sequence keeps the disc
    only if it has an even number of "/".
  - flip = turn the whole puzzle over, top edge towards you, so the back layer
         faces you and the right half stays on the right: front RU <-> back RD,
         R <-> R, RD <-> RU, LD <-> LU, L <-> L, LU <-> LD.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""

POS = ["RU", "R", "RD", "LD", "L", "LU"]
START = tuple(range(12))
SUFFIX = {"": 1, "2": 2, "3": 3, "2'": 4, "'": 5}


def turn_f(s, k):
    t = list(s[:6])
    t = t[-k:] + t[:-k]
    return tuple(t) + s[6:]


def turn_b(s, k):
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
    """Apply a move string such as "/ B / F' B' / F /"."""
    for m in seq.split():
        if m == "/":
            s = slash(s)
        elif m == "flip":
            s = flip(s)
        elif m[0] in "FB":
            k = SUFFIX[m[1:]]
            s = turn_f(s, k) if m[0] == "F" else turn_b(s, k)
        else:
            raise ValueError(f"unknown move {m!r}")
    return s


def invert(seq):
    """The move string that undoes seq."""
    inv = {k: m for m, k in SUFFIX.items()}
    out = []
    for m in reversed(seq.split()):
        out.append(m if m in ("/", "flip") else m[0] + inv[6 - SUFFIX[m[1:]]])
    return " ".join(out)


def name(i):
    return ("front " if i < 6 else "back ") + POS[i % 6]


def moved(s):
    """{position: piece now there} for every position that changed."""
    return {i: s[i] for i in range(12) if s[i] != i}


def describe(s):
    return ", ".join(f"{name(p)} -> {name(i)}" for i, p in moved(s).items())


# The sequences on the page and what each must do: {position: piece now there}.
A = "/ B / F' B' / F /"
P = "F' B / B2 / B' / F / B2 / B / B2 / B2 /"
CHECKS = {
    # one front piece (LU) goes to the back at RD, one back piece (RU) comes to the front at LD
    "/ F /": {3: 6, 4: 3, 5: 4, 6: 7, 7: 8, 8: 5},
    # A: swap front RD<->LD and back RD<->LD
    A: {2: 3, 3: 2, 8: 9, 9: 8},
    # front 3-cycles
    f"{A} F' {A} F": {2: 3, 3: 4, 4: 2},   # RD->L, L->LD, LD->RD
    f"{A} F {A} F'": {1: 3, 2: 1, 3: 2},   # R->RD, RD->LD, LD->R
    # back 3-cycles
    f"{A} B' {A} B": {7: 9, 8: 7, 9: 8},
    f"{A} B {A} B'": {8: 9, 9: 10, 10: 8},
    # parity: front RD <-> LD only
    P: {2: 3, 3: 2},
    # worked examples drawn on the page (figures.py starts each from run(invert(seq)))
    "F2 B' / F /": {0: 4, 1: 5, 2: 0, 3: 11, 4: 1, 5: 2, 8: 3, 9: 8, 10: 9, 11: 10},
    f"F' {A} F' {A} F F": {3: 4, 4: 5, 5: 3},       # setup F', 3-cycle, undo with F
    "B2": {6: 8, 7: 9, 8: 10, 9: 11, 10: 6, 11: 7},  # line up the layers
    f"flip F' {P} F flip": {10: 11, 11: 10},         # back-only parity, puzzle turned over
}

# Worked examples. The page shows the state run(invert(EX_...)) and solves it.
EX_STEP2 = "F2 B' / F /"
EX_STEP3 = f"F' {A} F' {A} F F"
EX_ALIGN = "B2"
EX_PARITY = f"flip F' {P} F flip"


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
    assert run(" ".join([f"{A} F' {A} F"] * 3)) == START
    assert run(f"{P} {P}") == START
    print("ok  (A F' A F) x3 = solved, P x2 = solved")
    # Step 2 example: wrong front piece at LD, wrong back piece at back LU;
    # F2 brings the first to front LU, B' brings the second to back RU.
    s = run(invert(EX_STEP2))
    assert [i for i in range(6) if s[i] >= 6] == [3] and [i for i in range(6, 12) if s[i] < 6] == [11]
    s = run("F2 B'", s)
    assert s[5] >= 6 and s[6] < 6
    assert colours_ok(run("/ F /", s))
    # Step 3 example: front LD, L, LU out of order; F' moves them to RD, LD, L.
    s = run(invert(EX_STEP3))
    assert moved(s) == {3: 5, 4: 3, 5: 4}
    assert set(run("F'", s)[2:5]) == {3, 4, 5}
    # Step 4: both layers swapped -> A once; back-only pair -> flip, P on the front.
    assert run(A, run(A)) == START
    s = run(invert(EX_PARITY))
    assert moved(s) == {10: 11, 11: 10}
    # after flip F' the swapped pair sits at front RD and LD, ready for P
    t = run("flip F'", s)
    assert run(P, t) == run("flip F'")
    print("ok  worked examples")


if __name__ == "__main__":
    main()
