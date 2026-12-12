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
  - H  = back layer one click clockwise, AS SEEN FROM THE FRONT (where you sit).
         The page writes every back turn this way, so every turn is seen from the front.
  - B  = back layer one click clockwise seen from the back (the 3x3 meaning): B = H'.
         The page uses only H; run() still accepts B so the two can be checked against
         each other.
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
    """Apply a move string such as "/ H' / F' H / F /"."""
    for m in seq.split():
        if m == "/":
            s = slash(s)
        elif m == "flip":
            s = flip(s)
        elif m[0] in "FBH":
            k = SUFFIX[m[1:]]
            if m[0] == "F":
                s = turn_f(s, k)
            elif m[0] == "B":
                s = turn_b(s, k)
            else:                                   # H = B': clockwise as seen from the front
                s = turn_b(s, (6 - k) % 6)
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
A = "/ H' / F' H / F /"
P = "F' H' / H2' / H / F / H2' / H' / H2' / H2' /"
CHECKS = {
    # one front piece (LU) goes to the back at RD, one back piece (RU) comes to the front at LD
    "/ F /": {3: 6, 4: 3, 5: 4, 6: 7, 7: 8, 8: 5},
    # A: swap front RD<->LD and back RD<->LD
    A: {2: 3, 3: 2, 8: 9, 9: 8},
    # front 3-cycles
    f"{A} F' {A} F": {2: 3, 3: 4, 4: 2},   # RD->L, L->LD, LD->RD
    f"{A} F {A} F'": {1: 3, 2: 1, 3: 2},   # R->RD, RD->LD, LD->R
    # back 3-cycles
    f"{A} H {A} H'": {7: 9, 8: 7, 9: 8},
    f"{A} H' {A} H": {8: 9, 9: 10, 10: 8},
    # parity: front RD <-> LD only
    P: {2: 3, 3: 2},
    # beginner parity with A only: (A H') x5 swaps front RD <-> LD
    " ".join([f"{A} H'"] * 5): {2: 3, 3: 2},
    # ... and a back pair: flip the puzzle first (same back-only case as the P example)
    "flip F' " + " ".join([f"{A} H'"] * 5) + " F flip": {10: 11, 11: 10},
    # beginner Step 3 example rounds (3a: F setups; 3b: F and H setups)
    f"F2' {A} F2": {4: 5, 5: 4, 8: 9, 9: 8},
    f"F' {A} F": {3: 4, 4: 3, 8: 9, 9: 8},
    f"H' {A} H": {2: 3, 3: 2, 9: 10, 10: 9},
    f"F H' {A} F' H": {1: 2, 2: 1, 9: 10, 10: 9},
    f"F' H' {A} F H": {3: 4, 4: 3, 9: 10, 10: 9},
    # worked examples drawn on the page
    "F' F' H / F / H3 / F /": {0: 2, 1: 3, 2: 4, 3: 8, 4: 11, 6: 9, 7: 10, 8: 0, 9: 6, 10: 7, 11: 1},
    f"F' {A} F' {A} F F": {3: 4, 4: 5, 5: 3},       # setup F', 3-cycle, undo with F
    "H2'": {6: 8, 7: 9, 8: 10, 9: 11, 10: 6, 11: 7},  # line up the layers
    f"flip F' {P} F flip": {10: 11, 11: 10},         # back-only parity, puzzle turned over
    # advanced example rounds: F setup (not undone), then a 3-cycle
    f"F2 {A} F' {A} F": {0: 4, 1: 5, 2: 1, 3: 2, 4: 0, 5: 3},
    f"F2' {A} F {A} F'": {0: 2, 1: 5, 2: 3, 3: 4, 4: 0, 5: 1},
}

