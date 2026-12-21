import io,contextlib,pickle
with contextlib.redirect_stdout(io.StringIO()):
    from ystep2 import top_ok, good_bars, cur_bars, ntop, WXI, slot, TOP_SLOTS
    from cases import case
import model as m
from lib import inv
def I(s): return ' '.join(inv(s.split()))
def run(st,s): return m.run(s, st, m.BARS, check=True)
def info(st):
    b=cur_bars(st)
    return ntop(b), [(case(slot(b[i])),slot(b[i])) for i in WXI if slot(b[i]) not in TOP_SLOTS], sorted(TOP_SLOTS-{slot(b[i]) for i in WXI})
sol="Dw' l' Dw' l Dw l"
S=run(m.SOLVED, I(sol))
print('start', top_ok(S), info(S))
st=S
for mv in sol.split():
    st=run(st,mv); print(mv.ljust(4), top_ok(st), info(st))
