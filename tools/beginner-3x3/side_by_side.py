# Puts pictures side by side, to look at many screenshots at once.
# python3 tools/beginner-3x3/side_by_side.py OUT.png HEIGHT FILE...
import sys
from PIL import Image,ImageDraw
out=sys.argv[1];h=int(sys.argv[2]);fs=sys.argv[3:]
ims=[Image.open(f).convert('RGB') for f in fs];ims=[i.resize((i.width*h//i.height,h)) for i in ims]
c=Image.new('RGB',(sum(i.width+10 for i in ims),h),(255,0,255));x=0
for i in ims:c.paste(i,(x,0));x+=i.width+10
c.save(out)
