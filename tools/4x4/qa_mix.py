"""What the moves of a scramble give on the QA's own cube, to hold against the picture in the 4x4 app.

Run:  python3 tools/4x4/qa_mix.py "R F' Rw ..."  or  python3 tools/4x4/qa_mix.py mix.json      (from white on top and blue in front, as the app says)
Printed: top, rows from the back to the front; front, back and bottom from the left to the right; left and right from the back to the front
(the app's picture has them from the front to the back)."""
import json, sys
sys.argv, text = sys.argv[:1], sys.argv[1]
from qa_engine import Cube, NUMBER
text = json.load(open(text)) if text.endswith('.json') else text
c = Cube(); c.play(['x2', 'y2']); name = dict(U='yellow', D='white', F='blue', B='green', R='red', L='orange')
assert name[c.c[NUMBER[1, 4, 1]]] == 'white' and name[c.c[NUMBER[1, 1, 4]]] == 'blue'
moves = text.replace('’', "'").split(); c.play(moves); V = (-3, -1, 1, 3); up = V[::-1]; print(len(moves), 'moves')
for side, rows in {'top': [[(x, 4, z) for x in V] for z in V], 'front': [[(x, y, 4) for x in V] for y in up], 'right': [[(4, y, z) for z in V] for y in up],
                   'left': [[(-4, y, z) for z in V] for y in up], 'back': [[(x, y, -4) for x in V] for y in up], 'bottom': [[(x, -4, z) for x in V] for z in V]}.items():
    print(side); [print('   ', *(name[c.c[NUMBER[p]]].ljust(7) for p in row)) for row in rows]
