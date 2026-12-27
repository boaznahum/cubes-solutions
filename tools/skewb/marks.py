#!/usr/bin/env python3
"""Puts the marks for the guided app (apps/skewb) into the guide's page, and checks them.

A mark (data-case=...) sits on the words of one case and says what the reader sees. It never repeats the moves: the app takes them
from the text itself, letters (R' L R L') or words ("Right down", "turn half round"). The marks don't change how the page looks.
Never type them by hand: change MARKS here and run this again.

    python3 tools/skewb/marks.py            # put them in (again)
    python3 tools/skewb/marks.py --check    # are they all there, and is every sequence one that model.py has checked?

data-case   the name of the case      data-at      where the corner or the centre is (ULF = top front left; B = the back)
data-shows  "white F": its white faces the front; for the yellow corners what the hold shows
"""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
PAGE = os.path.join(ROOT, 'guides', 'skewb', 'index.html')
sys.path.insert(0, os.path.join(ROOT, 'guides', 'skewb'))
import model as m  # noqa: E402

STAR = "<code>R' L R L'</code>, turn half round, <code>R' L R L'</code>"
# (section, words before the element, element as it stands in the page, marks)
MARKS = [
    ('step1', 'at the front left (', '<strong>Right down</strong>', 'case="bring" at="ULF"'),
    ('step1', 'at the back right (', '<strong>Right up</strong>', 'case="bring" at="URB"'),
    ('step1', 'at the bottom back left. ', '<span>Turn half round, do Right up, turn half round back.</span>', 'case="back" at="DLB"'),
    ('step1', 'White facing the <strong>front</strong>: ', "<code>L R L' R'</code>", 'case="twist" at="DRF" shows="white F"'),
    ('step1', 'White facing the <strong>right</strong>: ', "<code>R L R' L'</code>", 'case="twist" at="DRF" shows="white R"'),
    ('step2', 'is <strong>on the right</strong>. Do ', "<code>R' L R L'</code>", 'case="none-up" shows="yellow R"'),
    ('step2', 'facing the front</strong>. Do ', "<code>R' L R L'</code>", 'case="two-up" shows="yellow F"'),
    ('step3', 'centre is at the back.</strong> Do ', f'<span>{STAR}</span>', 'case="star-top" at="B"'),
    ('step4', '<li>Do ', f'<span>{STAR}</span>. Solved.', 'case="star-one"'),
    ('step4', '<li>Do ', f'<span>{STAR}</span>.</li>\n    <li><strong>Stand', 'case="star-none"'),
]
# Cases whose words had no element of their own: a <span>, once. (words before, the words, words after)
SPANS = [('bottom back left. ', 'Turn half round, do Right up, turn half round back.', ''), ('at the back.</strong> Do ', STAR, ''),
         ('<li>Do ', STAR, '. Solved.'), ('<li>Do ', STAR, '.</li>\n    <li><strong>Stand')]
MARK = re.compile(r' data-(?:case|at|shows)="[^"]*"')
SAID = {'right down': "R'", 'right up': 'R', 'left down': 'L', 'left up': "L'", 'turn half round': 'y2'}
# every sequence of a case, as model.py has it
CHECKED = {'bring ULF': m.BRING['ULF'], 'bring URB': m.BRING['URB'], 'back DLB': m.FROM_BACK, 'twist white F': m.TWIST[m.F], 'twist white R': m.TWIST[m.R_],
           'none-up yellow R': m.SLEDGE, 'two-up yellow F': m.SLEDGE, 'star-top B': m.STAR, 'star-one': m.STAR, 'star-none': m.STAR}


def moves(text):
    """The moves of a text of the page: letters in <code>, or the words of the guide."""
    text = re.sub(r'<[^>]+>', ' ', text.replace('&#x27;', "'"))
    return ' '.join(SAID.get(x.lower(), x) for x in re.findall(r"(?i)right down|right up|left down|left up|turn half round|\b[RL]\b'?", text))


def put(html):
    html = MARK.sub('', html)
    for before, text, after in SPANS:
        if f'{before}<span>{text}</span>{after}' not in html:
            old = before + text + after
            assert html.count(old) == 1, (html.count(old), old)
            html = html.replace(old, f'{before}<span>{text}</span>{after}')
    for section, before, element, marks in MARKS:
        a = html.index(f'<h2 id="{section}">')
        b = html.index('<h2 ', a + 5)
        old, part = before + element, html[a:b]
        assert part.count(old) == 1, f'{section}: {part.count(old)} times on the page: {old}'
        tag = re.match(r'<\w+', element).group()
        data = ' '.join('data-' + x for x in re.findall(r'\w+="[^"]*"', marks))
        html = html[:a] + part.replace(old, before + tag + ' ' + data + element[len(tag):]) + html[b:]
    return html


if __name__ == '__main__':
    old = open(PAGE, encoding='utf-8').read()
    new = put(old)
    got = {' '.join(re.findall(r'data-(?:case|shows)="([^"]*)"', tag) if 'shows' in tag else re.findall(r'data-(?:case|at)="([^"]*)"', tag)): moves(text)
           for _, tag, text in re.findall(r'<(\w+)((?: data-\w+="[^"]*")+)>(.*?)</\1>', new, flags=re.S)}
    assert got == CHECKED, f'not what model.py has checked: {[(k, got.get(k), CHECKED.get(k)) for k in {**got, **CHECKED} if got.get(k) != CHECKED.get(k)]}'
    plain = lambda h: re.sub(r'<[^>]+>', '', h)  # noqa: E731
    assert plain(old) == plain(new), 'a word of the page has changed'
    if '--check' in sys.argv:
        if new != old:
            sys.exit('The marks in the page are not the ones of this script. Run it without --check.')
        print(f'{len(MARKS)} marks, all in their places, every sequence is the one of model.py')
    else:
        open(PAGE, 'w', encoding='utf-8').write(new)
        print(f'{len(MARKS)} marks written')
