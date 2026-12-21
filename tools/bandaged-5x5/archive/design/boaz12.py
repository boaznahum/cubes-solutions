import io,contextlib,pickle
with contextlib.redirect_stdout(io.StringIO()):
    from ystep2 import cur_bars
import model as m
for t in ('red','green'):
    S=pickle.load(open(f'boaz11_{t}.pkl','rb'))
    st=m.run("y' Rw' Fw' r2 Fw Rw y", S, m.BARS, check=True)
    for d in ['', 'Dw',"Dw'",'Dw2']:
        s2=m.run(d, st) if d else st
        loc=m.where(s2)
        bl=[(m.BARS[i], (loc[a],loc[b])) for i,(a,b) in enumerate(m.BARS) if (loc[a][0]==2)!=(loc[b][0]==2)]
        print(t, d or '(none)', 'R\' allowed:', m.allowed(s2,"R'",m.BARS), [x[1] for x in bl])
