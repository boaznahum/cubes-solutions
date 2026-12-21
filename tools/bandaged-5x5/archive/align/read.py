"""Boaz's cube as photographed 2026-12-20 ~16:20 (fresh start). Grids row 1 = top of photo.
Letters: Y W B G R O; a bar tile is written with '=' (horizontal, this cell and the one to the right)
or '|' (vertical, this cell and the one below); the covered partner cell is '.'."""
import sys; sys.path.insert(0, 'guides/bandaged-5x5')
from collections import Counter
PH = {
 # face: (normal, photo-right, photo-up, grid)
 'blue':   ((0,0,1), (-1,0,0), (0,-1,0), ["O= . Y B O", "G W R O Y", "O O B O W", "W Y W O| G", "W W R . B"]),
 'orange': ((-1,0,0), (0,0,-1), (0,-1,0), ["Y O W R O", "R O G W Y", "W W O Y B", "W G W B| O|", "W O Y . ."]),
 'green':  ((0,0,-1), (1,0,0), (0,-1,0), ["Y R| O W Y", "Y . B R Y", "R= . G G= .", "B G| W B R|", "R . W R ."]),
 'white':  ((0,-1,0), (-1,0,0), (0,0,-1), ["G G G Y W", "R= . G G= .", "O G W B B", "G| W Y Y G|", ". Y G O ."]),
 'red':    ((1,0,0), (0,0,1), (0,-1,0), ["R W R B| W", "Y B Y . R", "R Y R R Y", "R| O| O G W", ". . Y B= ."]),
 'yellow': ((0,1,0), (-1,0,0), (0,0,1), ["G Y B W Y", "O R R Y B", "G B Y O= .", "G Y B| W B", "B= . . W B"]),
}
def pos(face, r, c):
    n, rt, up = PH[face][:3]
    return tuple(2*n[i] + (c-3)*rt[i] + (3-r)*up[i] for i in range(3))
stick, bars = {}, []
for f, (n, rt, up, g) in PH.items():
    for r, row in enumerate(g, 1):
        for c, cell in enumerate(row.split(), 1):
            if cell == '.': continue
            col = cell[0]; stick[(pos(f, r, c), n)] = col
            if '=' in cell: bars.append((f, pos(f, r, c), pos(f, r, c+1))); stick[(pos(f, r, c+1), n)] = col
            if '|' in cell: bars.append((f, pos(f, r, c), pos(f, r+1, c))); stick[(pos(f, r+1, c), n)] = col
assert len(stick) == 150, len(stick)
