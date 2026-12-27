"""Where does the finder for a cube without black edges (src/plain.js, #174) see the side? Draws it on each photo: pink = sure, black = not sure; prints the numbers behind it.
    python3 test/look_plain.py OUT.png PHOTO.jpg ..."""
import sys, subprocess, json, numpy as np, os, tempfile  # noqa: E401
from PIL import Image,ImageOps,ImageDraw
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; RAW=os.path.join(tempfile.mkdtemp(),'t.raw'); out=[]; ims=[]
for f in sys.argv[2:]:
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB'); k=min(1,900/min(im.size)); im=im.resize((round(im.width*k),round(im.height*k)))
    a=np.dstack([np.asarray(im),np.full((im.height,im.width),255,np.uint8)]); a.tofile(RAW)
    js=f"import fs from 'node:fs';import {{findPlain}} from '{A}src/plain.js';const d=new Uint8ClampedArray(fs.readFileSync('{RAW}'));const t=Date.now(),r=findPlain({{data:d,w:{im.width},h:{im.height}}});console.log(JSON.stringify({{...r,ms:Date.now()-t}}))"
    p=subprocess.run(['node','--input-type=module','-e',js],capture_output=True,text=True)
    if p.returncode: print(p.stderr[-600:]); sys.exit(1)
    r=json.loads(p.stdout); print(os.path.basename(f), 'SURE' if r.get('sure') else '-', {k:round(v,2) for k,v in r.items() if k not in('q','sure')})
    if r.get('q'): ImageDraw.Draw(im).polygon([tuple(x) for x in r['q']],outline=(255,0,255) if r['sure'] else (0,0,0),width=8)
    im.thumbnail((420,420)); ims.append(im)
w=max(i.width for i in ims);h=max(i.height for i in ims);n=6;m=Image.new('RGB',(w*min(n,len(ims)),h*-(-len(ims)//n)))
for k,i in enumerate(ims): m.paste(i,(k%n*w,k//n*h))
m.save(sys.argv[1])
