from ysim8 import *
import ysim3
E={'flat':["r' Dw r","Bw r Bw'"], 'side':["Bw r' Bw'","Fw d' Fw'","F' r2 F","R d2 R'","R' b2 R","F l2 F'"],
   'stand':["r Dw r' Dw' r'","Fw Rw f2 Rw' Fw'"]}
F={'flat':["r' Dw r"], 'side':["Bw r' Bw'","F' r2 F","R d2 R'"], 'stand':["r Dw r' Dw' r'","Fw Rw f2 Rw' Fw'"]}
for name,v in [('E',E),('F',F)]:
    ysim3.OPTS=list(options6(lib(v)))
    ok=0; nos=0; sw=0
    for s in S[:60]:
        g,used,st=solve3(s); ok+=g; k=sum(u.startswith('sideways') for u in used); sw+=k; nos+= g and k==0
    print(name,'ok',ok,'no sideways',nos,'sideways steps',sw,flush=True)
