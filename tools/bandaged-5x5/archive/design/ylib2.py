import pickle, sys, itertools
from ylib import *
from multiprocessing import Pool
sys.path.insert(0,'../align'); 
def mats():
    out=[]
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1,-1),repeat=3):
            M=[[0]*3 for _ in range(3)]
            for i in range(3): M[i][perm[i]]=sg[i]
            det=(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
            if det==1: out.append(M)
    return out
ap=lambda M,v: tuple(sum(M[i][j]*v[j] for j in range(3)) for i in range(3))
def orbit(s): return {(ap(M,s[0]),ap(M,s[1])) for M in mats()}
TF=((1,2,2),(1,1,2)); TR=((2,2,1),(2,1,1))
def job(args):
    s,t,d=args
    return s,t,search(s,t,d)
if __name__=="__main__":
    jobs=[]
    for t in (TF,TR):
        cl=orbit(t)
        for s in SLOTS:
            if s in TOP_SLOTS or s not in cl: continue
            jobs.append((s,t,int(sys.argv[1])))
    print(len(jobs),flush=True)
    res={}
    with Pool(4) as p:
        for s,t,f in p.imap_unordered(job,jobs):
            res[(s,t)]=f; print(case(s),s,'->','F' if t==TF else 'R',len(f),[' '.join(x) for x in f[:3]],flush=True)
    pickle.dump(res,open('ylib2.pkl','wb'))