# Worked examples. Step 2 starts from a drawn state (blue front, green back):
# front RU and R are green; back RD and LU are blue (back seen from the front).
# The others start from run(invert(EX_...)).
# The / F / map starts from the bad state it fixes: green at front LU, blue at back RU.
S_STEP2_MAP = run("/ F' /")
EX_STEP2 = "F' F' H / F / H3 / F /"
EX_STEP2_SPLIT = ["F' F'", "H", "/ F /", "H3", "/ F /"]   # the frames on the page
S_STEP2 = (6, 7, 2, 3, 4, 5, 8, 9, 0, 10, 11, 1)
EX_STEP3 = f"F' {A} F' {A} F F"
EX_ALIGN = "H2'"
EX_PARITY = f"flip F' {P} F flip"
# Beginner Step 3 example: front 1 2 4 6 5 3 (numbers = home spot), back mixed.
S_STEP3B = (0, 1, 3, 5, 4, 2, 6, 8, 11, 10, 7, 9)
EX_3A = [f"F2' {A} F2", f"F' {A} F", A]
EX_3B = [f"H' {A} H", f"F H' {A} F' H", f"F' H' {A} F H"]
EX_3B_ALIGN = "F2'"
# Advanced Step 3 example (front layer): 1 6 5 4 2 3 clockwise from RU. Block = 2 3 (at L, LU).
# Round 1: 4 is at LD, its spot is 3 steps back: C_TWO. Round 2: F2, then 5 at LD is one step
# from its spot: C_ONE. Round 3: F2', 6 at LD is two steps from its spot: C_TWO. Ends in order.
S_ADV = (0, 5, 4, 3, 1, 2) + START[6:]
EX_ADV = ["C_TWO", "F2 C_ONE", "F2' C_TWO"]
EX_ADV_CASES = ["farther: jumps two closer", "one step", "two steps"]


def colours_ok(s):
    return all(p < 6 for p in s[:6])


# ---------------------------------------------------------------- beginner Step 3
# The page's beginner method (Boaz's layout), done the way a person does it.
TURN = {0: "", 1: "{L}", 2: "{L}2", 3: "{L}3", 4: "{L}2'", 5: "{L}'"}


def turns(layer, k):
    return TURN[k % 6].format(L=layer)


def setup_a(i, j=None):
    """Bring front neighbours at i (and clockwise of it, i+1) to RD, LD with F; if j is given,
    bring back neighbours j, j+1 to back RD, LD with H; do A; turn both back."""
    k = (2 - i) % 6
    pre = [turns("F", k)]
    post = [turns("F", -k)]
    if j is not None:
        m = (j - 2) % 6
        pre.append(turns("H", -m))                  # m clicks of B = -m clicks of H
        post.append(turns("H", m))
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


C_ONE = f"{A} F' {A} F"      # 3-cycle on RD, LD, L: LD -> RD, L -> LD, RD -> L  (piece at LD moves one step back)
C_TWO = f"{A} F {A} F'"      # 3-cycle on R, RD, LD: LD -> R, R -> RD, RD -> LD  (piece at LD jumps two steps back)


def run_start(s):
    """Front position where the longest run of pieces in order starts (first one, clockwise from RU)."""
    goal = list(START[:6] if s[0] < 6 else run("flip")[:6])
    nxt = lambda piece: goal[(goal.index(piece) + 1) % 6]
    best, at = -1, 0
    for r in range(6):
        n = 0
        while n < 5 and s[(r + n + 1) % 6] == nxt(s[(r + n) % 6]):
            n += 1
        if n > best:
            best, at = n, r
    return at, best + 1


def cycle_sort_front(s, log=None):
    """Advanced Step 3 on the front layer, the rule on the page:
    the longest run in order is the sorted block. Take the piece that belongs right after it
    (clockwise), turn F so it sits at LD. Its spot is now at RD: C_ONE. At R: C_TWO.
    Farther back: C_TWO anyway (it jumps two steps closer), then look again.
    Stop when the block has 4 pieces. F turns are never undone: they don't matter for the order."""
    goal = list(START[:6] if s[0] < 6 else run("flip")[:6])
    r, size = run_start(s)
    block = [s[(r + i) % 6] for i in range(size)]
    while len(block) < 4:
        want = goal[(goal.index(block[-1]) + 1) % 6]
        k = (3 - s.index(want)) % 6                      # F clicks that bring it to LD
        s = run(turns("F", k), s) if k else s
        spot = (s.index(block[-1]) + 1) % 6               # where it belongs, after the block
        seq = C_ONE if spot == 2 else C_TWO              # spot at RD: one step; R or farther: two
        before = s
        s = run(seq, s)
        assert s[6:] == before[6:], "a 3-cycle moved the back layer"
        assert all(s.index(b) == before.index(b) for b in block), "a 3-cycle moved the sorted block"
        if log is not None:
            log.append(" ".join(x for x in (turns("F", k), "C_ONE" if seq == C_ONE else "C_TWO") if x))
        while len(block) < 6 and s[(s.index(block[-1]) + 1) % 6] == goal[(goal.index(block[-1]) + 1) % 6]:
            block.append(s[(s.index(block[-1]) + 1) % 6])
    return s


