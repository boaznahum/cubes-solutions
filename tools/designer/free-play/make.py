#!/usr/bin/env python3
"""The Designer's sample "Play with the cube" as one file, to open on a phone:  python3 tools/designer/free-play/make.py OUT.html
The cube is the one of the 3x3 app, drawn by its own render.js; what the sample needs more is put in here and nowhere else, and is what IMPLEMENTATION.md asks for."""
import base64, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent; APPS = HERE.parents[2] / 'apps'; SRC = APPS / 'beginner-3x3/src'
def swap(text, *pairs):
    for a, b in pairs:
        assert text.count(a) == 1, ('not once in the file', a); text = text.replace(a, b)
    return text
MUL = "const times = (a, b) => Array.from({ length: 9 }, (_, i) => { const c = 3 * Math.floor(i / 3), r = i % 3; return a[r] * b[c] + a[3 + r] * b[c + 1] + a[6 + r] * b[c + 2]; });\n"
files = {'touch.js': (HERE / 'touch.js').read_text(),
  'cube.js': swap((SRC / 'cube.js').read_text(), ('[UDFBRLExyz]', '[UDFBRLMESxyz]'), ("  if (n === 'E') return [1, [0], times];", "  if (n === 'E') return [1, [0], times]; if (n === 'M') return [0, [0], times]; if (n === 'S') return [2, [0], 3 * times % 4];")),
  'render.js': swap((SRC / 'render.js').read_text(), ('export function solid(S, shown, marks, t) {', MUL + 'export function solid(S, shown, marks, t, view = ONE) {'),
    ('const moved = t && rotation(t.axis, t.angle), turnOf = p => (t && t.layers.includes(p[t.axis]) ? moved : ONE);', 'const moved = t && times(view, rotation(t.axis, t.angle)), turnOf = p => (t && t.layers.includes(p[t.axis]) ? moved : view);'), ('if (seen(ONE, n)) S.put(', 'if (seen(view, n)) S.put(')),
  'look.js': (SRC / 'look.js').read_text(), 'gl.js': (APPS / 'shared/gl.js').read_text(), 'marks.js': (APPS / 'shared/marks.js').read_text()}
todo = list(files)
while todo:      # whatever these files import too
    for n in re.findall(r" from '\.[^']*?([\w-]+\.js)'", files[todo.pop()]):
        if n not in files: p = SRC / n; files[n] = (p if p.exists() else APPS / 'shared' / n).read_text(); todo.append(n)
url = lambda t: 'data:text/javascript;base64,' + base64.b64encode(re.sub(r" from '\.[^']*?([\w-]+\.js)'", r" from 'x/\1'", t).encode()).decode()
maps = '<script type="importmap">{"imports":{' + ','.join(f'"x/{n}":"{url(t)}"' for n, t in files.items()) + '}}</script>'
pathlib.Path(sys.argv[1]).write_text((HERE / 'sample.html').read_text().replace('</head>', maps + '</head>'))
