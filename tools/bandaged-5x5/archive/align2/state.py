from read import PH
from brute2 import cross, build
import model as m
UP = {'red': (0,-1,0), 'orange': (0,-1,0), 'green': (0,-1,0), 'white': (0,0,1), 'blue': (0,1,0), 'yellow': (0,0,-1)}
ORIENT = {f: (cross(u, PH[f][0]), u) for f, u in UP.items()}
def bar_pairs():
    out = set()
    for f, (n, _, _, g) in PH.items():
        rt, up = ORIENT[f]
        P = lambda r, c: tuple(2*n[i] + (c-3)*rt[i] + (3-r)*up[i] for i in range(3))
        for r, row in enumerate(g, 1):
            for c, cell in enumerate(row.split(), 1):
                if '=' in cell: out.add(tuple(sorted((P(r, c), P(r, c+1)))))
                if '|' in cell: out.add(tuple(sorted((P(r, c), P(r+1, c)))))
    return sorted(out)
BARS_NOW = bar_pairs()
def blocked(mv):
    """Is the move (a model move name) blocked by BARS_NOW?"""
    spec = m.move_spec(mv)
    return spec
