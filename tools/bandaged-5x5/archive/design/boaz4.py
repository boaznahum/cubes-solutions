import io,contextlib,pickle
with contextlib.redirect_stdout(io.StringIO()):
    from ystep2 import top_ok, good_bars, cur_bars, ntop, WXI, slot, TOP_SLOTS
    from cases import case
import model as m
from lib import inv
A="r Dw r' Dw' r'"
Ai=' '.join(inv(A.split()))
def conj(h,a): return (h+' '+a+' '+' '.join(inv(h.split()))).strip()
def run(st,s): return m.run(s, st, m.BARS, check=True)
def report(st, tag):
    b=cur_bars(st)
    downs=[b[i] for i in WXI if slot(b[i]) not in TOP_SLOTS]
    empty=TOP_SLOTS-{slot(b[i]) for i in WXI}
    print(tag,'| top ok',top_ok(st),'| corner/midge tiles home',good_bars(b),'| up',ntop(b),'| down',[ (case(d),d) for d in downs],'| empty',sorted(empty))
BUILD={'green': conj("y2",Ai), 'blue': conj("",Ai)+" Dw2", 'red': conj("y",Ai)+" Dw"}
SOLVE={'green': conj("y2",A), 'blue': "Dw2 "+A, 'red': "Dw' "+conj("y",A)}
first=conj("y'",A)
for k in BUILD:
    st=run(m.SOLVED, BUILD[k]); st=run(st, conj("y'",Ai))
    report(st, 'BOAZ if '+k+' c4 empty:')
    pickle.dump(st,open(f'boaz4_{k}.pkl','wb'))
    s1=run(st, first); report(s1,'  after first A (orange front):')
    s2=run(s1, SOLVE[k]); report(s2,'  after second  ['+SOLVE[k]+']:')
