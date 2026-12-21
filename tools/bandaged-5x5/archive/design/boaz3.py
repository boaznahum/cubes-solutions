import io,contextlib,pickle
with contextlib.redirect_stdout(io.StringIO()):
    from ystep2 import top_ok, good_bars, cur_bars, ntop, WXI, slot, TOP_SLOTS
    from cases import case
import model as m
from lib import inv
A="r Dw r' Dw' r'"
def seq(s): return s.split()
def conj(h, a): return seq(h)+seq(a)+inv(seq(h))
def runs(st, s):
    for mv in s: st=m.apply(st,mv)
    return st
# build: orange c4 empty, blue c2-bottom bar (via A^-1 in orange-front hold y')
cands={}
base=runs(m.SOLVED, conj("y'", ' '.join(inv(seq(A)))))
# second empty slot: X c4 where X in green(y2 hold, right=orange), blue, red
# green: A^-1 in hold y2 moves green c4 -> orange c2 bottom
cands['green']=runs(base, conj("y2", ' '.join(inv(seq(A)))))
# blue c4 empty: hold none (blue front, right=red): A^-1 -> red c2 bottom; then Dw2 moves red c2-bottom -> orange c2-bottom
cands['blue']=runs(base, conj("", ' '.join(inv(seq(A))))+["Dw2"])
# red c4 empty: hold y (red front, right=green): A^-1 -> green c2-bottom; then Dw? to orange
for d in ["Dw","Dw'"]:
    cands['red'+d]=runs(base, conj("y", ' '.join(inv(seq(A))))+[d])
for k,st in cands.items():
    b=cur_bars(st)
    print(k, 'top ok',top_ok(st),'good',good_bars(b),'up',ntop(b))
    for i in WXI:
        if slot(b[i]) not in TOP_SLOTS: print('   down', case(b[i]), b[i])
    empty=TOP_SLOTS-{slot(b[i]) for i in WXI}
    print('   empty', empty)
    pickle.dump(st,open(f'boaz3_{k}.pkl','wb'))
