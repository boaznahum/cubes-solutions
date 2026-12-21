import io, contextlib, pickle, collections
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
exec("\n".join(l for l in open('s2cases.py').read().split("ALIGN=")[0].split("\n")[3:]))
start=list(HOME); start[I]=((1,2,2),(1,2,1)); start=tuple(start)
MV=[a+s for a in ["F","R","L","B","D","r","l","f","b","d","Fw","Rw","Lw","Bw","Dw","Uw"] for s in ("","'","2")]
def expand(s0,depth,moves):
    seen={s0:[]}; fr=[s0]
    for _ in range(depth):
        nf=[]
        for s in fr:
            for mv in moves:
                n=bmove(s,mv)
                if n is None or n in seen: continue
                seen[n]=seen[s]+[mv]; nf.append(n)
        fr=nf
    return seen
Fw=expand(start,3,MV); print('fwd',len(Fw),flush=True)
# targets: home, or any two up tiles swapped (still 'all up')
tg=[HOME]
Bk={}
for T in tg:
    for k,v in expand(T,3,MV).items():
        if k not in Bk or len(v)<len(Bk[k]): Bk[k]=v
print('bwd',len(Bk),flush=True)
sols=[]
for k,v in Fw.items():
    if k in Bk: sols.append(v+inv(Bk[k]))
sols.sort(key=len)
for s in sols[:10]: print(len(s),' '.join(s))
print('n',len(sols))
