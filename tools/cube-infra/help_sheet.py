"""The pictures of help_preview.cjs side by side, for Boaz (#226): colours.png, help-en.png, help-he.png, small.png.
   cd OUTDIR && python3 REPO/tools/cube-infra/help_sheet.py      (OUTDIR: that of help_preview.cjs, run with 320 and with 390)"""
from PIL import Image,ImageDraw,ImageFont
O=lambda n:Image.open(n+'.png').convert('RGB')
W=780; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34)
H=330;s=Image.new('RGB',(W+60,3*(H+70)+20),'#ddd');d=ImageDraw.Draw(s)
for k,(l,n) in enumerate([('A  purple (my advice)','purple'),('B  orange','orange'),('C  green','green')]):
    y=k*(H+70)+14;d.text((30,y),l,fill='#111',font=f);s.paste(O('390-en-guiding-'+n).crop((0,0,W,H)),(30,y+48))
s.save('colours.png')
def j(names,o):
    i=[O(n) for n in names];h=max(a.height for a in i);s=Image.new('RGB',(sum(a.width+24 for a in i)-24,h),'#ddd');x=0
    for a in i:s.paste(a,(x,0));x+=a.width+24
    s.save(o)
j(['390-en-guiding-purple','390-en-help','390-en-help-end'],'help-en.png');j(['390-he-guiding-purple','390-he-help','390-he-help-end'],'help-he.png');j(['320-en-guiding-purple','320-he-guiding-purple','320-en-help-end','320-he-help'],'small.png')
