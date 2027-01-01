"""Puts the pictures of a guide's preview inside its pages, for a private artifact without a list of hundreds of files.

    python3 tools/preview-one-file.py OUTDIR        after tools/guide-preview.py GUIDE BRANCH OUTDIR "note"

Only the phone's pictures are kept (no -wide ones), so a computer shows those too. Then publish the pages and assets/ of OUTDIR."""
import base64
import os
import re
import sys
import urllib.parse

out = sys.argv[1]


def inside(m):
    path = os.path.join(out, m[2].split("?")[0])
    data = open(path, "rb").read()
    if path.endswith(".svg"):
        return f'{m[1]}="data:image/svg+xml,{urllib.parse.quote(data.decode(), safe="/:;=,+ ()-_.!*@")}"'
    return f'{m[1]}="data:image/{path.rsplit(".", 1)[1]};base64,{base64.b64encode(data).decode()}"'


for page in [p for p in os.listdir(out) if p.endswith(".html")]:
    t = open(os.path.join(out, page), encoding="utf-8").read()
    t = re.sub(r'<source [^>]*srcset="img/[^>]*>', "", t)
    t = re.sub(r'\b(src|href)="(img/[^"]+)"', inside, t)
    assert '"img/' not in t, page
    open(os.path.join(out, page), "w", encoding="utf-8").write(t)
    print(page, f"{len(t.encode()) / 2**20:.1f} MB")
