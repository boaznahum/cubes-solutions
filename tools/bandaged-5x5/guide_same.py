"""After a push: are the bandaged 5x5 guide's pages and pictures on the site the same as here, byte for byte?
   python3 tools/bandaged-5x5/guide_same.py [SECONDS to wait for it, default 50]"""
import os, subprocess, sys, time, urllib.request  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
ROOT, SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")), "https://boaznahum.github.io/cubes-solutions/"
off = files = [f for f in subprocess.run(["git", "-C", ROOT, "ls-files", "guides/bandaged-5x5"], capture_output=True,
                                         text=True).stdout.split("\n") if f.endswith((".html", ".svg"))]


def same(f):
    try:
        return urllib.request.urlopen(f"{SITE}{f}?t={time.time()}", timeout=15).read() == open(os.path.join(ROOT, f), "rb").read()
    except OSError:
        return False


end = time.time() + int(sys.argv[1] if len(sys.argv) > 1 else 50)
while True:
    with ThreadPoolExecutor(16) as pool:
        off = [f for f, ok in zip(off, pool.map(same, off)) if not ok]
    if not off or time.time() > end:
        break
    time.sleep(5)
print(f"{len(files)} files, " + (f"{len(off)} NOT the same on the site: {', '.join(off[:9])}" if off else "all the same on the site"))
sys.exit(1 if off else 0)
