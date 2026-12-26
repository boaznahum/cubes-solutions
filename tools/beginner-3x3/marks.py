#!/usr/bin/env python3
"""Puts the marks for the guided app (apps/beginner-3x3) into the guide's page, and checks them.

A mark (data-case=...) sits on the words of one case and says what the reader sees. It never repeats the moves: the app takes them
from the text itself. The marks don't change how the page looks. Never type them by hand: change MARKS here and run this again.

    python3 tools/beginner-3x3/marks.py            # put them in (again)
    python3 tools/beginner-3x3/marks.py --check    # are they all there, and is every sequence one that model.py has checked?

data-case   the name of the case                    data-at      where the piece is (UFR = top front right; places: the one that stays)
data-shows  "white D": its white faces down         data-to      where it goes
data-top    the top edges that show yellow          data-do, data-times   the moves of another case, so many times
"""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
PAGE = os.path.join(ROOT, 'guides', 'beginner-3x3', 'index.html')
sys.path.insert(0, os.path.join(ROOT, 'guides', 'beginner-3x3'))
import model as m  # noqa: E402

TURNED = ["<code>y</code> (the right face comes to the front), <code>U2 R U2</code>, and turn the cube back: <code>y'</code>",
          "<code>y'</code> (the left face comes to the front), <code>U2 L' U2</code>, and turn the cube back: <code>y</code>"]
# (section, words before the element, element as it stands in the page, marks)
MARKS = [
    ('cross', 'white on the side.</strong> One turn: ', "<code>F'</code>", 'case="cross-in" at="FR" shows="white R"'),
    ('cross', "F'</code> from the right, ", '<code>F</code>', 'case="cross-in" at="FL" shows="white L"'),
    ('cross', 'white in front.</strong> From the right: ', "<code>U' R U</code>", 'case="cross-in" at="FR" shows="white F"'),
    ('cross', "U' R U</code>. From the left: ", "<code>U L' U'</code>", 'case="cross-in" at="FL" shows="white F"'),
    ('cross', 'White at the back: ', "<code>U' R' U</code>", 'case="cross-in" at="BR" shows="white B"'),
    ('cross', 'so that the edge comes to the front. ', f"<span>{TURNED[0]}</span>", 'case="cross-turn" at="BR" shows="white R"'),      # Beginner
    ('cross', 'White at the back: ', "<code>U L U'</code>", 'case="cross-in" at="BL" shows="white B"'),
    ('cross', 'White on the side: ', f"<span>{TURNED[1]}</span>", 'case="cross-turn" at="BL" shows="white L"'),
    ('cross', 'On the back right: ', '<code>U2 B U2</code>', 'case="cross-in" at="BR" shows="white R"'),                                   # Advanced
    ('cross', 'On the back left: ', "<code>U2 B' U2</code>", 'case="cross-in" at="BL" shows="white L"'),
    ('cross', 'White facing down: ', '<code>F2</code>', 'case="cross-in" at="DF" shows="white D"'),
    ('cross', 'White in front: ', "<span><code>F'</code> takes it to the front right, then <code>U' R U</code></span>", 'case="cross-in" at="DF" shows="white F"'),
    ('cross', 'until the edge is on the right, do ', "<code>R'</code>", 'case="cross-out" at="UR" to="FR"'),
    ('corners', 'Take it down: ', "<code>R' D' R</code>", 'case="corner-out" at="UFR"'),
    ('corners', 'At the top back right: ', "<code>B' D' B</code>", 'case="corner-out" at="UBR"'),
    ('corners', 'Top back left: ', "<code>B D' B'</code>", 'case="corner-out" at="UBL"'),
    ('corners', 'Top front left: ', "<code>F' D' F</code>", 'case="corner-out" at="UFL"'),
    ('corners', 'White facing down: first ', "<code>R' D2 R D</code>", 'case="corner-in" at="DFR" shows="white D"'),
    ('corners', 'White facing front: ', "<code>D' R' D R</code>", 'case="corner-in" at="DFR" shows="white F"'),
    ('corners', 'White facing right: ', "<code>D F D' F'</code>", 'case="corner-in" at="DFR" shows="white R"'),
    ('middle', 'If it matches the right centre: ', "<code>U R U' R' U' F' U F</code>", 'case="middle-in" at="UF" to="FR"'),
    ('middle', 'If the left: ', "<code>U' L' U L U F U' F'</code>", 'case="middle-in" at="UF" to="FL"'),
    ('middle', 'at the front right, and do ', "<code>U R U' R' U' F' U F</code>", 'case="middle-out" at="FR"'),
    ('yellow-cross', '<td>left to right</td>', "<td><code>F R U R' U' F'</code></td>", 'case="cross-up" top="UL UR"'),
    ('yellow-cross', 'to get there)</td>', "<td><code>F U R U' R' F'</code></td>", 'case="cross-up" top="UB UL"'),
    ('yellow-cross', '<td>any way</td>', "<td><code>F U R U' R' F'</code>, then", 'case="cross-up" top=""'),
    ('yellow-cross', 'A line from front to back: ', '<code>U</code> first', 'case="cross-up" top="UB UF"'),
    ('yellow-cross', '', "<li>The back's edge is on the left:", 'case="sides" at="UL" to="UB"'),
    ('yellow-cross', '', "<li>The back's edge is in front:", 'case="sides" at="UF" to="UB"'),
    ('yellow-cross', '<strong>left</strong> edges:</p>\n  ', "<pre>R U R' U R U2 R' U</pre>", 'case="swap" at="UF" to="UL"'),
    ('corner-places', '<li>Do ', "<code>U R U' L' U R' U' L</code>", 'case="places" at="UFR"'),
    ('corner-places', 'No corner in its place? Do ', "<code>U R U' L' U R' U' L</code>", 'case="places-none"'),
    ('twist', 'Yellow on its right side: do ', "<code>(R' D' R D) ×2</code>", 'case="twist" at="UFR" shows="yellow R"'),
    ('twist', 'Yellow in front: ', '<span>do it twice</span>', 'case="twist" at="UFR" shows="yellow F" do="twist UFR yellow R" times="2"'),
]
# Cases whose words had no element of their own: a <span>, once
SPANS = ['do it twice', "<code>F'</code> takes it to the front right, then <code>U' R U</code>", *TURNED]
BEFORE = {'do it twice': 'Yellow in front: '}
MARK = re.compile(r' data-(?:case|at|shows|to|top|do|times)="[^"]*"')


