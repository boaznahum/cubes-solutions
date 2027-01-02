"""Line 2 (#318): the turns that the page's program writes, played on the QA's own engine: is the barrel really solved?

    python3 tools/redi-barrel/qa_solve.py [SCRAMBLES]      # default 1000, other scrambles than the program's own
"""
import random, sys
import numpy as np
import qa_engine as qa, solve_by_page as sp
M = sp.M; H = {"y": np.array(M.Y), "flip": np.array(M.FLIP)}
rnd = random.Random(20270102); N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
for k in range(N):
    st, b = M.start(), qa.Barrel()
    for _ in range(rnd.randrange(1, 60)):
        c, back = rnd.choice(M.CORNERS), rnd.random() < .5; st = M.turn(st, c, 2 if back else 1); b.turn(c, back)
    hold = rnd.choice(["", "y", "y y", "flip", "flip y"]); st = M.run(hold, st); moves = hold.split()
    for w in moves + " ".join(sp.solve(st).log).split():
        if w in H: b.m = {p: H[w] @ r for p, r in b.m.items()}
        else: b.do(w)
    first = next(iter(b.m.values())); assert all((r == first).all() for r in b.m.values()), (k, "not solved")
    for top in (1, -1):                                    # and as a reader checks it: a full colour on the side and both ends
        for p in b.m: assert b.at(p)[1] != top or (first @ (0, p[1], 0))[1] == top
print("ok ", N, "scrambles solved by the page's rules, played on the QA's engine")
