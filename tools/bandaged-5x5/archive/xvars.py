import sys, itertools; sys.path.insert(0, '.')
exec(open('tools/bandaged-5x5/archive/search2.py').read().split("G = [")[0])
exec(open('tools/bandaged-5x5/archive/cyc.py').read().split("for name, seq")[0])
import collections
def xtools(kd, G, maxb=3):
    out=[]
    A=[g for g in G]
    def seqs(maxlen):
        for L in range(1,maxlen+1):
            for t in itertools.product(G, repeat=L):
                if any(t[i][0]==t[i+1][0] for i in range(L-1)): continue
                yield " ".join(t)
    B=list(seqs(maxb))
    for a in A:
        for b in B:
            seq=f"{a} {b} {invert(a)} {invert(b)}"
            s=run(seq); m=moved_pieces(s)
            if len(m)==3 and kind(next(iter(m)))==kd and legal_all(seq):
                out.append(seq)
    return out
G = ["r","r'","r2","l","l'","l2","f","f'","f2","b","b'","b2","R2","L2","F2","B2","M2","S2","E","E'","E2","Uw","Uw'","Uw2","Dw","Dw'","Dw2"]
import pickle
res={}
for kd in ["x","t"]:
    res[kd]=xtools(kd,G,3)
    print(kd,len(res[kd]))
pickle.dump(res,open('tools/bandaged-5x5/archive/tools.pkl','wb'))
