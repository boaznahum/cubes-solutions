"""One small page with phone screenshots of the changed parts of the guide, for a yes before they go live.

    python3 tools/bandaged-5x5/preview_page.py SHOTS_DIR OUT.html "TITLE" "FILE.png|FROM-TO|what is new" ...

FILE.png: a screenshot that page-cuts.js made in SHOTS_DIR (WIDTH=390 SCALE=2). FROM-TO: the part of it to show, in the
page's pixels from its top (empty = all). The pictures are inside the page, so that it can be sent as one file."""
import base64
import html
import io
import os
import sys

from PIL import Image

shots, out, title, *parts = sys.argv[1:]
rows = []
for i, part in enumerate(parts, 1):
    name, cut, says = part.split("|")
    im = Image.open(os.path.join(shots, name)).convert("RGB")
    if cut:
        top, end = (2 * int(x) for x in cut.split("-"))
        im = im.crop((0, top, im.width, min(im.height, end)))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=85)
    rows.append(f'<section><h2>{i}. {html.escape(says)}</h2><img alt="{html.escape(says)}" width="{im.width // 2}" height="{im.height // 2}" '
                f'src="data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode()}"></section>')
with open(out, "w", encoding="utf-8") as f:
    f.write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{html.escape(title)}</title><meta name="claude:search" content="Preview of changes to the bandaged 5x5 guide: phone screenshots of each changed part, with a line that says what is new. Not live yet.">
<style>:root{{color-scheme:light dark}}*{{box-sizing:border-box}}body{{margin:0;padding:20px 16px 40px;background:light-dark(#fff,#161615);color:light-dark(#1f1f1c,#ecebe6);font:16px/1.5 system-ui,sans-serif}}
main{{max-width:1240px;margin:auto}}h1{{font-size:26px;line-height:1.15;margin:0 0 6px}}h2{{font-size:17px;line-height:1.3;margin:0 0 10px}}p{{margin:0 0 20px}}
.parts{{display:flex;flex-wrap:wrap;gap:32px;align-items:flex-start}}section{{flex:0 1 390px;min-width:0}}img{{display:block;max-width:100%;height:auto;border:1px solid light-dark(#d5d3ca,#4a4944);border-radius:8px}}</style></head>
<body><main><h1>{html.escape(title)}</h1><p>As on a phone. Not live yet.</p><div class="parts">{''.join(rows)}</div></main></body></html>
""")
print("wrote", out, os.path.getsize(out) // 1024, "KB")
