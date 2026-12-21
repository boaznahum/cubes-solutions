from ybidir import *
def singles(seq): return {mv[0] for mv in seq if 'w' not in mv and mv[0] not in 'MES'}
TF=((1,2,2),(1,1,2))
from ylib2 import orbit
srcs=[s for s in SLOTS if s not in TOP_SLOTS and s in orbit(TF) and case(s)!='flat-top']
for src in srcs:
    sols=search(src,TF)
    one=[s for s in sols if len(singles(s))==1]
    print(case(src),src,len(sols),'one-slice:',[' '.join(s) for s in one[:6]],flush=True)
