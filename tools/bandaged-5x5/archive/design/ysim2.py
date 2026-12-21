from ysim import *
PRE=[[],['D'],["D'"],['D2'],['d'],["d'"],['d2']]
def options2(lib):
    for name,algs in lib.items():
        for a in algs:
            A=a.split()
            for P in PRE:
                for u in UA:
                    for d in DB:
                        yield name+('+P' if P else ''), u+P+d+A+inv(u)
import ysim
ysim.options=options2
if __name__=="__main__":
    S=pickle.load(open('ylayer_states.pkl','rb'))
    ok=0; c=collections.Counter(); stuck=collections.Counter()
    for s in S[:int(sys.argv[1])]:
        g,used,st=solve(s); ok+=g; c.update(used)
        if not g:
            b=cur_bars(st); stuck[tuple(sorted(case(b[i]) for i in WXI if slot(b[i]) not in TOP_SLOTS))]+=1
    print('ok',ok,'used',c)
    for k,v in stuck.most_common(10): print(v,k)
