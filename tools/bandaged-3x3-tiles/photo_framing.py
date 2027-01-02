#!/usr/bin/env python3
"""Shows Boaz how to frame a photo: left his photo with the cut corner marked, right the same with space around.
The places of the marks fit his photo IMG_4947 (31 December 2026).

    python3 tools/bandaged-3x3-tiles/photo_framing.py PHOTO.jpg OUT.png
"""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
im=ImageOps.exif_transpose(Image.open(sys.argv[1])).convert('RGB').resize((750,1000))
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
W=Image.new('RGB',(1640,1130),'white'); d=ImageDraw.Draw(W)
W.paste(im,(40,90)); d.rectangle((40,90,790,1090),outline='#888',width=3)
d.text((40,25),'Now: the corner is cut off',font=F(34),fill='#c00000')
d.ellipse((690,270,850,560),outline='#e000a0',width=9)
# wished: the same photo smaller, on a soft copy of its own background
bg=Image.new('RGB',(750,1000),(214,215,221))
s=im.resize((510,680)); m=Image.new('L',s.size,0); ImageDraw.Draw(m).rectangle((25,25,509,655),fill=255)
m=m.filter(ImageFilter.GaussianBlur(10)); ImageDraw.Draw(m).rectangle((470,120,509,480),fill=255)
bg.paste(s,(125,170),m)
W.paste(bg,(850,90)); d.rectangle((850,90,1600,1090),outline='#888',width=3)
d.text((850,25),'Wanted: space on all sides',font=F(34),fill='#007a30')
for a,b in [((975,600),(860,600)),((1475,600),(1590,600)),((1225,295),(1225,105)),((1225,830),(1225,1075))]:
    d.line((a,b),fill='#007a30',width=7)
    for p,q in ((a,b),(b,a)):
        dx=(p[0]>q[0])-(p[0]<q[0]); dy=(p[1]>q[1])-(p[1]<q[1])
        d.polygon([p,(p[0]-22*dx+12*dy,p[1]-22*dy+12*dx),(p[0]-22*dx-12*dy,p[1]-22*dy-12*dx)],fill='#007a30')
W.save(sys.argv[2])
