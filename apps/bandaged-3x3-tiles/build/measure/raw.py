"""Photos as raw points for tune.mjs, as the page makes them: at most 900 px on the short side.
    python3 build/measure/raw.py OUT_FOLDER ../../tools/bandaged-3x3-tiles/photos/{scrambled,scrambled-blurred,solved}-{white,yellow,red,orange,green,blue}.jpg"""
import sys,os
from PIL import Image, ImageOps
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for f in sys.argv[2:]:
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGBA'); k=min(1,900/min(im.size)); im=im.resize((round(im.width*k),round(im.height*k)))
    open(os.path.join(out,os.path.basename(f)[:-4]+'.raw'),'wb').write(im.width.to_bytes(4,'little')+im.height.to_bytes(4,'little')+im.tobytes())