def adv_round(r):
    """A logged round such as "F2 C_ONE" as moves."""
    return r.replace("C_ONE", C_ONE).replace("C_TWO", C_TWO)


def advanced_step3(s, log=None):
    """Sort the front with 3-cycles, flip, sort the new front the same way, flip back."""
    s = cycle_sort_front(s, log)
    s = run("flip", s)
    if log is not None:
        log.append("flip")
    s = cycle_sort_front(s, log)
    return run("flip", s)


def same_up_to_turns(s, goal):
    return any(run(f"{turns('F', i)} {turns('H', j)}".strip(), s) == goal if (i or j) else s == goal
               for i in range(6) for j in range(6))


def main():
    for seq, want in CHECKS.items():
        got = moved(run(seq))
        slices = seq.split().count("/")
        assert got == want, f"{seq}: got {got}, want {want}"
        assert slices % 2 == 0, f"{seq}: odd number of slices"
        print(f"ok  {seq:45s} {slices} x /  | {describe(run(seq))}")
    # H = B' everywhere: each sequence, rewritten with B, must give the same result
    to_b = {"H": "B'", "H'": "B", "H2": "B2'", "H2'": "B2", "H3": "B3"}
    for seq in CHECKS:
        assert "B" not in seq.split(), f"{seq}: the page writes back turns as H"
        b = " ".join(to_b.get(m, m) for m in seq.split())
        assert run(b) == run(seq), f"{seq}: H and B forms differ"
    assert run("H") == run("B'") and run("H B") == START
    print("ok  every sequence uses H (= B'); its B form does the same")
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
    # advanced example: the rounds are what the rule does, and it ends with the front in order
    log = []
    s = cycle_sort_front(S_ADV, log)
    assert log == EX_ADV, log
    assert same_up_to_turns(s, START) and s[6:] == START[6:]
    for r in EX_ADV:
        assert adv_round(r) in CHECKS or adv_round(r) in (C_ONE, C_TWO), r
    # advanced Step 3 (the rule; asserts inside: block and other layer never move) on random
    # puzzles: each layer ends in order or with one neighbour pair swapped; count A's
    cases, n_a, worst = {}, 0, 0
    for _ in range(3000):
        f, b = list(range(6)), list(range(6, 12))
        rnd.shuffle(f); rnd.shuffle(b)
        log = []
        e = advanced_step3(tuple(f + b), log)
        key = tuple(same_up_to_turns(x, START) for x in (e[:6] + START[6:], START[:6] + e[6:]))
        if key == (False, False):      # case 4: a pair in each layer, A once fixes both
            ok = False
            for i in range(6):
                for j in range(6):
                    if same_up_to_turns(run(f"{turns('F', i)} {turns('H', j)} {A}".strip(), e), START):
                        ok = True
            assert ok, "two pairs not fixed by one A"
        elif key != (True, True):      # cases 2 and 3: one neighbour pair in one layer, the Step 4 end
            off = 0 if not key[0] else 6
            fixes = 0
            for k in range(6):
                u = list(e); a, b = off + k, off + (k + 1) % 6
                u[a], u[b] = u[b], u[a]
                fixes += same_up_to_turns(tuple(u), START)
            assert fixes, "one layer ended with more than one swapped pair"
        cases[key] = cases.get(key, 0) + 1
        a = 2 * sum(1 for x in log if "C_" in x)
        n_a += a; worst = max(worst, a)
    print(f"ok  advanced Step 3 on 3000 random puzzles: A's average {n_a / 3000:.1f}, most {worst}; "
          f"both in order {cases[(True, True)]}, one pair {cases[(True, False)] + cases[(False, True)]}, "
          f"a pair in each layer {cases[(False, False)]}")


if __name__ == "__main__":
    main()
