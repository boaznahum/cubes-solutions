"""Make a preview copy of the 3x3 beginner guide and its cheat sheet, to publish as a private Claude artifact so that
Boaz can look at new pictures before they go to main.

    python3 tools/beginner-3x3/preview_page.py DIR

DIR/img holds the new pictures (real3d_guide.py --out DIR). Writes DIR/guide.html (the page, without its doctype and
head tags: the artifact adds them), DIR/cheat-sheet.html and DIR/assets/, all with links that work side by side.
"""
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GUIDE = os.path.join(ROOT, "guides", "beginner-3x3")
LIVE = "https://boaznahum.github.io/cubes-solutions/guides/"
out = os.path.abspath(sys.argv[1])
os.makedirs(os.path.join(out, "assets"), exist_ok=True)
os.makedirs(os.path.join(out, "assets", "logo"), exist_ok=True)
for a in ("style.css", "zoom.js", "logo.js", "logo/logo-round-96.png", "logo/logo-round-big.webp"):
    shutil.copy(os.path.join(ROOT, "guides", "assets", a), os.path.join(out, "assets", a))
for page in ("index.html", "cheat-sheet.html"):
    s = open(os.path.join(GUIDE, page)).read()
    s = re.sub(r"(img/[\w-]+\.svg)\?v=\w+", r"\1", s).replace("../assets/", "assets/")
    s = s.replace('href="./"', 'href="index.html"').replace('href="../', f'href="{LIVE}')
    if page == "index.html":
        s = re.sub(r"<!doctype[^>]*>|</?(html|head|body)\b[^>]*>|<meta charset[^>]*>|<meta name=.viewport[^>]*>", "",
                   s, flags=re.I)
        page = "guide.html"
    open(os.path.join(out, page), "w").write(s.strip() + "\n")
missing = [m for p in ("guide.html", "cheat-sheet.html") for m in re.findall(r"img/[\w-]+\.svg", open(os.path.join(out, p)).read())
           if not os.path.exists(os.path.join(out, m))]
print("missing pictures:", sorted(set(missing)) or "none")
