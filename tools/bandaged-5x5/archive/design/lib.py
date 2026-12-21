import sys; sys.path.insert(0,'guides/bandaged-5x5')
import model as m
from collections import Counter
SINGLES=[f+s for f in "UDFBRL" for s in ("","'","2")]+[f.lower()+s for f in "UDFBRL" for s in ("","'","2")]
WIDE=[f+"w"+s for f in "UDFBRL" for s in ("","'","2")]
MID=[f+s for f in "MES" for s in ("","'","2")]
ALL=SINGLES+WIDE+MID
P={mv:m.perm(mv) for mv in ALL}
def ap(st,mv): return m.apply(st,mv)
def legal_run(seq, st=m.SOLVED):
    for mv in seq:
        if not m.allowed(st,mv,m.BARS): return None
        st=ap(st,mv)
    return st
FRAME=[i for p in m.POSITIONS if m.kind(p) in ("corner","midge","centre") for i in m.PIECE_ST[p]]
def frame_ok(st): return all(st[i]==i for i in FRAME)
def bars_home(st):
    loc=m.where(st); return [(p,q) for p,q in m.BARS if loc[p]==p and loc[q]==q]
def inv(seq): return [mv[:-1] if mv.endswith("'") else (mv if mv.endswith("2") else mv+"'") for mv in reversed(seq)]
SPEC={mv:m.move_spec(mv) for mv in ALL}
def bmove(bars, mv):
    """bars: tuple of (p,q) current positions, in BARS order. None if blocked."""
    ax,layers,k=SPEC[mv]
    out=[]
    for p,q in bars:
        a=p[ax] in layers; b=q[ax] in layers
        if a!=b: return None
        if a: p=m.rot(p,ax,k); q=m.rot(q,ax,k)
        out.append((p,q))
    return tuple(out)
def bseq(bars, seq):
    for mv in seq:
        bars=bmove(bars,mv)
        if bars is None: return None
    return bars
HOME=tuple(m.BARS)
KIND=[m.kind(p) for p,q in m.BARS]
WXI=[i for i,k in enumerate(KIND) if k=="wing"]
def run_full(seq, st=m.SOLVED):
    for mv in seq: st=ap(st,mv)
    return st
