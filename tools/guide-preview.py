"""A guide of any branch as a folder that Boaz can read on the phone before it is live. The live guide isn't touched.

1. On the site, at an address that no page links to (Boaz, 2026-12-26: "don't add it to the main page, so only us can read it"):
   OUTDIR is preview/GUIDE; push it to main, and the address is https://boaznahum.github.io/cubes-solutions/preview/GUIDE/.
   When the guide itself is live, delete preview/GUIDE.
2. Or as a Claude artifact: OUTDIR is a scratch folder.

    git fetch origin +refs/heads/BRANCH:refs/remotes/origin/BRANCH       (FETCH_HEAD changes when a wait line fetches)
    python3 tools/guide-preview.py skewb origin/claude/skewb-guide OUTDIR "What is new, and what to decide" [story]

The last word is the id of the heading that the note at the top leads to. For an artifact publish every file of OUTDIR
(publish_files: the printed list), always into the same artifact of that guide.
"""
import html
import os
import re
import shutil
import subprocess
import sys

guide, ref, out, note = sys.argv[1:5]
go = sys.argv[5] if len(sys.argv) > 5 else ""
SITE = "https://boaznahum.github.io/cubes-solutions/guides/"


def show(path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, check=True).stdout


files = {}
for page in ("index.html", "cheat-sheet.html", "cheat-sheet-bw.html"):
    try:
        t = show(f"guides/{guide}/{page}").decode()
    except subprocess.CalledProcessError:
        continue
    for shared in re.findall(r'(?:src|href)="\.\./(assets/[^"?#]+)', t):
        files[shared] = show("guides/" + shared)
    for own in re.findall(r'(?:src|srcset|href)="((?!https?:|mailto:|\.\./|#|data:)[^"?#]+\.(?:svg|png|jpg|webp|js|css|json))', t):
        files[own] = show(f"guides/{guide}/{own}")
    t = t.replace('"../assets/', '"assets/')
    t = re.sub(r'href="\.\./', f'href="{SITE}', t)
    t = t.replace("</title>", '</title>\n<meta name="robots" content="noindex">', 1)
    if page == "index.html":
        link = f' <a href="#{go}"><strong>Go there</strong></a>' if go else ""
        main = re.search("<main[^>]*>", t)[0]
        t = t.replace(main, main + '\n  <p style="background:#ffe27a;color:#1a1a1a;padding:12px 14px;border-radius:10px">'
                      f'<strong>Preview: not finished yet, and no page links to it.</strong> {html.escape(note)}{link}</p>', 1)
        t = t.replace("</title>", '</title>\n<meta name="claude:search" content="Preview of a puzzle guide: how to solve it step by step, '
                      'with drawn pictures of the cube and moves. A page to read on a phone before it goes on the site.">', 1)
    files[page] = t.encode()
if "index.html" not in files:
    sys.exit(f"no guides/{guide}/index.html in {ref}")
if os.path.exists(os.path.join(out, "index.html")):      # an older preview: its files that are gone must go too
    shutil.rmtree(out)
for name, data in files.items():
    path = os.path.join(out, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "wb").write(data)
    print(name)
