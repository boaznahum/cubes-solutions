#!/usr/bin/env python3
"""The solved cube for the tests, as JSON, until the guide's model.py is there: from tools/bandaged-3x3-tiles/explore.py, the count from Boaz's photos.
    python3 test/solved.py > solved.json"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/bandaged-3x3-tiles"))
import explore as E, scramble as S
LET = dict(U='W', D='Y', F='B', B='G', R='O', L='R')
# row and column on a face, as the app names its squares, from a place (x, y, z) of explore.py
AT = {'U': lambda x, y, z: (z, x), 'F': lambda x, y, z: (2 - y, x), 'D': lambda x, y, z: (2 - z, x), 'R': lambda x, y, z: (2 - y, 2 - z), 'B': lambda x, y, z: (2 - y, 2 - x), 'L': lambda x, y, z: (2 - y, z)}
name = lambda f, p: f + ''.join(str(v + 1) for v in AT[f](*p))
tiles = S.tiles_solved()
print(json.dumps({"colours": {name(f, p): LET[f] for f, _, ps in tiles for p in ps}, "tiles": [[name(f, p) for p in ps] for f, _, ps in tiles if len(ps) == 2]}))
