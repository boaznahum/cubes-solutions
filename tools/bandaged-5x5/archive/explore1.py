import sys; sys.path.insert(0, '.')
from model import *
from collections import Counter
def eff(seq):
    s = run(seq)
    m = moved_pieces(s)
    return Counter(kind(p) for p in m), sorted(m)
for seq in ["r u r' u'", "M' u M u'", "r E r' E'", "r U r' U'", "r' U R U' r U R' U'",
            "r U2 r' U2", "M' U2 M U2", "r u r' u' r u r' u'", "u R u' R'", "Rw u Rw' u'"]:
    c, m = eff(seq)
    print(seq, dict(c))
