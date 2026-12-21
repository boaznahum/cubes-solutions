import sys,os,pickle
sys.path.insert(0,'guides/bandaged-5x5')
import model as m
ST=pickle.load(open('tools/bandaged-5x5/archive/align2/state_after_step1.pkl','rb'))
cs=''.join(m.facelet(ST,f,r,c) for f in 'URFDLB' for r in (1,3,5) for c in (1,3,5))
print(cs)
for f,i in zip('URFDLB',range(6)): print(f, cs[9*i:9*i+9])
os.makedirs('tools/bandaged-5x5/archive/tpwork',exist_ok=True)
os.chdir('tools/bandaged-5x5/archive/tpwork')
if not os.path.exists('twophase'): os.symlink('tools/bandaged-5x5/archive/twophase_tables','twophase')
import twophase.solver as sv
print(sv.solve(cs,0,10))
