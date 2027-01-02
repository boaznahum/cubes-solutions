"""Keeps the colours that the 2x2x3 app reads from made-up photos, so that a rule of src/assemble.js can be tried on hundreds of sets in seconds: photo_rules.mjs. The sets: apps/2x2x3/test/make_photos.py.
    python3 tools/2x2x3/photo_rules.py OUT.jsonl DIR light,uneven,shapes 0 1 2      # the cubes 0 1 2 of DIR; what OUT has already isn't read again"""
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../apps/2x2x3/test')); os.environ['FACES']='1'; import photos as P
from concurrent.futures import ThreadPoolExecutor
out, base, kinds, nums = sys.argv[1], sys.argv[2], sys.argv[3].split(','), sys.argv[4:]
sets={'light':P.LIGHTS,'uneven':P.UNEVEN,'shapes':P.SHAPES}
done={json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set()
jobs=[(n,x) for n in nums for k in kinds for x in sets[k]]
def go(a):
    n,x=a; d=f'{base}/{n}'; t=json.load(open(d+'/truth.json'))
    r=P.read([f'{d}/{k}.jpg' for k in range(1,7)], {**P.LIGHTS,**P.UNEVEN}.get(x,P.LIGHTS['as it is']), P.SHAPES.get(x,lambda im:im))
    if '\n' in (r.get('error') or ''): print(r['error']); os._exit(1)      # the reader itself is broken
    return {'id':f'{n} {x}','light':t['light'],'truth':t['squares'],'faces':r.get('faces'),'glare':r.get('glare'),'kind':r.get('kind'),'sure':r.get('sure'),'error':r.get('error')}
with ThreadPoolExecutor(4) as p, open(out,'a') as f:
    for r in p.map(go,[j for j in jobs if f'{j[0]} {j[1]}' not in done]): f.write(json.dumps(r)+'\n'); f.flush()
