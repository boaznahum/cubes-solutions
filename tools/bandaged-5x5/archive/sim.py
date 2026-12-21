import sys; sys.path.insert(0,'guides/bandaged-5x5')
import random, collections
from model import *
rng = random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
n = int(sys.argv[2]) if len(sys.argv)>2 else 5
tot=collections.Counter(); lens=[]
for i in range(n):
    st = scramble(rng)
    S = Solver(st)
    S.solve()
    tot.update(S.used); lens.append(len(S.moves))
print("solved", n, min(lens), max(lens), dict(tot))
