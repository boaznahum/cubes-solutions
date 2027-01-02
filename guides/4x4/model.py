"""Computer model of the 4x4, used to check every sequence on the page.

The cube itself, the letters of the moves and the names of the places are the ones of guides/big-cubes/model.py; nothing of it is
written here again. Here: what the sequences of this page do, and that nothing else moves.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong, or if the page has a sequence that isn't in CHECKS)"""
import importlib.util, itertools, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('big_cubes_model', os.path.join(HERE, '../big-cubes/model.py'))
big = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(big)
flat, inverse, FLIP, PAIR, FLIPPED, FLIPPED_LONG = big.flat, big.inverse, big.FLIP, big.PAIR, big.SIMPLE, big.CLEAN

SWAP = "r2 U2 r2 Uw2 r2 Uw2 U2"                         # special case B; cubesolve, CornerSwapParity.py:89-116, the last U2 from Ruwix
CORNERS = "U R U' L' U R' U' L"                         # the 3x3 guide, step 5
SIDES = "R U R' U R U2 R' U"                            # the 3x3 guide, step 4b
YELLOW_UP = "F U R U' R' F'"                            # the 3x3 guide, step 4a
TWIST = "R' D' R D"                                     # the 3x3 guide, step 6
# only to make the cubes on which case B is tried; not on the page (CornerSwapParity.py:286-330 and 334-393)
DIAGONAL = "Rw2 f2 U2 Fw2 U' Rw2 U2 Fw2 U Fw2 R2 U2 F2 Rw2 U"
NEIGHBOURS = "z r2 U2 R' U2 R' U2 R x U2 Rw2 U2 B2 L U2 L' U2 Rw2 U2 z' y'"
TOP = ('UFR', 'UFL', 'UBL', 'UBR')


def cube(moves=''): return big.Cube(4).play(moves)


def exactly(**want):
    """These places get their pieces from these places ('turned': the same piece, turned), and no other piece moves. Centre pieces may
    change places inside their own face: nobody can see that."""
    def right(c):
        m = c.moved(); m.pop('centre', None)
        return c.same_colour() and dict(m) == want
    return right


def only_top(c):
    """No centre changes its colour, no pair comes apart, and every piece that moves is in the last layer."""
    return c.same_colour() and not c.broken() and all(p[0] == 'U' for k, v in c.moved().items() if k != 'centre' for p in v)


def sides_swapped(c):
    """The front and the left pair of the cross change places, the back and the right one stay, and nothing below moves."""
    w = c.moved()['wing']; return only_top(c) and {(k[:2], v[:2]) for k, v in w.items()} == {('UF', 'UL'), ('UL', 'UF')}


def twists(c):
    """Once is a part of it. Twice: of the last layer only the corner at the front right has changed, turned in its place. Six times: nothing."""
    two, six = cube(f"{TWIST} " * 2), cube(f"{TWIST} " * 6)
    return bool(c.moved()) and [(k, p) for k, v in two.moved().items() for p in v if p[0] == 'U'] == [('corner', 'UFR')] \
        and two.moved()['corner']['UFR'] == 'turned' and not any(six.moved().values())


CHECKS = [  # name, moves, what it must do
    ("centres, easy: a row of the bottom to the front", "l' F2 l", big.row),
    ("centres, from the bottom: three pieces, nothing else", "l' F r F' l F r' F'", big.cycle('centre', "D(2,3)>F(2,3)>D(3,3)")),
    ("centres, from the top: three pieces, nothing else", "l F r' F' l' F r F'", big.cycle('centre', "U(2,2)>F(2,3)>U(3,2)")),
    ("pairs: slice, flip, slice back", PAIR, big.pair(2)),
    ("pairs: the flip alone", FLIP, big.flip),
    ("case A: four pairs come apart; corners and centres stay", FLIPPED, big.opens_four(2)),
    ("case A, long: only the top front pair turns over", FLIPPED_LONG, exactly(wing={'UF.2': 'UF.3', 'UF.3': 'UF.2'})),
    ("case B: top front and top back pair, nothing else", SWAP,
     exactly(wing={'UF.2': 'UB.3', 'UF.3': 'UB.2', 'UB.2': 'UF.3', 'UB.3': 'UF.2'})),
    ("the 3x3 guide's step 4a: only the last layer", YELLOW_UP, lambda c: only_top(c) and bool(c.moved())),
    ("the 3x3 guide's step 6: twice turns one corner", TWIST, twists),
    ("the 3x3 guide's step 4b: front and left pair", SIDES, sides_swapped),
    ("the 3x3 guide's step 5: three corners, nothing else", CORNERS,
     exactly(corner={'UFL': 'UBL', 'UBR': 'UFL', 'UBL': 'UBR'})),
]


