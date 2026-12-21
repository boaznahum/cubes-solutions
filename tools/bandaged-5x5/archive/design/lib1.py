from lib import *
import itertools, collections, pickle
def slot(pq):
    p,q=pq
    return (p,q) if m.kind(p)=="wing" else (q,p)
TOP_SLOTS={slot(HOME[i]) for i in WXI}
def comm_tools():
    B2=[[x] for x in ALL]+[[x,y] for x in ALL for y in ALL]
    tools={}
    for A in SINGLES:
        for B in B2:
            for seq in ([A]+B+inv([A])+inv(B), B+[A]+inv(B)+inv([A])):
                b=bseq(HOME,seq)
                if b is None: continue
                if any(b[i]!=HOME[i] for i in range(len(HOME)) if i not in WXI): continue
                moved=[i for i in WXI if b[i]!=HOME[i]]
                if len(moved)!=1: continue
                st=run_full(seq)
                if not frame_ok(st): continue
                i=moved[0]; src=slot(b[i]); dst=slot(HOME[i])
                ins=inv(seq)   # brings pair from src to dst
                key=(src,dst)
                if key not in tools or len(ins)<len(tools[key]): tools[key]=ins
    return tools
if __name__=="__main__":
    t=comm_tools(); pickle.dump(t,open('ins.pkl','wb'))
    srcs={s for s,d in t}
    print(len(t),'tools; sources covered',len(srcs))
    allslots=set()
    for p in m.POSITIONS:
        if m.kind(p)!="wing": continue
        for q in m.POSITIONS:
            if m.kind(q)=="x" and sum(abs(a-b) for a,b in zip(p,q))==1: allslots.add((p,q))
    cwwings={q for p,q in HOME if m.kind(p)=="corner"}
    cand={s for s in allslots if s[0] not in cwwings} - TOP_SLOTS
    print('possible non-home slots', len(cand), 'uncovered', sorted(cand-srcs))
