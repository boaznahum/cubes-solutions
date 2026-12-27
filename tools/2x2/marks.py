#!/usr/bin/env python3
"""Puts the marks for the guided app (apps/2x2) into the 2x2 guide's page, and checks them. From tools/beginner-3x3/marks.py.

A mark (data-case=...) sits on the moves of one case and says what the reader sees. It never repeats the moves: the app takes them
from the text itself. The marks don't change how the page looks. Never type them by hand: change MARKS here and run this again.

    python3 tools/2x2/marks.py            # put them in (again)
    python3 tools/2x2/marks.py --check    # are they all there, and is every sequence one that model.py has checked?

data-case    the name of the case               data-at      where the corner is (UFR = top front right; places: the one that stays)
             places-beside: the swapped two at the left. places-across: any hold, then U until it fits. places-swap: the swapped two in front
data-shows   "white D": its white faces down    data-times   so many times ("twice")
"""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
PAGE = os.path.join(ROOT, 'guides', '2x2', 'index.html')
sys.path.insert(0, os.path.join(ROOT, 'guides', '2x2'))
import model as m  # noqa: E402

# (section, words before the moves, the moves as they stand in the page, marks)
MARKS = [
    ('white', '<li>White facing front: ', "D' R' D R", 'case="corner-in" at="DFR" shows="white F"'),
    ('white', '<li>White facing right: ', "D F D' F'", 'case="corner-in" at="DFR" shows="white R"'),
    ('white', '<li>White facing down: first ', "R' D2 R D", 'case="corner-in" at="DFR" shows="white D"'),
    ('white', '<li>Take it down: ', "R' D' R", 'case="corner-out" at="UFR"'),
    ('places', '<li>Do ', "U R U' L' U R' U' L", 'case="places" at="UFR"'),
    ('places', '<li>Do ', "U R U' L' U R' U' L U2 <br>U R U' L' U R' U' L U'", 'case="places-beside"'),
    ('places', '<li>Do ', "U R U' L' U R' U' L U' <br>U R U' L' U R' U' L", 'case="places-across"'),
    ('orient', 'Yellow on its right side: do ', "(R' D' R D) ×2", 'case="twist" at="UFR" shows="yellow R"'),
    ('orient', 'Yellow in front: do ', "(R' D' R D) ×2", 'case="twist" at="UFR" shows="yellow F" times="2"'),
    ('advanced', '<li>Do ', "R' F R' B2 R F' R' B2 R2 U'", 'case="places-swap"'),
]
MARK = re.compile(r' data-(?:case|at|shows|times)="[^"]*"')


def put(html):
    html = MARK.sub('', html)
    for section, before, moves, marks in MARKS:
        a = html.index(f'<h2 id="{section}">')
        b = html.index('<h2 ', a + 5)
        old, part = f'{before}<code>{moves}</code>', html[a:b]
        assert part.count(old) == 1, f'{section}: {part.count(old)} times on the page: {old}'
        data = ' '.join('data-' + x for x in re.findall(r'\w+="[^"]*"', marks))
        html = html[:a] + part.replace(old, f'{before}<code {data}>{moves}</code>') + html[b:]
    return html


def written(moves):
    """(R' D' R D) ×2 written out; a line break (it keeps a long sequence on a phone's screen) is no move."""
    moves = moves.replace('<br>', '')
    x = re.fullmatch(r"\(([^)]*)\) ×(\d)", moves)
    return ' '.join([x[1]] * int(x[2])) if x else moves


if __name__ == '__main__':
    old = open(PAGE, encoding='utf-8').read()
    new = put(old)
    known = {seq for _, seq in m.CHECKS}
    odd = [moves for _, _, moves, _ in MARKS if written(moves) not in known]
    assert not odd, f'not in the CHECKS of model.py: {odd}'
    assert len(re.findall('data-case=', new)) == len(MARKS)
    if '--check' in sys.argv:
        if new != old:
            sys.exit('The marks in the page are not the ones of this script. Run it without --check.')
        print(f'{len(MARKS)} marks, all in their places, every sequence is in the CHECKS of model.py')
    else:
        open(PAGE, 'w', encoding='utf-8').write(new)
        print(f'{len(MARKS)} marks written')
