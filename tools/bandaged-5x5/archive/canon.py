exec(open('tools/bandaged-5x5/archive/comp.py').read())
import itertools
MENU1 = ["d","d'","d2","D","D'","D2","E","E'","E2","r","r'","r2","l","l'","l2","f","f'","f2","b","b'","b2","R2","L2","F2","B2","Uw","Uw'","Uw2"]
MENU = [""]+MENU1+[a+" "+b for a in MENU1 for b in MENU1 if a[0]!=b[0]]
def pos_after(seq, p):
    s=run(seq); return where(s)[p]
_pa={}
def mapping(seq):
    if seq not in _pa:
        s=run(seq) if seq else SOLVED; loc=where(s); _pa[seq]=loc
    return _pa[seq]
def plan(kd, T, S, tool, sources, allowed_buf, solved_set):
    """For each source s: shortest setup X (piece at s -> S, T fixed) with conj legal and
    net cycle s->T->b, b in allowed_buf, touching nothing in solved_set."""
    out={}
    for s in sources:
        best_=None
        for X in MENU:
            m=mapping(X)
            if m[s]!=S or m[T]!=T: continue
            seq=(X+" "+tool+" "+invert(X)).strip() if X else tool
            if not legal_all(seq): continue
            c=pcyc(seq)
            if c.get(s)!=T: continue
            b=c[T]
            if b not in allowed_buf: continue
            if set(c) & solved_set: continue
            best_=(len(X.split()), X, b); break
        out[s]=best_
    return out
