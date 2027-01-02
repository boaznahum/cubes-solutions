"""After the drawing: puts Step 1's new pictures in the page: width of each (file width / 3), ?v=, alt texts, one caption.

    python3 tools/polaris-cube/step1_in_page.py DIR VERSION        # DIR: the --out of real3d_guide.py; VERSION: 1231b
"""
import os
import re
import shutil
import sys

from PIL import Image
S,V=sys.argv[1],sys.argv[2]
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../guides/polaris-cube/"); c=open(P+"index.html").read()
R,B,K="The right side and the bottom float beside the puzzle","The bottom floats below the puzzle","The back and the bottom float beside the puzzle"
BASE=Image.open(f"{S}/s1-ex-1.webp").width                      # a picture with the right side: it fills a phone
faces={"ex-1":R,"ex-2":B,"ex-3":R,"ex-4":K,"ex-5":R,"ex-6":B,"ex-7":R,"hid-1":K,"hid-2":B,"hid-3":B,"hid-4":K,"hid-5":R,"down":R,"twisted":R}
for n,f in faces.items():
    w=Image.open(f"{S}/s1-{n}.webp").width
    m=re.search(rf'<img src="img/s1-{n}\.webp[^>]*>',c); old=m[0]
    new=re.sub(r"\?v=\w+","?v="+V,old); new=re.sub(r"max-width:\d+px",f"max-width:{round(w/3)}px",new)
    share=min(1,w/BASE)                                           # on a phone the puzzle is equally large in all: the width, or part of it
    new=re.sub(r"--phone:[^;]+;",f"--phone:min({share:.0%},{round(460*share)}px);",new)
    new,k=re.subn(r"The back, the right side and the bottom float beside(?: the puzzle)?|The hidden sides float beside the puzzle",f,new); assert k==1,n
    c=c.replace(old,new); shutil.copy(f"{S}/s1-{n}.webp",P+"img/")
def r(a,b):
    global c
    assert c.count(a)==1 or b in c,a
    c=c.replace(a,b)
r("corner 1 at the bottom back right, seen on the floating faces.","corner 1 at the bottom back right, seen only on the bottom face.")
r("Corner 1 is behind it, you see it only on the floating faces.","Corner 1 is behind it, you see it only on the bottom face.")
open(P+"index.html","w").write(c)
