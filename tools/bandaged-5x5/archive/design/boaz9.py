import io,contextlib,itertools,sys
exec(open('boaz7.py').read().split("iC2=")[0])
VO=((-2,-2,1),(-2,-1,1))      # orange face c4, standing
HB=((-2,-1,2),(-1,-1,2))      # blue face row 4, left half, lying
FW=((2,-2,1),(1,-2,1))        # white face, lying, wing at the red edge
E1=((-2,2,-1),(-2,1,-1)); E2=((-1,2,2),(-1,1,2))
THIRD={'red c2':((2,2,1),(2,1,1)),'red c4':((2,2,-1),(2,1,-1)),'green c2':((1,2,-2),(1,1,-2)),'green c4':((-1,2,-2),(-1,1,-2))}
OK=[(n,s) for n,s in OPTS if cpos(s)==(0,2,0)]
def lift(b):
    n=ntop(b); out=[]
    for name,s in OK:
        nb=bseq(b,s)
        if nb is None or not good_bars(nb) or ntop(nb)<=n: continue
        out.append((len(s),' '.join(s),nb))
    return out
for t,E3 in THIRD.items():
    b0=list(HOME)
    for e,d in zip([E1,E2,E3],[VO,HB,FW]):
        b0[HOME.index(e)]=d
    b0=tuple(b0)
    print(t,'| up',ntop(b0),'| blocked:',''.join(f for f in 'UuDdRrLlFfBb' if lib.bmove(b0,f) is None), flush=True)
    best=None
    for l1,s1,b1 in sorted(lift(b0))[:60]:
        for l2,s2,b2 in sorted(lift(b1))[:60]:
            for l3,s3,b3 in lift(b2):
                if ntop(b3)==8:
                    c=(l1+l2+l3,s1,s2,s3)
                    if best is None or c<best: best=c
    print('   best 3-lift plan:',best, flush=True)
