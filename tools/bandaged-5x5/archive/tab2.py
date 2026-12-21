import sys, pickle, collections; sys.path.insert(0, '.')
exec(open('tools/bandaged-5x5/archive/vu.py').read().split("G = [")[0])
res=pickle.load(open('tools/bandaged-5x5/archive/vutools.pkl','rb'))
def pcyc(seq):
    s=run(seq); loc=where(s)
    return {p:loc[p] for p in POSITIONS if loc[p]!=p}
def table(kd, target, region, setups=("",)):
    tab=collections.defaultdict(list)
    for t in res[kd]:
        for X in setups:
            seq=(X+" "+t+" "+invert(X)).strip() if X else t
            c=pcyc(seq)
            if not set(c) <= region: continue
            for p,q in c.items():
                if q==target:
                    tab[p].append((len(seq.split()), c[target], seq))
    return {p: sorted(v) for p,v in tab.items()}
if __name__=="__main__":
    kd=sys.argv[1]; target=eval(sys.argv[2]); region=eval(sys.argv[3])
    setups = sys.argv[4].split(",") if len(sys.argv)>4 else [""]
    reg={p for p in POSITIONS if kind(p)==kd and region(p)}
    t=table(kd,target,reg,setups)
    for p in sorted(t): print(p, len(t[p]), t[p][:3])
    print(len(t), "of", len(reg)-1)
