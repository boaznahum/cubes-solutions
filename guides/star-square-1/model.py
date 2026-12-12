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
    # beginner parity with A only: (A B) x5 swaps front RD <-> LD
    " ".join([f"{A} B"] * 5): {2: 3, 3: 2},
    # ... and a back pair: flip the puzzle first (same back-only case as the P example)
    "flip F' " + " ".join([f"{A} B"] * 5) + " F flip": {10: 11, 11: 10},
    # beginner Step 3 example rounds (3a: F setups; 3b: F and B setups)
    f"F2' {A} F2": {4: 5, 5: 4, 8: 9, 9: 8},
    f"F' {A} F": {3: 4, 4: 3, 8: 9, 9: 8},
    f"B {A} B'": {2: 3, 3: 2, 9: 10, 10: 9},
    f"F B {A} F' B'": {1: 2, 2: 1, 9: 10, 10: 9},
    f"F' B {A} F B'": {3: 4, 4: 3, 9: 10, 10: 9},
    # worked examples drawn on the page
    "F' F' B' / F / B2 B / F /": {0: 2, 1: 3, 2: 4, 3: 8, 4: 11, 6: 9, 7: 10, 8: 0, 9: 6, 10: 7, 11: 1},
    f"F' {A} F' {A} F F": {3: 4, 4: 5, 5: 3},       # setup F', 3-cycle, undo with F
    "B2": {6: 8, 7: 9, 8: 10, 9: 11, 10: 6, 11: 7},  # line up the layers
    f"flip F' {P} F flip": {10: 11, 11: 10},         # back-only parity, puzzle turned over
}

# Worked examples. Step 2 starts from a drawn state (blue front, green back):
# front RU and R are green; back RD and LU are blue (back seen from the front).
# The others start from run(invert(EX_...)).
# The / F / map starts from the bad state it fixes: green at front LU, blue at back RU.
S_STEP2_MAP = run("/ F' /")
EX_STEP2 = "F' F' B' / F / B2 B / F /"
EX_STEP2_SPLIT = ["F' F'", "B'", "/ F /", "B2 B", "/ F /"]   # the frames on the page
S_STEP2 = (6, 7, 2, 3, 4, 5, 8, 9, 0, 10, 11, 1)
EX_STEP3 = f"F' {A} F' {A} F F"
EX_ALIGN = "B2"
EX_PARITY = f"flip F' {P} F flip"
# Beginner Step 3 example: front 1 2 4 6 5 3 (numbers = home spot), back mixed.
S_STEP3B = (0, 1, 3, 5, 4, 2, 6, 8, 11, 10, 7, 9)
EX_3A = [f"F2' {A} F2", f"F' {A} F", A]
EX_3B = [f"B {A} B'", f"F B {A} F' B'", f"F' B {A} F B'"]
EX_3B_ALIGN = "F2'"


def colours_ok(s):
    return all(p < 6 for p in s[:6])


# ---------------------------------------------------------------- beginner Step 3
# The page's beginner method (Boaz's layout), done the way a person does it.
TURN = {0: "", 1: "{L}", 2: "{L}2", 3: "{L}3", 4: "{L}2'", 5: "{L}'"}


def turns(layer, k):
    return TURN[k % 6].format(L=layer)


def setup_a(i, j=None):
    """Bring front neighbours at i (and clockwise of it, i+1) to RD, LD with F; if j is given,
    bring back neighbours j, j+1 to back RD, LD with B; do A; turn both back."""
    k = (2 - i) % 6
    pre = [turns("F", k)]
    post = [turns("F", -k)]
    if j is not None:
        m = (j - 2) % 6
        pre.append(turns("B", m))
        post.append(turns("B", -m))
    return " ".join(x for x in pre + [A] + post if x)


