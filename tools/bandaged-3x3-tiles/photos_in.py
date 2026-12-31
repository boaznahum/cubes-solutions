#!/usr/bin/env python3
"""Boaz's photos of 31 December 2026 into photos/: cut to the cube and the table, no EXIF, at most 1600 px. Run once.

    python3 tools/bandaged-3x3-tiles/photos_in.py FOLDER_WITH_THE_UPLOADS
"""
import sys
from pathlib import Path
from PIL import Image, ImageOps
P = {  # upload: name, cut (as if the long side were 2000 points), None = whole
 '566eea5e':('solved-white',None),'d4632c7a':('solved-yellow',None),'6087fd21':('solved-green',None),'949acd43':('solved-red',None),
 '3730a139':('solved-blue',None),'1b51ee4c':('solved-orange',(700,250,1600,1100)),'fbe3d875':('solved-orange-near',None),
 'dcec8eac':('solved-corner-white-blue-orange',(100,500,1420,1800)),'40d0382e':('solved-corner-red-green-yellow',(300,620,1350,1620)),
 'c26627c9':('solved-corner-spare',(600,200,1700,1250)),
 '1371d4af':('half-turned-blue',(60,300,1500,1900)),'9f61dfeb':('half-turned-orange',(80,470,1420,1800)),
 '48dee9f3':('scrambled-corner-1',None),'3fb1f1bf':('scrambled-corner-2',None),'0eafb7fd':('scrambled-corner-3',None),'90fa8e14':('scrambled-corner-4',None),
 '2a957ebd':('scrambled-blurred-white',None),'e0fcc3ba':('scrambled-blurred-yellow',None),'190347bb':('scrambled-blurred-green',None),
 'b30c8604':('scrambled-blurred-red',None),'130f5b93':('scrambled-blurred-blue',None),'45bb0501':('scrambled-blurred-orange',None),
 '59e684ed':('scrambled-white',None),'61a2439f':('scrambled-yellow',(0,345,1500,2000)),'db60d8d3':('scrambled-red',(0,200,1500,2000)),
 '9c10591d':('scrambled-green',(0,150,1500,2000)),'38ed479a':('scrambled-orange',None),'4c7b92a8':('scrambled-blue',None)}
out = Path(__file__).parent / 'photos'; out.mkdir(exist_ok=True)
for key, (name, cut) in P.items():
    im = ImageOps.exif_transpose(Image.open(next(Path(sys.argv[1]).glob(key + '*')))).convert('RGB')
    if cut: im = im.crop([round(v * max(im.size) / 2000) for v in cut])
    im.thumbnail((1600, 1600)); clean = Image.new('RGB', im.size); clean.paste(im); clean.save(out / f'{name}.jpg', quality=88)
