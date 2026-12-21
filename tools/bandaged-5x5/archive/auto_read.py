"""Usage: python3 auto_read.py DIR  (DIR has grids.py with PH grids). Fits photo holds, builds the state, saves DIR/state.pkl."""
import sys, os, shutil, subprocess, pickle, re
d=sys.argv[1]
for f in ['read.py','brute2.py','state.py','full.py']:
    shutil.copy(os.path.join('align2',f), os.path.join(d,f))
g=open(os.path.join(d,'grids.py')).read()
s=open(os.path.join(d,'read.py')).read()
i=s.index('PH = {'); j=s.index('}\n',i)+2
s=s[:i]+g.strip()+'\n'+s[j:]
open(os.path.join(d,'read.py'),'w').write(s)
out=subprocess.run([sys.executable,'-c','from brute2 import search; search()'],cwd=d,capture_output=True,text=True).stdout
print(out)
best=out.splitlines()[0]
nbad=int(best.split(',')[0][1:]); ups=eval(best[best.index('{'):-1])
print('best fit errors:',nbad)
st=open(os.path.join(d,'state.py')).read()
st=re.sub(r"^UP = .*$", "UP = "+repr(ups), st, flags=re.M)
open(os.path.join(d,'state.py'),'w').write(st)
r=subprocess.run([sys.executable,'-c','import pickle; from full import STATE; pickle.dump(STATE,open("state.pkl","wb")); print("state ok")'],cwd=d,capture_output=True,text=True)
print(r.stdout, r.stderr[-800:])
