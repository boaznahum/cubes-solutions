import io,contextlib,pickle,itertools
with contextlib.redirect_stdout(io.StringIO()):
    from ystep2 import top_ok, good_bars, cur_bars, ntop, WXI, slot, TOP_SLOTS
    from cases import case
import model as m
from lib import inv
A="r Dw r' Dw' r'"; L="l' Dw' l Dw l"; Mi="f' Dw' f Dw f"
def I(s): return ' '.join(inv(s.split()))
def conj(h,a): return (h+' '+a+' '+I(h)).strip()
def run(st,s): return m.run(s, st, m.BARS, check=True)
def info(st):
    b=cur_bars(st)
    downs={slot(b[i]) for i in WXI if slot(b[i]) not in TOP_SLOTS}
    empty=TOP_SLOTS-{slot(b[i]) for i in WXI}
    return top_ok(st), good_bars(b), ntop(b), downs, empty
TD={((1,-2,-2),(1,-1,-2)), ((2,-2,-1),(2,-1,-1))}
TE={((-1,2,-2),(-1,1,-2)), ((2,2,1),(2,1,1))}
solA=conj("y2","Dw "+A)          # green front, Dw, A
solB1=conj("y","Dw' "+L)         # red front, Dw', left-hand
solB2=conj("","Dw' "+Mi)         # blue front, Dw', mirror f-version
for name,(s1,s2) in {'A then B(l)':(solA,solB1),'A then B(f)':(solA,solB2),'B(l) then A':(solB1,solA),'B(f) then A':(solB2,solA)}.items():
    try:
        S=run(run(m.SOLVED,I(s2)),I(s1))
    except m.Blocked as e:
        print(name,'build blocked',e); continue
    ok,g,n,d,e=info(S)
    print(name,'| state matches photo:',d==TD and e==TE, ok,g,n)
    if d==TD and e==TE:
        pickle.dump(S,open('boaz5.pkl','wb'))
print('---- traces')
for name,(s1,s2) in {'A then B(l)':(solA,solB1),'B(l) then A':(solB1,solA),'B(f) then A':(solB2,solA)}.items():
    S=run(run(m.SOLVED,I(s2)),I(s1))
    st=S
    print(name)
    for mv in s1.split():
        st=run(st,mv); ok,g,n,d,e=info(st)
        print('  ',mv.ljust(4),'up',n,'down',[(case(x),x) for x in d])
