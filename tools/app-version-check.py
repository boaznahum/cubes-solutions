"""Before a push: an app that changed has a higher version number than the one on the site (Boaz, issue 97).
Compares the files here with origin/main (run `git fetch origin main` first). Tests, build scripts and documents don't count.
The newest line of src/notes.js, the release notes in the menu, is for this version (#135).
A file of apps/shared counts for every app that uses it, also through another shared file (#140).
    python3 tools/app-version-check.py"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
git = lambda *a: subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True)
number = lambda text: tuple(map(int, re.search(r"VERSION = '(\d+)\.(\d+)'", text).groups()))
def shared_of(app):
    """The shared files that this app loads: apps/shared/x.js"""
    seen, todo = set(), list((ROOT / app / 'src').glob('*.js')) + [ROOT / app / 'index.html']
    while todo:
        f = todo.pop()
        for name in re.findall(r"""["'](\.[^"'?]+\.(?:js|css))""", f.read_text(encoding='utf-8')):
            to = (f.parent / name).resolve()
            if to.parent == ROOT / 'apps/shared' and to not in seen and to.exists():
                seen.add(to); todo.append(to)
    return {f.relative_to(ROOT).as_posix() for f in seen}


wrong = 0
for file in sorted(ROOT.glob('apps/*/src/version.js')):
    app = file.parent.parent.relative_to(ROOT).as_posix()
    here, old = number(file.read_text(encoding='utf-8')), git('show', f'origin/main:{app}/src/version.js')
    there = number(old.stdout) if old.returncode == 0 else None
    names, shared = [n for a in (app, 'apps/shared') for n in git('diff', '--name-only', 'origin/main', '--', a).stdout.split('\n') + git('ls-files', '-o', '--exclude-standard', '--', a).stdout.split('\n')], shared_of(app)
    changed = [n for n in names if n in shared or n.startswith(app + '/') and not n.endswith('.md') and n[len(app) + 1:].split('/')[0] not in ('test', 'build')]
    show = '.'.join(map(str, here))
    if there and (here < there or changed and here == there):
        wrong += 1; print(f'WRONG: {app} is {show}, and the site has {".".join(map(str, there))}: it needs a higher number. Changed: {", ".join(changed[:4])}')
    elif (notes := file.parent / 'notes.js').exists() and (line := re.search(r"^ *\['([\d.]+)'", notes.read_text(encoding='utf-8'), re.M).group(1)) != show:
        wrong += 1; print(f'WRONG: {app} is {show}, but the newest line of its release notes, src/notes.js, is for {line}')
    else: print(f'ok: {app} {show}' + ('' if changed else ', nothing changed'))
sys.exit(1 if wrong else 0)