def odd(c, kind):
    """Is the order of these pieces an odd one? (An odd number of swaps.)"""
    come = c.moved()[kind]; seen, swaps = set(), 0
    for a in come:
        if come[a] == 'turned' or a in seen: continue
        k = 0
        while a not in seen: seen.add(a); a = come[a]; k += 1
        swaps += k - 1
    return swaps % 2 == 1


def in_place(c): return sum(c.moved()['corner'].get(p, 'turned') == 'turned' for p in TOP)


def corner_step(hold, order):
    """Plays the corner sequence once, held with `hold`, on an order of the top corners {place: piece}."""
    m = cube(f"{hold} {CORNERS} {inverse(hold)}").moved()['corner']
    return {p: order[m.get(p, p)] for p in TOP}


def none_in_place():
    """No corner in its place: the sequence once or twice, always held the same way, brings one or two home. All such orders, all holds."""
    most = 0
    for pieces in itertools.permutations(TOP):
        start = dict(zip(TOP, pieces))
        if any(p == q for p, q in start.items()): continue
        for hold in ('', 'y', 'y2', "y'"):
            order, times = start, 0
            while not any(p == q for p, q in order.items()):
                order = corner_step(hold, order); times += 1
                assert times <= 2, (start, hold)
            assert sum(p == q for p, q in order.items()) in (1, 2), (start, hold)
            most = max(most, times)
    return most


def side_colours(c):
    """The 3x3 guide's step 4b, by its text."""
    at = lambda place: c.moved()['wing'].get(place + '.2', place)[:2]
    for _ in range(4):
        if at('UR') == 'UR': break
        c.play('U')
    assert at('UR') == 'UR'
    if at('UL') == 'UB': c.play(f"U' {SIDES} U")
    elif at('UF') == 'UB': c.play(f"{SIDES} U' {SIDES} U")
    if at('UF') == 'UL': c.play(SIDES)
    assert not c.moved()['wing'], 'the cross is not home'


def case_b():
    """Just two corners in their places, every such pair, any side in front: case B, then steps 4b and 5 by their text. Every corner comes
    to its place, and nothing below the last layer has moved."""
    pairs, tried = set(), 0
    for two, y, hold in itertools.product((DIAGONAL, NEIGHBOURS), ('', 'y', 'y2', "y'"), ('', 'y', 'y2', "y'")):
        c = cube(f"{y} {two} {inverse(y)}"); assert in_place(c) == 2 and only_top(c) and not c.moved()['wing']
        pairs.add(frozenset(c.moved()['corner']))
        c.play(f"{hold} {SWAP} {inverse(hold)}"); side_colours(c)
        assert in_place(c) != 2, 'case B again'
        if in_place(c) == 0: c.play(CORNERS)
        if in_place(c) != 4:
            assert in_place(c) == 1
            home = next(p for p in TOP if c.moved()['corner'].get(p, 'turned') == 'turned')
            y2 = {'UFR': '', 'UBR': 'y', 'UBL': 'y2', 'UFL': "y'"}[home]    # turn the whole cube until it is at the front right
            for _ in range(2):
                if in_place(c) != 4: c.play(f"{y2} {CORNERS} {inverse(y2)}")
        assert in_place(c) == 4 and only_top(c) and not c.moved()['wing']; tried += 1
    assert len(pairs) == 6
    return tried


def page_sequences():
    """Every sequence of two moves or more that stands on the page or on a cheat sheet, written out."""
    html = ''.join(open(os.path.join(HERE, name), encoding='utf-8').read() for name in ('index.html', 'cheat-sheet.html', 'cheat-sheet-bw.html'))
    for _, code in re.findall(r'<(code|pre)>(.*?)</\1>', html, re.S):
        moves = flat(re.sub(r'\) ?×(\d+)', r')x\1', code.replace('<br>', ' ').replace('&#39;', "'").replace('’', "'")))
        if len(moves) > 1: yield code, moves


def main():
    for name, moves, right in CHECKS:
        assert right(cube(moves)), (name, moves, dict(cube(moves).moved()))
        print("ok ", moves.ljust(42), name)
    known = [flat(moves) for _, moves, _ in CHECKS]; n = 0
    for code, moves in page_sequences(): assert moves in known, f'on the page or a sheet, not in CHECKS: {code}'; n += 1
    print(f"ok  all {n} sequences on the page and its two cheat sheets are in CHECKS")
    assert odd(cube(FLIPPED), 'wing') and odd(cube(FLIPPED_LONG), 'wing') and not any(odd(cube(m), 'wing') for m in (PAIR, FLIP, SWAP, *'UDLRFB'))
    print("ok  only case A changes the edge pieces from odd to even: pairing, case B and outer turns never bring it back")
    print(f"ok  no corner in its place: one or two come home after at most {none_in_place()} times, every order, every hold")
    print(f"ok  case B, then the 3x3 guide's steps 4b and 5 as written: {case_b()} cubes, all six pairs of corners, any side in front")
    print("all right")


if __name__ == '__main__': main()
