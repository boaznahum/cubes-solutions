#!/usr/bin/env python3
"""One picture per guide, today beside "with arrows", for Boaz's question about the arrows (#119, #114, #118).

    python3 tools/manager/arrows_compare.py OUT.html      then shoot OUT.html at 390 px wide with Playwright

Compares origin/main with the branch claude/wizardly-heisenberg-rv6qki (fetch both first).
"""
import subprocess, base64, sys, pathlib
b='origin/claude/wizardly-heisenberg-rv6qki'; names={'void-cube':'Void Cube','void-cube-pyraminx':'Void Cube Pyraminx','star-square-1':'Star Square-1'}
def show(ref,f):
    r=subprocess.run(['git','show',f'{ref}:{f}'],capture_output=True); return r.stdout if r.returncode==0 else None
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
