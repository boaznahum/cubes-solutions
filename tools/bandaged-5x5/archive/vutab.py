import sys, pickle, collections; sys.path.insert(0, '.')
exec(open('tools/bandaged-5x5/archive/vu.py').read().split("G = [")[0])
res=pickle.load(open('tools/bandaged-5x5/archive/vutools.pkl','rb'))
kd=sys.argv[1]; target=eval(sys.argv[2]); avoid_y = int(sys.argv[3]) if len(sys.argv)>3 else None
SET = ["", "D","D'","D2"]
def pcyc(seq):
    s=run(seq); loc=where(s)
    return {p:loc[p] for p in POSITIONS if loc[p]!=p}
tab=collections.defaultdict(list)
for t in res[kd]:
    for X in SET:
        seq=(X+" "+t+" "+invert(X)).strip() if X else t
        c=pcyc(seq)
        for p,q in c.items():
            if q==target:
                buf=c[target]
                tab[p].append((len(seq.split()), buf, seq))
for p in sorted(tab):
    opts=tab[p]
    if avoid_y is not None:
        opts=[o for o in opts if o[1][1]!=avoid_y]
    opts=sorted(opts)
    print(p, len(opts), opts[:2])
print(len(tab))
