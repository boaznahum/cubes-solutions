#!/usr/bin/env python3
"""One picture per guide, today beside "with arrows", for Boaz's question about the arrows (#119, #114, #118).

    python3 tools/manager/arrows_compare.py OUT.html      then shoot OUT.html at 390 px wide with Playwright

Compares origin/main with the branch claude/wizardly-heisenberg-rv6qki (fetch both first).
"""
import subprocess, base64, sys, pathlib
b='origin/claude/wizardly-heisenberg-rv6qki'; names={'void-cube':'Void Cube','void-cube-pyraminx':'Void Cube Pyraminx','star-square-1':'Star Square-1'}
def show(ref,f):
    r=subprocess.run(['git','show',f'{ref}:{f}'],capture_output=True); return r.stdout if r.returncode==0 else None
if __name__ == '__main__':
    rows=''
    for d,n in names.items():
        changed=subprocess.run(['git','diff','--name-only','--diff-filter=M',f'origin/main...{b}','--',f'guides/{d}/img'],capture_output=True,text=True).stdout.split()
        pref=sorted(changed,key=lambda f:(0 if 'cheat-alg' in f else 1 if 'problem' in f else 2,f))
        if not pref: sys.stderr.write('none '+d+'\n'); continue
        f=pref[0]
        cell=lambda ref: f'<img src="data:image/svg+xml;base64,{base64.b64encode(show(ref,f)).decode()}">'
        rows+=f'<h2>{n}</h2><div class=r><figure>{cell("origin/main")}<figcaption>today</figcaption></figure><figure>{cell(b)}<figcaption>with arrows</figcaption></figure></div>'
        print(f)
    pathlib.Path(sys.argv[1]).write_text(f'<meta charset=utf-8><style>body{{margin:12px;font:16px sans-serif;background:#fff;width:366px}}h2{{font-size:18px;margin:10px 0 4px}}.r{{display:flex;gap:10px}}figure{{margin:0;width:178px;text-align:center}}img{{width:178px}}</style>{rows}')


def colours(out):
    """The Void Cube Pyraminx algorithm picture with its arrows in other colours than the orange outline:
        python3 -c "import runpy; runpy.run_path('tools/manager/arrows_compare.py')['colours']('OUT.html')"
    """
    f = 'guides/void-cube-pyraminx/img/cheat-alg1.svg'
    new, old = show(b, f).decode(), show('origin/main', f).decode()
    rows = ''
    for letter, name, fill, edge in (('A', 'white, black edge', '#ffffff', '#1f1f1c'), ('B', 'black, white edge', '#111111', '#ffffff'),
                                     ('C', 'pink, white edge', '#ff2bd6', '#ffffff')):
        svg = '\n'.join(line if line in old.split('\n') else line.replace('#1f1f1c', '\0').replace('#f08a24', fill).replace('\0', edge)
                        for line in new.split('\n'))
        rows += f'<h2>{letter}: {name}</h2><img src="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}">'
    pathlib.Path(out).write_text('<meta charset=utf-8><style>body{margin:12px;font:16px sans-serif;background:#fff;width:366px}'
                                 f'h2{{font-size:18px;margin:12px 0 4px}}img{{width:366px}}</style>{rows}')


def purple(out):
    """The two Void cubes with arrows as in the apps (purple, white edge), beside the orange outline:
        python3 -c "import runpy; runpy.run_path('tools/manager/arrows_compare.py')['purple']('OUT.html')"
    """
    rows = ''
    for name, f in (('Void Cube', 'guides/void-cube/img/problem.svg'), ('Void Cube Pyraminx', 'guides/void-cube-pyraminx/img/cheat-alg1.svg')):
        new, old = show(b, f).decode(), show('origin/main', f).decode().split('\n')
        svg = '\n'.join(line if line in old else line.replace('#1f1f1c', '\0').replace('#f08a24', '#8f35e6').replace('\0', '#ffffff')
                        for line in new.split('\n'))
        rows += f'<h2>{name}</h2><img src="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}">'
    pathlib.Path(out).write_text('<meta charset=utf-8><style>body{margin:12px;font:16px sans-serif;background:#fff;width:366px}'
                                 f'h2{{font-size:18px;margin:12px 0 4px}}img{{width:366px}}</style>{rows}')


FIVE = (('Mefferts Pocket Cube', 'mefferts-pocket-cube/img/xy-turns.svg'), ('Centre Orientation', 'centre-orientation/img/notation.svg'),
        ('3x3 Octahedron', '3x3-octahedron/img/turns.svg'), ('ShengShou 3-Layer', 'shengshou-3-layer-pentahedron/img/s2a.svg'),
        ('Five Axis 5x5', 'shengshou-five-axis-5x5/img/s1-case1.svg'))


def five(out):
    """The five guides with no team, one picture each, the live one above the one with purple arrows (branch claude/role-infra),
    on a sheet 780 px wide; shoot OUT.html with Playwright:
        python3 -c "import runpy; runpy.run_path('tools/manager/arrows_compare.py')['five']('OUT.html')"
    """
    cell = lambda ref, f: f'<img src="data:image/svg+xml;base64,{base64.b64encode(show(ref, "guides/" + f)).decode()}">'
    rows = ''.join(f'<h2>{n}. {name}</h2><div class=r><figure><figcaption>on the site</figcaption>{cell("origin/main", f)}</figure>'
                   f'<figure><figcaption>purple</figcaption>{cell("origin/claude/role-infra", f)}</figure></div>'
                   for n, (name, f) in enumerate(FIVE, 1))
    pathlib.Path(out).write_text('<meta charset=utf-8><style>body{margin:12px;font:15px sans-serif;background:#fff;width:756px}h2{font-size:18px;margin:14px 0 4px}'
                                 '.r{display:flex;gap:12px;align-items:flex-start}figure{margin:0;width:372px;text-align:center}img{width:372px;max-height:340px}</style>' + rows)
