"""Tests the reserve here, without a graphics card and without Google: the gate, the machine behind it, and the order from end to end.

    pip install bpy==5.3.1 pillow numpy                # Python 3.13
    python3 tools/cloud-hw/test.py                     # small pictures of each cube, drawn with the processor; its 3 parts at once
    python3 tools/cloud-hw/test.py cubes               # one part alone: cubes, clips or limit

The branch must be pushed, because the machine takes the scripts from GitHub.
"""
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
KEY = "a-test-secret-that-opens-nothing-0123456789"
PARTS = ["cubes", "clips", "limit"]
if sys.argv[1:] == []:                     # all parts at once, each with its own ports and its own temporary folder
    runs = [subprocess.Popen([sys.executable, __file__, part], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for part in PARTS]
    for part, run in zip(PARTS, runs):
        print(part + ":\n" + run.communicate()[0], flush=True)
    sys.exit(any(run.returncode for run in runs))
PART = PARTS.index(sys.argv[1])
OWN = tempfile.TemporaryDirectory()
os.environ["TMPDIR"] = tempfile.tempdir = OWN.name
GATE, CARD = f"http://127.0.0.1:{18080 + 2 * PART}", f"http://127.0.0.1:{18081 + 2 * PART}"
bad = 0


def check(what, ok, more=""):
    global bad
    bad += not ok
    print("ok " if ok else "BAD", what, more if not ok else "", flush=True)


def ask(url, order=None, key=KEY, raw=None):
    data = raw if raw is not None else json.dumps(order).encode() if order is not None else None
    r = urllib.request.Request(url, data=data, headers={"X-Cloud-Hw-Key": key} if key else {})
    try:
        with urllib.request.urlopen(r, timeout=300) as a:
            return a.status, a.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def git(*words):
    return subprocess.run(["git", "-C", ROOT, *words], check=True, capture_output=True, text=True).stdout.strip()


def programs(limit):
    env = {k: v for k, v in os.environ.items() if k != "CUBE_GPU"}
    both = [subprocess.Popen([sys.executable, os.path.join(HERE, f)], env={**env, **more}) for f, more in (
        ("server.py", {"PORT": CARD[-5:], "RUNS": "1", "LIMIT": limit}),
        ("gate.py", {"PORT": GATE[-5:], "GATE_KEY": KEY, "GPU_URL": CARD}))]
    for _ in range(50):
        try:
            urllib.request.urlopen(GATE, timeout=2)
        except urllib.error.HTTPError:
            return both
        except OSError:
            time.sleep(0.2)
    sys.exit("the gate doesn't start")


both = programs("25" if PARTS[PART] == "limit" else "300")      # a short time limit: the order ends, and what is ready arrives
try:
    good = {"branch": git("branch", "--show-current"), "commit": git("rev-parse", "HEAD"), "guide": "bandaged-5x5", "part": "sample-step2",
            "names": ["0" * 16]}
    env = {**os.environ, "CLOUD_HW_URL": GATE, "CLOUD_HW_KEY": KEY}
    if PARTS[PART] == "cubes":
        check("the gate opens with the secret", ask(GATE)[0] == 200)
        check("no secret: refused", ask(GATE, key=None)[0] == 403)
        check("wrong secret: refused", ask(GATE + "/draw", good, key="x" * 43)[0] == 403)
        check("an order without the secret: refused", ask(GATE + "/draw", good, key=None)[0] == 403)
        for what, change in {"a command as the script": {"part": "x; touch /tmp/hacked"}, "a path as the script": {"part": "../make"},
                             "a script that doesn't exist": {"part": "no-such-part"}, "a guide that doesn't exist": {"guide": "no-such-guide"},
                             "a path as the guide": {"guide": "../.."}, "an option as the branch": {"branch": "--upload-pack=x"},
                             "a branch that doesn't exist": {"branch": "no-such-branch", "commit": "0" * 40}, "a commit that isn't on the branch": {"commit": "0" * 40},
                             "a path as a picture": {"names": ["../../etc/passwd"]}, "no pictures": {"names": []}, "a field too many": {"run": "ls"}}.items():
            code, words = ask(GATE + "/draw", {**good, **change})
            check(f"{what}: refused", code == 400, (code, words[:200]))
        check("not JSON: refused", ask(GATE + "/draw", raw=b"ls -la")[0] == 400)
        code, words = ask(GATE + "/draw", good)
        check("a picture that isn't in the video: not drawn", b'"why": "failed"' in words and b"not a picture of" in words, words[-600:])
        for guide in ("bandaged-5x5", "beginner-3x3"):
            with tempfile.TemporaryDirectory() as folder:
                start = time.time()
                r = subprocess.run([sys.executable, os.path.join(HERE, "order.py"), guide, "sample-step2", folder, "--limit", "1"], env=env,
                                   capture_output=True, text=True)
                files = os.listdir(folder)
                check(f"{guide}: one picture ordered, drawn and received, {time.time() - start:.0f} s", r.returncode == 0 and len(files) == 1, r.stdout + r.stderr)
                if files:
                    im = Image.open(os.path.join(folder, files[0]))
                    check(f"{guide}: it shows a cube", im.mode == "RGBA" and im.getchannel("A").getextrema() == (0, 255) and len(im.getcolors(10**6)) > 1000, im)
    video = os.path.join(ROOT, "tools", "polaris-cube", "video")
    if PARTS[PART] == "clips" and os.path.exists(os.path.join(video, "moves.py")):
        good = {**good, "guide": "polaris-cube"}
        for what, part in {"a clip too big": "corner-3840-128", "a clip with too many samples": "corner-1920-999", "a clip without its size": "corner"}.items():
            check(f"{what}: refused", ask(GATE + "/draw", {**good, "part": part})[0] == 400)
        for what, change in {"a clip that isn't in moves.py": {"part": "nothing-192-4"}, "a picture after the clip's end": {"part": "corner-192-4", "names": [f"{99999:016x}"]}}.items():
            words = ask(GATE + "/draw", {**good, **change})[1]
            check(f"{what}: not drawn", b'"why": "failed"' in words and b".png" not in words, words[-400:])
        with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryDirectory() as own:
            def polaris(*more):
                return subprocess.run([sys.executable, os.path.join(HERE, "order.py"), "polaris-cube", "corner", folder, *more], env=env, capture_output=True, text=True)
            r = polaris("--size", "192", "4", "--limit", "3")
            pictures = [f for f in sorted(os.listdir(folder)) if f.endswith(".png")]
            check("polaris-cube: the first 3 pictures, with the names of moves.py", r.returncode == 0 and pictures == ["0000.png", "0001.png", "0002.png"], r.stdout + r.stderr)
            r = polaris("--size", "192", "4", "--limit", "2")
            check("polaris-cube: it goes on with the next ones", r.returncode == 0 and os.path.exists(os.path.join(folder, "0004.png")), r.stdout + r.stderr)
            subprocess.run([sys.executable, os.path.join(video, "moves.py"), "corner", own, "192", "4", "--part", "4/200"], capture_output=True, check=True)
            a, b = (Image.open(os.path.join(f, "0003.png")).convert("RGBA") for f in (folder, own))
            check("polaris-cube: the same picture as from moves.py itself", max(m for _, m in ImageChops.difference(a, b).getextrema()) <= 1)
            r = polaris("--size", "320", "4", "--count")
            check("polaris-cube: another size in the same folder: refused", r.returncode and "new, empty folder" in r.stderr, r.stderr)
            r = polaris("--count")
            check("polaris-cube: no size: refused", r.returncode and "--size" in r.stderr, r.stderr)
    if PARTS[PART] == "limit":
        names = subprocess.run([sys.executable, os.path.join(HERE, "pictures.py"), os.path.join(ROOT, "tools", "bandaged-5x5", "video"), "sample-step2",
                                tempfile.gettempdir()], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True).stdout.split()
        start = time.time()
        order = {**good, "names": names}
        first = subprocess.Popen([sys.executable, "-c", "import sys, urllib.request as u; r = u.urlopen(u.Request(sys.argv[1], data=sys.argv[2].encode(), "
                                  "headers={'X-Cloud-Hw-Key': sys.argv[3]})); sys.stdout.buffer.write(r.read())", GATE + "/draw", json.dumps(order), KEY], stdout=subprocess.PIPE)
        time.sleep(8)
        check("a second order at the same time: busy", ask(GATE + "/draw", order)[0] == 409)
        words = first.communicate()[0]
        check(f"the time limit ends an order, {time.time() - start:.0f} s", b'"why": "time limit"' in words and time.time() - start < 60, words[-400:])
        time.sleep(1)
        left = subprocess.run(["pgrep", "-f", f"cloud-hw/pictures.py.*{OWN.name}"], capture_output=True, text=True).stdout
        check("no drawing goes on after it", not left, left)
finally:
    for p in both:
        p.kill()
sys.exit(f"{bad} BAD" if bad else 0)
