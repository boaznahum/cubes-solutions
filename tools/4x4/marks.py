#!/usr/bin/env python3
"""Puts the marks for the guided app (apps/4x4) into the pages guides/4x4/ and guides/big-cubes/, and checks them.

A mark is a <span data-case="..."> (round a <pre>: a <div>) round the moves of one case and says what the reader sees. It never repeats the
moves: the app takes them from the text itself. The marks don't change how the page looks, and no word changes. Never type them by hand: change
MARKS here and run this again. They are not on the <code> itself, as in the 3x3 guide, because the checks of these two guides look for a plain <code>.

    python3 tools/4x4/marks.py            # put them in (again)
    python3 tools/4x4/marks.py --check    # are they all there, and is every sequence one that model.py has checked?
    python3 tools/4x4/marks.py --without FILE     # this page without the marks, to compare it with an older one

data-case   the name of the case            data-at   where the edge is (edge-right)
"""
import importlib.util, os, re, sys  # noqa: E401

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
# page -> (id of the heading, words before the element, element as it stands in the page, marks)
MARKS = {
    '4x4': [
        ('centres', 'a whole row:</strong> ', "<code>l' F2 l</code>", 'case="centre-row"'),
        ('centres', 'one piece:</strong> ', "<code>l' F r F' l F r' F'</code>", 'case="centre-one"'),
        ('pairs', 'If not, do ', "<code>R F' U R' F</code>", 'case="edge-flip"'),
        ('pairs', 'slice back: ', "<code>d R F' U R' F d'</code>", 'case="edge-pair"'),
        ('flipped-do', 'once more: ', "<code>r' U2 r' U2 r' U2 r' U2 r'</code>", 'case="flipped"'),
        ('flipped-advanced', '', "<pre>r' U2 l F2 l' F2 r2 U2\nr U2 r' U2 F2 r2 F2</pre>", 'case="flipped-long"'),
        ('swap-do', 'Do ', '<code>r2 U2 r2 Uw2 r2 Uw2 U2</code>', 'case="corner-swap"'),
    ],
    'big-cubes': [
        ('edge-right', 'top right</td><td>', "<code>R'</code>", 'case="edge-right" at="UR"'),
        ('edge-right', 'bottom right</td><td>', '<code>R</code>', 'case="edge-right" at="DR"'),
        ('edge-right', 'back right</td><td>', '<code>R2</code>', 'case="edge-right" at="BR"'),
        ('edge-right', 'top front, back or left</td><td>', "<code>U' R'</code>", 'case="edge-right" at="UF"'),
        ('edge-right', "U' R'</code></span>, ", "<code>U R'</code>", 'case="edge-right" at="UB"'),
        ('edge-right', "<code>U R'</code></span> or ", "<code>U2 R'</code>", 'case="edge-right" at="UL"'),
        ('edge-right', 'bottom front, back or left</td><td>', '<code>D R</code>', 'case="edge-right" at="DF"'),
        ('edge-right', 'D R</code></span>, ', "<code>D' R</code>", 'case="edge-right" at="DB"'),
        ('edge-right', "<code>D' R</code></span> or ", '<code>D2 R</code>', 'case="edge-right" at="DL"'),
        ('edge-right', 'back left</td><td>', '<code>B2 R2</code>', 'case="edge-right" at="BL"'),
    ],
}
MARK = re.compile(r'<(span|div) data-case="[^"]*"(?: data-at="[^"]*")?>(<(code|pre)>.*?</\3>)</\1>', re.S)


def path(page): return os.path.join(ROOT, 'guides', page, 'index.html')
def read(name): return open(name, encoding='utf-8', newline='').read()
def without(html): return MARK.sub(r'\2', html)


def put(page, html):
    html = without(html)
    for section, before, element, marks in MARKS[page]:
        a = re.search(rf'<h[23] id="{section}">', html).start()
        b = re.compile('<h[23] ').search(html, a + 5).start()
        old, part = before + element, html[a:b]
        assert part.count(old) == 1, f'{page}, {section}: {part.count(old)} times on the page: {old}'
        tag = 'div' if element.startswith('<pre') else 'span'
        data = ' '.join('data-' + x for x in marks.split(' '))
        html = html[:a] + part.replace(old, f'{before}<{tag} {data}>{element}</{tag}>') + html[b:]
    return html


def checked():
    """Every sequence that the two guides' model.py has in CHECKS, written out"""
    spec = importlib.util.spec_from_file_location('model_4x4', os.path.join(ROOT, 'guides/4x4/model.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m, [m.flat(moves) for _, moves, _ in m.CHECKS]


def brings_right(m, at, moves):
    """The edge comes to the front right with these turns, and the front left stays"""
    w = m.cube(moves).moved()['wing']
    return {v[:2] for k, v in w.items() if k[:2] == 'FR'} == {at} and not any(k[:2] == 'FL' for k in w)


if __name__ == '__main__':
    if '--without' in sys.argv: sys.stdout.write(without(read(sys.argv[sys.argv.index('--without') + 1]))); sys.exit()
    m, known = checked()
    for page, marks in MARKS.items():
        old = read(path(page)); new = put(page, old)
        assert without(new) == without(old) and len(re.findall('data-case=', new)) == len(marks)
        for _, _, element, name in marks:
            moves = re.sub('<[^>]+>', '', element).split()
            if 'edge-right' in name: assert brings_right(m, name[-3:-1], ' '.join(moves)), (name, moves)
            else: assert moves in known, f'not in the CHECKS of model.py: {element}'
        if '--check' in sys.argv:
            if new != old: sys.exit(f'The marks in {page} are not the ones of this script. Run it without --check.')
        elif new != old: open(path(page), 'w', encoding='utf-8', newline='').write(new)
        print(f'{page}: {len(marks)} marks, all in their places, every sequence checked by model.py')