def put(html):
    html = MARK.sub('', html)
    for text in SPANS:
        if f'<span>{text}</span>' not in html:
            old = BEFORE.get(text, '') + text
            assert html.count(old) == 1, old
            html = html.replace(old, BEFORE.get(text, '') + f'<span>{text}</span>')
    for section, before, element, marks in MARKS:
        a = html.index(f'<h2 id="{section}">')
        b = html.index('<h2 ', a + 5)
        old, part = before + element, html[a:b]
        assert part.count(old) == 1, f'{section}: {part.count(old)} times on the page: {old}'
        tag = re.match(r'<\w+', element).group()
        data = ' '.join('data-' + x for x in re.findall(r'\w+="[^"]*"', marks))
        html = html[:a] + part.replace(old, before + tag + ' ' + data + element[len(tag):]) + html[b:]
    return html


def sequences(html):
    """Every sequence in a marked element, written out. A turn of the whole cube before and after belongs to its sequence."""
    for tag, name, text in re.findall(r'<(\w+) data-case="([^"]*)"[^>]*>(.*?)</\1>', html, flags=re.S):
        codes = re.findall(r'<code>(.*?)</code>', text) or [text]
        for seq in [' '.join(codes)] if name == 'cross-turn' else codes:
            seq = seq.replace('&#x27;', "'")
            x = re.fullmatch(r"\(([^)]*)\) ×(\d)", seq)
            if x:
                seq = ' '.join([x[1]] * int(x[2]))
            if re.fullmatch(r"[UDLRFBEy]['2]?( [UDLRFBEy]['2]?)*", seq):
                yield seq


if __name__ == '__main__':
    old = open(PAGE, encoding='utf-8').read()
    new = put(old)
    known = {seq for _, seq in m.CHECKS}
    odd = [s for s in sequences(new) if ' ' in s and s not in known]
    assert not odd, f'not in the CHECKS of model.py: {odd}'
    assert len(re.findall('data-case=', new)) == len(MARKS)
    if '--check' in sys.argv:
        if new != old:
            sys.exit('The marks in the page are not the ones of this script. Run it without --check.')
        print(f'{len(MARKS)} marks, all in their places, every sequence is in the CHECKS of model.py')
    else:
        open(PAGE, 'w', encoding='utf-8').write(new)
        print(f'{len(MARKS)} marks written')
