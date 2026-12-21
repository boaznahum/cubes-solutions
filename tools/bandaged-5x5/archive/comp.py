import sys, pickle, collections; sys.path.insert(0, '.')
exec(open('tools/bandaged-5x5/archive/vu.py').read().split("G = [")[0])
res=pickle.load(open('tools/bandaged-5x5/archive/vutools.pkl','rb'))
_pc={}
def pcyc(seq):
    if seq not in _pc:
        s=run(seq); loc=where(s)
        _pc[seq]={p:loc[p] for p in POSITIONS if loc[p]!=p}
    return _pc[seq]
SET=["","D","D'","D2","d","d'","d2","r","r'","r2","l","l'","l2","f","f'","f2","b","b'","b2","E","E'","E2"]
def best(kd, s, t, region, setups=SET, n=3):
    out=[]
    for tool in res[kd]:
        for X in setups:
            seq=(X+" "+tool+" "+invert(X)).strip() if X else tool
            c=pcyc(seq)
            if c.get(s)!=t: continue
            if not set(c)<=region: continue
            out.append((len(seq.split()), c[t], seq))
    return sorted(out)[:n]