def sort_front(s, spots, pair=None, log=None):
    """Fill the spots clockwise after the reference piece (the piece at RU), one neighbour swap
    at a time. pair: two back pieces to swap with every A (they are put at back RD, LD)."""
    ref = s[0]
    goal = list(START[:6] if ref < 6 else run("flip")[:6])   # the solved order, clockwise
    for k in range(1, spots + 1):
        want = goal[(goal.index(ref) + k) % 6]
        while s.index(want) != k:
            i = s.index(want) - 1                    # swap it with its anticlockwise neighbour
            j = None
            if pair:
                a, b = s.index(pair[0]) - 6, s.index(pair[1]) - 6
                j = a if (a + 1) % 6 == b else b
                assert (j + 1) % 6 in (a, b), "the pair must be neighbours"
            s = run(setup_a(i, j), s)
            if log is not None:
                log.append(setup_a(i, j))
    return s


def beginner_step3(s):
    """3a: front in order but the last two spots. 3b: flip, sort the other layer fully,
    every A also swapping the first layer's last two pieces. Returns the end state."""
    s = sort_front(s, 3)                             # spots 4 and 5 are left: right or swapped
    pair = (s[4], s[5])
    s = run("flip", s)
    return sort_front(s, 4, pair)


def same_up_to_turns(s, goal):
    return any(run(f"{turns('F', i)} {turns('B', j)}".strip(), s) == goal if (i or j) else s == goal
               for i in range(6) for j in range(6))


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
    # / F /: only front LU goes back and only back RU comes forward; F the wrong
    # way or two clicks sends a different front piece back (the page warns about this).
    def crossed(seq):
        t = run(seq)
        return sorted(name(p) for p in t[6:] if p < 6), sorted(name(p) for p in t[:6] if p >= 6)
    assert crossed("/ F /") == (["front LU"], ["back RU"])
    assert crossed("/ F' /")[0] != ["front LU"] and crossed("/ F2 /")[0] != ["front LU"]
    # the map picture: one green at front LU, one blue at back RU, the rest right; / F / fixes it
    s = S_STEP2_MAP
    assert [i for i in range(12) if (s[i] < 6) != (i < 6)] == [5, 6]
    assert run("/ F /", s) == START
    # Step 2 example: 2 wrong pieces in each layer; before each / F / a green is at
    # front LU and a blue at back RU; at the end each layer is one colour.
    assert " ".join(EX_STEP2_SPLIT) == EX_STEP2
    s = S_STEP2
    assert sum(p >= 6 for p in s[:6]) == 2 and sum(p < 6 for p in s[6:]) == 2
    for mv in EX_STEP2_SPLIT:
        if mv == "/ F /":
            assert s[5] >= 6 and s[6] < 6
        s = run(mv, s)
    assert colours_ok(s)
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
    # beginner Step 3 example: the rounds are what the method does; it ends solved
    log = []
    s = sort_front(S_STEP3B, 3, log=log)
    assert log == EX_3A and (s[4], s[5]) != (4, 5)       # last two left swapped
    pair, log = (s[4], s[5]), []
    s = sort_front(run("flip", s), 4, pair, log)
    assert log == EX_3B and run(EX_3B_ALIGN, s) == run("flip")
    print("ok  worked examples")
    # Beginner Step 3 on random puzzles with each layer one colour: it ends solved, or with
    # only the first layer's last two pieces swapped (now at the back, after the flip).
    import random
    rnd = random.Random(1)
    solved = run("flip")
    ends = {"solved": 0, "pair": 0}
    for _ in range(3000):
        f, b = list(range(6)), list(range(6, 12))
        rnd.shuffle(f); rnd.shuffle(b)
        s0 = tuple(f + b)
        s = sort_front(s0, 3)
        a, b2 = s[4], s[5]
        e = beginner_step3(s0)
        if same_up_to_turns(e, solved):
            ends["solved"] += 1
        else:
            t = list(e); i, j = t.index(a), t.index(b2); t[i], t[j] = t[j], t[i]
            assert i >= 6 and j >= 6 and same_up_to_turns(tuple(t), solved), "beginner Step 3 failed"
            ends["pair"] += 1
    assert ends["solved"] and ends["pair"]
    print(f"ok  beginner Step 3 on 3000 random puzzles: {ends['solved']} solved, "
          f"{ends['pair']} with only the first layer's last pair swapped")


if __name__ == "__main__":
    main()
