"""Moves the photo tiles of the 2x2, Bandaged 3x3 and Polaris apps to apps/shared/photos.js (#209). Ran once: its result is commit 942598845, and on files already changed it stops with an assertion. Kept as the pattern for the 3x3 app.
    cd apps && python3 ../tools/cube-infra/to_shared_photos.py"""
import re,sys
def sub(s,a,b,n=1,flags=re.S):
    r,k=re.subn(a,lambda m:b,s,count=n,flags=flags); assert k>=1,(a[:60]); return r
ST="state: p => (!p.sure ? ['Tap: show the corners'] : p.again ? [p.again] : ['Found', true])"
for app in ('2x2','bandaged-3x3-tiles'):
    f=app+'/src/app.js'; s=open(f).read()
    s=re.sub(r"Object\.assign\(p, (findFace\(.*?\))\); p\.n = 1; while .*?\n  photos = \[\.\.\.photos, p\]\.sort\(.*?\n", lambda m:"photos = added(photos, Object.assign(p, %s));\n"%m[1], s, count=1, flags=re.S); assert 'added(photos' in s
    s=sub(s,r"function thumbs\(\) \{\n.*?\n\}\n","function thumbs() { tiles($('thumbs'), photos, coming, { T, net, open: corners, away, %s }); }\n"%ST)
    s=sub(s,r"/\*\* The photos that the text speaks of are brought.*?\*/\nfunction toRed\(\) \{\n.*?\n\}\n","")
    s=sub(s,r'/\*\* "photo 3", "photos 2 and 5".*?\n.*?\n',"")
    s=sub(s,r"toRed\(\)","toNamed($('thumbs'), $('problem'))",0)
    s=s.replace(', trash }',' }',1)
    s=sub(s,r"(?<=shared/cubes\.js';)\n","\nimport { added, called, tiles, toNamed } from '../../shared/photos.js';\n")
    s=re.sub(r"`P\$\{called\((photos\.filter\(p => p\.again\)|least)\)\.slice\(1\)\}",lambda m:"`${called(%s, true)}"%m[1],s); s=re.sub(r" P\$\{called\((least)\)\.slice\(1\)\}"," ${called(least, true)}",s)
    assert '.slice(1)}' not in s or 'called' not in s.split('.slice(1)}')[0][-40:]
    open(f,'w').write(s)
f='polaris-cube/src/album.js'; s=open(f).read()
s=s.replace("import { trash } from '../../shared/cubes.js';","import { added, called, tiles, toNamed } from '../../shared/photos.js';")
s=re.sub(r"Object\.assign\(p, findFace\(p\.img\)\); p\.n = 1;.*?\n.*?\n","photos = added(photos, Object.assign(p, findFace(p.img)));\n",s,count=1)
s=sub(s,r"  function thumbs\(\) \{\n.*?\n  \}\n","  function thumbs() { tiles($('thumbs'), photos, coming, { T, net, open: corners, away, %s }); $('begin').classList.toggle('six', !!photos.length || !!coming); }\n"%ST)
s=sub(s,r"  /\*\* The photos that the text speaks of.*?\*/\n  function toRed\(\) \{\n.*?\n  \}\n","")
s=sub(s,r"  const listed = l => .*?\n","")
s=sub(s,r"toRed\(\)","toNamed($('thumbs'), $('reading'))",0); s=re.sub(r"Called\(l\)","called(l, true)",s)
open(f,'w').write(s)
