"""The net that the 2x2x3 app finds in each of six photos, drawn on them: green when it is sure, red when it asks for the corners. To see why a set is read wrong.
    python3 tools/2x2x3/photos_found.py DIR OUT.jpg      DIR: one cube of apps/2x2x3/test/make_photos.py (1.jpg ... 6.jpg)"""
import os, sys, json, subprocess, tempfile, numpy as np
from PIL import Image, ImageDraw
there = sys.argv[1]; A = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../apps/2x2x3')) + '/'
js="""import {findFace,readFace} from '%ssrc/photos.js'; import fs from 'node:fs'; const [w,h]=[660,880]; console.log(JSON.stringify(process.argv.slice(1).map(f=>{const b=fs.readFileSync(f),data=new Uint8ClampedArray(w*h*4);for(let i=0,j=0;i<b.length;i+=3,j+=4){data[j]=b[i];data[j+1]=b[i+1];data[j+2]=b[i+2];data[j+3]=255}const im={data,w,h},t=Date.now(),r=findFace(im);return {...r,ms:Date.now()-t,s:readFace(im,r).squares}})))"""%A
d=tempfile.mkdtemp(); ims=[Image.open(f'{there}/{k}.jpg').convert('RGB') for k in range(1,7)]
for k,im in enumerate(ims): np.asarray(im).tofile(f'{d}/{k}.raw')
r=json.loads(subprocess.run(['node','--input-type=module','-e',js,*[f'{d}/{k}.raw' for k in range(6)]],capture_output=True,text=True,check=True).stdout)
W=Image.new('RGB',(990,880))
for k,(im,f) in enumerate(zip(ims,r)):
    g=ImageDraw.Draw(im); q=[tuple(p) for p in f['q']]; g.line(q+[q[0]],fill=(0,255,0) if f['sure'] else (255,0,0),width=5); g.text((10,10),f"{f['kind']} {f['fit']:.2f}",fill=(255,0,255),font_size=50)
    W.paste(im.resize((330,440)),((k%3)*330,(k//3)*440)); print(k+1,f['kind'],round(f['fit'],2),f['sure'],f['ms'])
W.save(sys.argv[2])
