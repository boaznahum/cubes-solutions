"""Boaz's cube as photographed 2026-12-20 ~16:20 (fresh start). Grids row 1 = top of photo.
Letters: Y W B G R O; a bar tile is written with '=' (horizontal, this cell and the one to the right)
or '|' (vertical, this cell and the one below); the covered partner cell is '.'."""
import sys; sys.path.insert(0, 'guides/bandaged-5x5')
from collections import Counter
PH = {
 # face: (normal, photo-right, photo-up, grid)   -- after step 1, photos 2026-12-20 evening
 'red':    ((1,0,0), (0,0,-1), (0,1,0), ["R B R O| R|", "G= . Y . .", "R W R Y R", "B| G B| O| G", ". W . . B"]),
 'orange': ((-1,0,0), (0,0,1), (0,1,0), ["O Y O R O", "B O O W Y", "O G O B O", "G| W G| Y B|", ". Y . G ."]),
 'green':  ((0,0,-1), (-1,0,0), (0,1,0), ["G G G O G", "R= . B R Y", "G Y G G G", "O| W R| B R|", ". G . R ."]),
 'white':  ((0,-1,0), (1,0,0), (0,0,1), ["W R W W Y", "B= . W R Y", "W G W O W", "W Y W G O", "W W W W W"]),
 'blue':   ((0,0,1), (1,0,0), (0,1,0), ["O| B| O| Y R", ". . . B W", "B Y B B B", "W W R Y G|", "B B B O ."]),
 'yellow': ((0,1,0), (1,0,0), (0,0,-1), ["Y O Y W Y", "R O W Y B", "Y O Y R Y", "R= . R G| Y", "Y Y Y . W"]),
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
