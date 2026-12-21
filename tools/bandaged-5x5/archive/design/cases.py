"""Classify where a not-home wing+X pair is, after the frame, yellow up."""
from lib1 import *
def case(pq):
    w,x=slot(pq)
    d=[i for i in range(3) if w[i]!=x[i]][0]     # axis of the bar
    if d==1:   # vertical bar
        return 'up-top' if w[1]==2 else 'up-bottom'     # top = home-like slot; bottom = standing in rows 4-5
    # horizontal bar
    if w[1]==2: return 'flat-top'
    if w[1]==-2: return 'flat-bottom'
    return 'side-top' if w[1]==1 else 'side-bottom'      # lying sideways in row 2 / row 4
if __name__=="__main__":
    from greedy2 import cur_bars
    import random, collections
    rng=random.Random(2); c=collections.Counter()
    for _ in range(100):
        s=m.Solver(m.scramble(rng,bars=m.BARS),bars=m.BARS); s.frame()
        b=cur_bars(s.st)
        for i in WXI: c[case(b[i])]+=1
    print(c)
