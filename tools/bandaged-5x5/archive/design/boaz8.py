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
    return top_ok(st), good_bars(b), ntop(b), [(case(slot(b[i])),slot(b[i])) for i in WXI if slot(b[i]) not in TOP_SLOTS], sorted(TOP_SLOTS-{slot(b[i]) for i in WXI})
s1="R d2 R'"; s2="Dw Lw' f Lw"
S=run(m.SOLVED, I(s1+' '+s2))
print('start', info(S))
st=S
for mv in (s1+' '+s2).split():
    st=run(st,mv); print(mv.ljust(4), info(st))
pickle.dump(S,open('boaz8.pkl','wb'))
