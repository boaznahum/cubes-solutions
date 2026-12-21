import sys,os,pickle
sys.path.insert(0,'tools/bandaged-5x5/archive/align'); sys.path.insert(0,'guides/bandaged-5x5')
os.chdir('tools/bandaged-5x5/archive/align'); from full import STATE
import model as m
os.chdir('guides/bandaged-5x5')
import twophase.solver as sv
cs=''.join(m.facelet(STATE,f,r,c) for f in 'URFDLB' for r in (1,3,5) for c in (1,3,5))
print(cs)
sol=sv.solve(cs,0,20)  # optimal-ish within 20s
print(sol)
mv=[]
for t in sol.split('(')[0].split():
    f,n=t[0],int(t[1]); mv.append(f+'w'+{1:'',2:'2',3:"'"}[n])
st=m.run(' '.join(mv),STATE,m.BARS,check=True)
print(len(mv),' '.join(mv),'frame ok',m.frame_ok(st))
pickle.dump(mv,open('tools/bandaged-5x5/archive/design/frame_tp.pkl','wb'))
