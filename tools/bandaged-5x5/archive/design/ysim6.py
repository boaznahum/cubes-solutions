from ysim3 import *
import lib
for mv in ['y',"y'",'y2']: lib.SPEC[mv]=m.move_spec(mv)
import lib1
for mv in ['y',"y'",'y2']: lib1.P[mv]=m.perm(mv)
import ysim, ysim3
def mirror(alg):
    mp={'R':'F','F':'R','L':'B','B':'L','U':'U','D':'D','E':'E','M':'S','S':'M'}
    out=[]
    for mv in alg.split():
        base=mv.rstrip("'2"); suf=mv[len(base):]
        nb=(mp[base[0]] if base[0].isupper() else mp[base[0].upper()].lower())+base[1:]
        nsuf={'':"'","'":'','2':'2'}[suf]
        out.append(nb+nsuf)
    return ' '.join(out)
CORE={'flat':"r' Dw r", 'side':"Bw r' Bw'", 'stand':"r Dw r' Dw' r'"}
LIB6={k:[v,mirror(v)] for k,v in CORE.items()}
LIB6['slice']=["r","r'","f","f'"]
YS=[[],['y'],['y2'],["y'"]]
def options6(lib):
    for name,algs in lib.items():
        for a in algs:
            A=a.split()
            for Y in YS:
                for u in UA:
                    for d in DB:
                        yield name, Y+u+d+A+inv(u)+inv(Y)
if __name__=="__main__":
    print(LIB6)
    ysim3.OPTS=list(options6(LIB6))
    S=pickle.load(open('ylayer_states.pkl','rb'))
    ok=0; nos=0; c=collections.Counter()
    for s in S[:60]:
        g,used,st=solve3(s); ok+=g; c.update(used); nos+= g and not any(u.startswith('sideways') for u in used)
    print('ok',ok,'no sideways',nos,c)
