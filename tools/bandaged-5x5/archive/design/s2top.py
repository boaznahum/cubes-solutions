import io, contextlib, pickle, collections
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
exec(open('s2cases.py').read().split("ALIGN=")[0].split("with contextlib")[0])
exec("\n".join(l for l in open('s2cases.py').read().split("ALIGN=")[0].split("\n")[3:]))
res=pickle.load(open('s2cases.pkl','rb'))
good={pq for pq,f in res.items() if f}
start=list(HOME); start[I]=((1,2,2),(1,2,1)); start=tuple(start)
MV=[a+s for a in ["F","R","L","B","D","r","l","f","b","d","u","Fw","Rw","Lw","Bw","Dw","Uw","U"] for s in ("","'","2")]
def ok_other(b):
    if any(b[j]!=HOME[j] for j in range(len(HOME)) if j not in WXI): return False
    return all(slot(b[j]) in TOPS for j in WXI if j!=I) and slot(b[I]) not in TOPS
seen={start:[]}; fr=[start]; hits=[]
for depth in range(4):
    nf=[]
    for s in fr:
        for mv in MV:
            n=bmove(s,mv)
            if n is None or n in seen: continue
            seen[n]=seen[s]+[mv]; nf.append(n)
            if done(n) or (ok_other(n) and n[I] in good and {slot(n[j]) for j in WXI if j!=I}=={slot(HOME[j]) for j in WXI if j!=I}): hits.append((seen[n], n[I]))
    fr=nf
    if hits: break
for h,pq in sorted(hits,key=lambda t:len(t[0]))[:15]: print(' '.join(h),'->',desc(*pq) if not slot(pq)==((1,2,2),(1,1,2)) else 'HOME')
