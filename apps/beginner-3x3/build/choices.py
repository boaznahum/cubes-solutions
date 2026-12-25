#!/usr/bin/env python3
"""What the open choices of the beginner 3x3 guide cost: average turns of a whole solve for each way to choose.

The guide says "do the four corners one at a time" and "find such an edge", but not which one first. This plays the
guide's method (the Solver of guides/beginner-3x3/model.py) on the same random cubes with each choice. For PLAN.md.

Run:  python3 build/choices.py [N]        (N cubes, 200 if left out)
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../guides/beginner-3x3'))
import model as m

P = m.pos
SHORT = ('', "{}", "{}'", '{}2')


class Chooser(m.Solver):
    corner_way, edge_way = 'circle', 'round'

    def turn_until(self, cond, mv='y'):
        """The shortest turn, in one go: U, U' or U2, not U three times."""
        old = self.st
        for t in SHORT:
            self.st = m.run(t.format(mv), old)
            if cond():
                self.moves += t.format(mv).split()
                return
        raise AssertionError('no turn works')

    def corners(self):
        if self.corner_way == 'model':
            return super().corners()
        done = lambda: all(m.fits(self.st, P(k)) for k in ('UFR', 'UBR', 'UBL', 'UFL'))
        while not done():
            wrong = []
            for t in SHORT:                                   # the four places, from the one in front right now
                st = m.run(t.format('y'), self.st)
                if not m.fits(st, P('UFR')):
                    cols = m.wanted(st, P('UFR'))
                    wrong.append((self.corner_way == 'bottom' and m.where(st, cols)[1] == 1, cols))
            self.corner(sorted(wrong, key=lambda w: w[0])[0][1])

    def middle(self):
        if self.edge_way == 'model':
            return super().middle()
        self.bring_up('yellow')
        while True:
            top = [p for p in map(P, ('UF', 'UR', 'UB', 'UL')) if 'yellow' not in m.colours(self.st, p)]
            if not top:
                if all(m.fits(self.st, P(k)) for k in ('FR', 'FL', 'BR', 'BL')):
                    return
                self.turn_until(lambda: not m.fits(self.st, P('FR')))
                self.play(m.EDGE_RIGHT)
                continue
            side = lambda p: m.col(self.st, p, [n for n in m.normals(p) if n[1] == 0][0])
            if self.edge_way == 'fewest':                     # the one whose centre is nearest to the front
                order = [m.centre(self.st, m.NORMAL[f]) for f in 'FRLB']
                top.sort(key=lambda p: order.index(side(p)))
            t, s = m.colours(self.st, top[0]), side(top[0])
            self.turn_until(lambda: m.centre(self.st, m.NORMAL['F']) == s)
            self.turn_until(lambda: m.where(self.st, t) == P('UF'), 'U')
            self.play(m.EDGE_RIGHT if m.wanted(self.st, P('FR')) == t else m.EDGE_LEFT)


def main(n):
    rnd = random.Random(11)
    names = [f + s for f in m.FACES for s in m.SUFFIX]
    cubes = [m.run(' '.join(rnd.choice(names) for _ in range(25))) for _ in range(n)]
    print(f'{n} cubes: average turns of layers + turns of the whole cube (the longest solve)')
    for label, corner, edge in (('corners round the circle, edges looked at front, right, back, left', 'circle', 'round'),
                                ("corners in the model's order", 'model', 'round'),
                                ('corners that are on the bottom first', 'bottom', 'round'),
                                ('edges: the one with the fewest whole-cube turns', 'circle', 'fewest')):
        out = []
        for st in cubes:
            s = Chooser(st)
            s.corner_way, s.edge_way = corner, edge
            s.solve()
            whole = sum(x[0] in 'xyz' for x in s.moves)
            out.append((len(s.moves) - whole, whole))
        a, b = (sum(o[i] for o in out) / n for i in (0, 1))
        print(f'  {a:6.1f} + {b:4.1f}  ({max(map(sum, out))})  {label}')


main(int(sys.argv[1]) if len(sys.argv) > 1 else 200)
