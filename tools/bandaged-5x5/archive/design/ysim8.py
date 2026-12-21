from ysim7 import *
import ysim3
def lib(core_sets):
    L={}
    for k,algs in core_sets.items():
        L[k]=[]
        for a in algs: L[k]+= [a, mirror(a)]
    L['slice']=["r","r'","f","f'"]
    return L
VARIANTS={
 'A': {'flat':["r' Dw r"], 'side':["Bw r' Bw'"], 'stand':["r Dw r' Dw' r'"]},
 'B': {'flat':["r' Dw r"], 'side':["Bw r' Bw'","Fw d' Fw'"], 'stand':["r Dw r' Dw' r'"]},
 'C': {'flat':["r' Dw r"], 'side':["Bw r' Bw'","Fw d' Fw'"], 'stand':["r Dw r' Dw' r'","Fw Rw f2 Rw' Fw'"]},
 'D': {'flat':["r' Dw r","Bw r Bw'"], 'side':["Bw r' Bw'","Fw d' Fw'"], 'stand':["r Dw r' Dw' r'","Fw Rw f2 Rw' Fw'"]},
}
S=pickle.load(open('ylayer_states.pkl','rb'))
for name,v in VARIANTS.items():
    ysim3.OPTS=list(options6(lib(v)))
    ok=0; nos=0; sw=0
    for s in S[:60]:
        g,used,st=solve3(s); ok+=g; k=sum(u.startswith('sideways') for u in used); sw+=k; nos+= g and k==0
    print(name,'ok',ok,'no sideways',nos,'sideways steps',sw,flush=True)
