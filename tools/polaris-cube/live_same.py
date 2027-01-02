"""Is the live Polaris guide the same as a commit? The page, both sheets and all their pictures.
Run:  python3 tools/polaris-cube/live_same.py COMMIT     exit 1 and the names when something differs (the site needs about 2 minutes)."""
import concurrent.futures, re, subprocess, sys, urllib.request
G = 'guides/polaris-cube/'
U = 'https://boaznahum.github.io/cubes-solutions/' + G


def git(f):
    return subprocess.run(['git', 'show', f'{sys.argv[1]}:{G}{f}'], capture_output=True, check=True).stdout


def same(f):
    try:
        with urllib.request.urlopen(urllib.request.Request(U + f, headers={'User-Agent': 'curl/8'}), timeout=20) as r:
            return r.read() == git(f.split('?')[0])
    except OSError:
        return False


pages = ['index.html', 'cheat-sheet.html', 'cheat-sheet-bw.html']
files = pages + sorted(set(re.findall(r'img/[\w./-]+\.(?:webp|svg|png|jpg)(?:\?v=\w+)?', ''.join(git(p).decode() for p in pages))))
with concurrent.futures.ThreadPoolExecutor(12) as x:
    bad = [f for f, ok in zip(files, x.map(same, files)) if not ok]
print(f'{len(files)} files, {len(files) - len(bad)} the same as {sys.argv[1]}', *bad[:12], sep='\n  ')
sys.exit(bool(bad))
