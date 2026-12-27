"""Orders the pictures of a video from the reserve in Google Cloud, and keeps them in a folder. Used by a Claude session.

    python3 tools/cloud-hw/order.py                                          # is the gate there? Costs nothing
    python3 tools/cloud-hw/order.py bandaged-5x5 part3-step2 CUBES --count   # how many pictures are missing. Costs nothing
    python3 tools/cloud-hw/order.py bandaged-5x5 part3-step2 CUBES [--limit 1] [--minutes 60]
    python3 tools/cloud-hw/order.py polaris-cube stars FRAMES_DIR --size 1920 128      # a clip of moves.py: width, samples

CUBES is a folder outside git; pictures that are there are not drawn again. It stops after --minutes (60), so that a mistake can't
cost much; run it again to go on. The branch must be pushed: the machine takes the scripts from GitHub. CLOUD_HW_URL is the address
of the gate. The secret is added by the Claude environment; elsewhere: CLOUD_HW_KEY. Then the video, here, without a graphics card:
make.py PART.txt --real CUBES --half --old-sound, in tools/GUIDE/video. A clip of moves.py: moves.py CLIP FRAMES_DIR --join OUT.mp4.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tarfile
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HOUR = 1.05                                # dollars, European region, 2026-12-26


def git(*words):
    return subprocess.run(["git", "-C", ROOT, *words], check=True, capture_output=True, text=True).stdout.strip()


def ask(path, order=None):
    if not os.environ.get("CLOUD_HW_URL"):
        sys.exit("CLOUD_HW_URL is not set: the address of the gate, from setup.sh")
    key = os.environ.get("CLOUD_HW_KEY")
    r = urllib.request.Request(os.environ["CLOUD_HW_URL"].rstrip("/") + path, headers={"X-Cloud-Hw-Key": key} if key else {},
                               data=json.dumps(order).encode() if order else None)
    return urllib.request.urlopen(r, timeout=600)


def one(order, folder, file=lambda n: n + ".png", seen=lambda name: None):
    """One order. Returns (how many pictures came, end.json or None if the line was cut). file(name): the picture's file;
    seen(name): something arrived."""
    got, end = 0, None
    try:
        with ask("/draw", order) as r, tarfile.open(fileobj=r, mode="r|") as tar:
            for m in tar:
                seen(m.name)
                data = tar.extractfile(m).read()
                if m.name == "end.json":
                    end = json.loads(data)
                elif re.fullmatch(r"[0-9a-f]{16}\.png", m.name) and m.name[:-4] in order["names"]:
                    path = os.path.join(folder, file(m.name[:-4]))
                    with open(path + ".new", "wb") as f:
                        f.write(data)
                    os.replace(path + ".new", path)
                    got += 1
    except urllib.error.HTTPError as e:
        words = e.read().decode(errors="replace").strip()[:500]
        if e.code in (400, 403):
            sys.exit(f"refused ({e.code}): {words}")
        print(f"no answer ({e.code}): {words}")
    except (OSError, tarfile.TarError) as e:
        print("the line was cut:", e)
    return got, end


def same(folder, guide, part):
    """A folder of moves.py's pictures (0000.png ...) is for one clip, one size and one state of the scripts: else they would be mixed."""
    scripts = [f for f in git("ls-files", "tools/" + guide).splitlines() if f.endswith(".py")]
    now = part + " " + hashlib.sha256(b"".join(open(os.path.join(ROOT, f), "rb").read() for f in scripts)).hexdigest()[:16]
    note = os.path.join(folder, "drawn-as.txt")
    old = open(note).read() if os.path.exists(note) else None
    if old != now and (old or any(re.fullmatch(r"\d{4}\.png", f) for f in os.listdir(folder))):
        sys.exit(f"{folder} has pictures of another clip, size or script (now {now}, there {old}): take a new, empty folder")
    with open(note, "w") as f:
        f.write(now)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("guide", nargs="?")
    a.add_argument("part", nargs="?")
    a.add_argument("folder", nargs="?")
    a.add_argument("--count", action="store_true")
    a.add_argument("--limit", type=int)
    a.add_argument("--minutes", type=float, default=60)
    a.add_argument("--size", nargs=2, type=int, metavar=("WIDTH", "SAMPLES"))
    a = a.parse_args()
    if not a.guide:
        try:
            return print(ask("/").read().decode().strip())
        except urllib.error.HTTPError as e:
            sys.exit(f"the gate says {e.code}: {'the secret is missing or wrong' if e.code == 403 else e.reason}")
    if not a.folder:
        sys.exit(__doc__)
    folder = os.path.abspath(a.folder)
    os.makedirs(folder, exist_ok=True)
    clip = os.path.exists(os.path.join(ROOT, "tools", a.guide, "video", "moves.py")) and \
        not os.path.exists(os.path.join(ROOT, "tools", a.guide, "video", "realistic.py"))
    if clip != bool(a.size):
        sys.exit("a clip of moves.py needs --size WIDTH SAMPLES, as --size 1920 128" if clip else "--size is only for a clip of moves.py")
    name = a.part
    if clip:
        a.part = "-".join([a.part, *map(str, a.size)])
        same(folder, a.guide, a.part)
    file = (lambda n: f"{int(n, 16):04d}.png") if clip else (lambda n: n + ".png")       # its name in the folder
    r = subprocess.run([sys.executable, os.path.join(HERE, "pictures.py"), os.path.join(ROOT, "tools", a.guide, "video"), a.part, folder],
                       stdout=subprocess.PIPE, text=True)
    if r.returncode:
        sys.exit("could not list the pictures")
    names = r.stdout.split()

    def missing():
        return [n for n in names if not os.path.exists(os.path.join(folder, file(n)))][:left]
    left = a.limit
    print(f"{len(names)} pictures, {len(missing())} to draw")
    if a.count:
        return
    order = {"branch": git("branch", "--show-current"), "commit": git("rev-parse", "HEAD"), "guide": a.guide, "part": a.part}
    if git("ls-remote", "origin", "refs/heads/" + order["branch"])[:40] != order["commit"]:
        sys.exit("push first: the machine takes the scripts from GitHub")
    if git("status", "--porcelain", "tools", "guides"):
        print("careful: there are changes here that are not committed; the machine doesn't have them")
    start, empty = time.time(), 0
    while todo := missing():
        if time.time() - start > a.minutes * 60:
            print(f"stopped after {a.minutes:g} minutes, {len(todo)} still to draw: run it again to go on")
            sys.exit(1)
        got, end = one({**order, "names": todo[:5000]}, folder, file)
        if left:
            left -= got
        spent = (time.time() - start) / 3600
        print(f"{got} pictures; {end['why'] if end else 'cut'}; {spent * 60:.1f} minutes, about ${spent * HOUR:.2f}", flush=True)
        if end and end["why"] == "failed":
            sys.exit(end["log"])
        empty = 0 if got else empty + 1
        if empty == 3:
            sys.exit(end["log"] if end else "three times nothing came")
        if not got:
            time.sleep(10)
        if left == 0:
            break
    print("ready" + (f": python3 tools/{a.guide}/video/moves.py {name} {a.folder} --join OUT.mp4" if clip and not missing() else ""))


if __name__ == "__main__":
    main()
