"""After a push: is every file of the bandaged 5x5 app and of the shared code on the site the same as here, byte for byte?   python3 tools/bandaged-5x5/site_same.py [SECONDS to wait for it, default 100]"""
import os, subprocess, sys, time, urllib.request  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
ROOT, SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")), "https://boaznahum.github.io/cubes-solutions/"
files = [f for f in subprocess.run(["git", "-C", ROOT, "ls-files", "apps/bandaged-5x5-step2", "apps/shared"], capture_output=True, text=True).stdout.split("\n") if f.endswith((".js", ".css", ".html", ".json")) and "/test/" not in f and "/build/" not in f]


def same(f):
    try:
        return urllib.request.urlopen(f"{SITE}{f}?t={time.time()}", timeout=20).read() == open(os.path.join(ROOT, f), "rb").read()
    except OSError:
        return False


end = time.time() + int(sys.argv[1] if len(sys.argv) > 1 else 100)
while True:
    with ThreadPoolExecutor(12) as pool:
        off = [f for f, ok in zip(files, pool.map(same, files)) if not ok]
    if not off or time.time() > end:
        break
    time.sleep(8)
print(f"{len(files)} files, " + (f"NOT the same on the site: {', '.join(off)}" if off else "all the same on the site"))
sys.exit(1 if off else 0)
