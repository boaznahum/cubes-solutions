"""One part of the guide as a single file with its pictures inside, to open from a chat before it is on the site.

    python3 tools/beginner-3x3/step_file.py OUT.html [FIRST_ID END_ID]     # default: step 4a; from the heading FIRST_ID to the heading END_ID

Links into the app and to other parts of the guide go to the live site.
"""
import base64
import os
import re
import sys

GUIDE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'guides', 'beginner-3x3')
SITE = 'https://boaznahum.github.io/cubes-solutions/'
out, first, end = (sys.argv[1:] + ['yellow-cross-4a-yellow-up-on', 'yellow-cross-4b-the-cross-s'])[:3]
html = open(os.path.join(GUIDE, 'index.html'), encoding='utf-8').read()
start = lambda i: html.rindex('<h', 0, html.index(f'id="{i}"'))
part = html[start(first):start(end)]
picture = lambda m: 'src="data:image/svg+xml;base64,' + base64.b64encode(open(os.path.join(GUIDE, m[1]), 'rb').read()).decode() + '"'
part = re.sub(r'src="(img/[^"?]+)[^"]*"', picture, part)
part = part.replace('href="../../', f'href="{SITE}')
part = re.sub(r'href="#([^"]+)"', lambda m: m[0] if f'id="{m[1]}"' in part else f'href="{SITE}guides/beginner-3x3/#{m[1]}"', part)
css = open(os.path.join(GUIDE, '..', 'assets', 'style.css'), encoding='utf-8').read()
with open(out, 'w', encoding='utf-8') as f:
    f.write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>3x3 guide, a preview</title><style>{css}</style></head><body><main>{part}</main></body></html>')
