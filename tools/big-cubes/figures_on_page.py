"""Puts the figures on the big cubes page: each one after the line of text that it belongs to. Its alt text comes from figures.py.

    python3 tools/big-cubes/figures_on_page.py VERSION        VERSION: for ?v=, e.g. 0102a

It first takes the figures out, so it can run again after a change of the list, of a caption or of the version."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); GUIDE = os.path.join(HERE, '../../guides/big-cubes')
sys.path.insert(0, GUIDE)
import figures as G

LIST = [  # picture, words in the line before it (the figure stands after that line, or after the list it ends), caption
    ('pieces', 'no centre piece is fixed', 'Grey: the other pieces.'),
    ('turns', 'On many other pages a small', "In colour: what turns. The arrow: which way, without a <code>'</code>."),
    ('story', '<strong>Then it is a 3x3.</strong>', 'The whole way, on one 4x4. The last arrow is the 3x3 guide.'),
    ('three', 'Only three pieces change places. So you can', 'A solved 4x4. Pink: the three places. The arrows: where their pieces go. Everything else stays.'),
    ('commutator', 'Do the same eight turns two more times', 'Pink: the white piece. Cyan: where it goes. The bottom is drawn below the cube, seen through it.'),
    ('centres-goal', '<strong>Matters:</strong> the centre pieces.', "The goal. Grey: doesn't matter. The three hidden sides are drawn beside the cube."),
    ('centre-row', 'The row comes up, the front turns', 'Pink: the blue row. Cyan: the white row that it replaces.'),
    ('centre-one', 'The piece from the bottom is now in the hole', '4x4. Cyan: the hole. Pink: the blue piece, at the front left of the bottom centre.'),
    ('quarters', 'until the piece is where the first layer would bring it', 'The front, seen straight on. Above: the layer that turns first. Below: the one that turns second.'),
    ('centre-5-corner', 'The outer layer counts as 1', '5x5, column 2, row 2.'),
    ('centre-5-middle', None, '5x5, column 2, middle row.'),
    ('centre-top', '<strong>From the top without turning the cube:</strong>', '4x4, the piece comes from the top.'),
    ('centre-back', "turns the cube back. Now the piece", 'The piece is at the back. The sides change their colours only because the whole cube turns.'),
    ('edges-goal', '<strong>Matters:</strong> the centres, and the edges that are finished.', 'The goal. Grey: the corners.'),
    ('edge-bring', '<td>back left</td>', "The edge is at the top back: <code>U R'</code>. Cyan: the place where the piece belongs."),
    ('edge-pair', 'The two pieces have changed places, and the right one matches', '4x4. Pink: the piece. Cyan: the hole. In the second picture the hole has come next to the piece.'),
    ('edge-flip', 'The edge at the front right is turned round. The colours in front', '4x4. Before: blue on the left, orange on the right. After: blue and blue.'),
    ('edge-5-d', 'The flip in the middle is always the same.', '5x5, next to the corner, above.'),
    ('edge-5-u', None, '5x5, next to the corner, below.'),
    ('edge-6-3d', None, '6x6, third layer from the top.'),
    ('edge-7-3u', None, '7x7, third layer from the bottom.'),
    ('edge-inside', 'Now the colours in front are different. Do the flip alone', '5x5. Pink: the piece. Cyan: where it belongs.'),
    ('edge-three', 'In the first one A is', 'The first one, on a solved 4x4. Pink: one of the three pieces. Cyan: where it goes.'),
    ('last-goal', '<strong>Matters:</strong> the centres and the ten finished edges.', 'The goal: the front left and the front right match too.'),
    ('last-two', 'it repairs both edges at once', '4x4, the last two edges.'),
    ('last-two-5', '<strong>From the 5x5 up</strong> go on', '5x5, the last two edges. Pink: the piece. Cyan: where it belongs.'),
    ('flipped-goal', 'and that some edges open again', 'The goal: every edge matches.'),
    ('flipped', 'Third layer: the same with', "5x5. Pink: the pieces that don't match the middle of their edge."),
    ('flipped-clean', "r U2 r' U2 F2 r2 F2</pre>", '5x5. Pink: the two pieces that turn round.'),
    ('sizes', '<h2 id="which-cube">', 'In colour: the centres.'),
]
BACK = '  <p class="back"><a href="#contents">↑ Contents</a></p>'


def main(version):
    for f in G.PICTURES: f()
    path = os.path.join(GUIDE, 'index.html'); text = open(path, encoding='utf-8').read()
    text = text.replace(BACK + '<!-- before a high one -->\n', '')
    lines = re.sub(r'  <figure class="chain">.*?</figure>\n(?:%s<!-- between -->\n)?' % re.escape(BACK), '', text, flags=re.S).split('\n'); at = 0
    for name, words, caption in LIST:
        if words:
            hits = [k for k, l in enumerate(lines) if words in l]; assert len(hits) == 1, (name, len(hits)); at = hits[0] + 1
            while lines[at].strip() in ('</ol>', '</ul>', '</table>'): at += 1
        label = re.search(r'aria-label="([^"]*)"', G.FILES[name])[1]
        new = ['  <figure class="chain">', f'    <picture><source media="(min-width: 700px), print" srcset="img/{name}-wide.svg?v={version}"><img src="img/{name}.svg?v={version}" alt="{label}"></picture>',
               f'    <figcaption>{caption}</figcaption>', '  </figure>']
        if lines[at].strip() != BACK.strip() and not lines[at].startswith('  <h2') : new.append(BACK + '<!-- between -->')
        high = float(re.search(r'viewBox="0 0 \S+ (\S+)"', G.FILES[name])[1])
        if high > 560 and not lines[at - 1].startswith((BACK, '  <h2')): new.insert(0, BACK + '<!-- before a high one -->')   # on a phone nearly a screen
        lines[at:at] = new; at += len(new)
    left = {k.replace('-wide', '') for k in G.FILES if not k.startswith(('cheat-', 'bw/'))} - {n for n, _, _ in LIST} - {'icon'}; assert not left, ('not on the page', left)
    open(path, 'w', encoding='utf-8').write('\n'.join(lines)); print(len(LIST), 'figures on the page')


if __name__ == '__main__': main(sys.argv[1])
