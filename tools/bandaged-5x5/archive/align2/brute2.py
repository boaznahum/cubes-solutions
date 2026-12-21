from read import PH
import itertools
import model as m
OPP={'Y':'W','W':'Y','B':'G','G':'B','R':'O','O':'R'}
def cross(a,b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def build(orient, normal):
    st={}
    for f,(n0,rt0,up0,g) in PH.items():
        n=normal[f]; rt,up=orient[f]
        for r,row in enumerate(g,1):
            for c,cell in enumerate(row.split(),1):
                def P(rr,cc): return tuple(2*n[i]+(cc-3)*rt[i]+(3-rr)*up[i] for i in range(3))
                if cell=='.': continue
                st[(P(r,c),n)]=cell[0]
                if '=' in cell: st[(P(r,c+1),n)]=cell[0]
                if '|' in cell: st[(P(r+1,c),n)]=cell[0]
    return st
def nbad(st):
    k=0
    for p in m.POSITIONS:
        ns=[n for n in m.NORMAL.values() if any(p[i]==2*n[i] and n[i] for i in range(3))]
        if len(ns)<2: continue
        cols=[st[(p,n)] for n in ns]
        if len(set(cols))<len(cols) or any(OPP[a]==b for a in cols for b in cols): k+=1
    return k
def ups(n):
    return [u for u in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)] if sum(a*b for a,b in zip(u,n))==0]
std={f:PH[f][0] for f in PH}
mir=dict(std); mir['red'],mir['orange']=std['orange'],std['red']
def search():
  res=[]
  for name,normal in (('std',std),('mirror',mir)):
      faces=list(PH)
      # greedy-free exhaustive: 4^6
      for combo in itertools.product(*[ups(normal[f]) for f in faces]):
          orient={f:(cross(u,normal[f]),u) for f,u in zip(faces,combo)}
          res.append((nbad(build(orient,normal)),name,dict(zip(faces,combo))))
  res.sort(key=lambda t:t[0])
  for r in res[:5]: print(r)

if __name__=="__main__": search()
