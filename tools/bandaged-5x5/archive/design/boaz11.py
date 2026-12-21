import io,contextlib,pickle
with contextlib.redirect_stdout(io.StringIO()):
    from ystep2 import top_ok, good_bars, cur_bars, ntop, WXI, slot, TOP_SLOTS
    from cases import case
import model as m
from lib import inv
def I(s): return ' '.join(inv(s.split()))
def run(st,s): return m.run(s, st, m.BARS, check=True)
def downs(st):
    b=cur_bars(st); return sorted(slot(b[i]) for i in WXI if slot(b[i]) not in TOP_SLOTS)
def empt(st):
    b=cur_bars(st); return sorted(TOP_SLOTS-{slot(b[i]) for i in WXI})
VO=((-2,-2,1),(-2,-1,1)); HB=((-2,-1,2),(-1,-1,2)); FW=((2,-2,1),(1,-2,1))
E1=((-2,2,-1),(-2,1,-1)); E2=((-1,2,2),(-1,1,2))
s1="y' Rw' Fw' r2 Fw Rw y"; s2="Dw R' b2 R"
for t,(s3,E3) in {'red c2':("Lw' f Lw",((2,2,1),(2,1,1))),'green c2':("F' r2 F",((1,2,-2),(1,1,-2)))}.items():
    S=run(m.SOLVED, I(' '.join([s1,s2,s3])))
    ok = sorted(downs(S))==sorted([VO,HB,FW]) and empt(S)==sorted([E1,E2,E3])
    print(t,'state matches photos:',ok, top_ok(S))
    pickle.dump(S,open(f'boaz11_{t[:-3]}.pkl','wb'))
    st=S
    for s in (s1,s2,s3):
        before=set(downs(st)); st=run(st,s); after=set(downs(st))
        print('  ',s.ljust(26),'lifted',before-after,'-> new down',after-before,'| top ok',top_ok(st),'| up',ntop(cur_bars(st)))
print('--- by identity (red c2 case)')
S=pickle.load(open('boaz11_red.pkl','rb'))
b=cur_bars(S); ids={i:slot(b[i]) for i in WXI if slot(b[i]) in (VO,HB,FW)}
st=S
for s in (s1,s2,"Lw' f Lw"):
    st=run(st,s); b=cur_bars(st)
    print(s, {ids[i]:slot(b[i]) for i in ids})
