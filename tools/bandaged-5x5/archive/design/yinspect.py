from ystep2 import *
from cases import case
def blk(b):
    return ''.join(f for f in 'DdRrLlFfBb' if bmove(b,f) is None)
S=pickle.load(open('ylayer_states.pkl','rb'))
for s in S[:8]:
    g,used,st=solve(s)
    b=cur_bars(st)
    print(g,len(used),'blocked:',blk(b),'strays:',sorted(case(b[i]) for i in WXI if slot(b[i]) not in TOP_SLOTS))
