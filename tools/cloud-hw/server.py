"""The machine with the graphics card: takes an order, draws the pictures and sends them back while it draws.

    POST /draw   {"branch": "main", "commit": "40 letters", "guide": "bandaged-5x5", "part": "part3-step2", "names": ["16 letters", ...]}

The answer is a tar file that grows: one PNG for each picture as soon as it is ready, an empty "wait" file every 10 seconds, and at
the end end.json: why it stopped and the last lines of the log. It has no key and asks for none: only the gate (gate.py) can reach
it. It draws only pictures of a script that is in Boaz's repository, on a branch, and it never runs a command from an order.
"""
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("REPO", "https://github.com/boaznahum/cubes-solutions")
COPY = os.path.join(tempfile.gettempdir(), "repository")
LIMIT = int(os.environ.get("LIMIT", "900"))           # seconds for one order; what isn't ready is asked for again
RUNS = int(os.environ.get("RUNS", "3"))               # Blenders at once, as on the computer at home
BUSY = threading.Lock()


class No(Exception):
    pass


def look(order):
    """The order, checked by its form; stops at anything that isn't a plain name."""
    form = {"branch": r"(?!.*\.\.)[A-Za-z0-9][A-Za-z0-9._/-]{0,99}", "commit": r"[0-9a-f]{40}", "guide": r"[a-z0-9][a-z0-9-]{0,49}",
            "part": r"[A-Za-z0-9][A-Za-z0-9_-]{0,99}"}
    if not isinstance(order, dict) or set(order) != {*form, "names"}:
        raise No("an order has: branch, commit, guide, part, names")
    for k, v in form.items():
        if not isinstance(order[k], str) or not re.fullmatch(v, order[k]):
            raise No(f"not a good {k}")
    names = order["names"]
    if not isinstance(names, list) or not 0 < len(names) <= 5000 or \
            not all(isinstance(n, str) and re.fullmatch(r"[0-9a-f]{16}", n) for n in names):
        raise No("names: 1 to 5000 names of pictures, 16 letters each")


def repository(order):
    """The repository at the order's commit; returns the folder of the video's scripts."""
    def git(*words):
        return subprocess.run(["git", "-C", COPY, *words], capture_output=True, text=True, timeout=300)
    if not os.path.isdir(os.path.join(COPY, ".git")):
        subprocess.run(["git", "init", "-q", COPY], check=True)
    if git("rev-parse", "HEAD").stdout.strip() != order["commit"]:
        if git("fetch", "-q", "--depth", "1", REPO, "refs/heads/" + order["branch"]).returncode:
            raise No("the repository has no such branch")
        if git("rev-parse", "FETCH_HEAD").stdout.strip() != order["commit"]:
            raise No("this commit is not the newest one of that branch: push first")
        if git("checkout", "-q", "--force", "--detach", order["commit"]).returncode:
            raise No("could not check out the commit")
    home = os.path.join(COPY, "tools", order["guide"], "video")
    def there(*files):
        return all(os.path.isfile(os.path.join(home, f)) for f in files)
    clip = re.fullmatch(r"[a-z][a-z0-9]*-([0-9]{2,4})-([0-9]{1,3})", order["part"])       # a clip of moves.py: name, width, samples
    if not there("realistic.py", order["part"] + ".txt") and not (
            clip and there("moves.py") and not there("realistic.py") and int(clip[1]) <= 1920 and int(clip[2]) <= 256):
        raise No("there is no such script, or it asks for more than 1920 x 1080 and 256 samples")
    return home


def draw(order, home, folder, give):
    """Draws, and calls give(name, bytes) for each picture and every 10 seconds. Returns what goes in end.json."""
    start, sent, last = time.time(), set(), time.time()
    log = open(os.path.join(folder, "log.txt"), "w+", encoding="utf-8")
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    runs = []
    try:
        for i in range(RUNS):
            runs.append(subprocess.Popen([sys.executable, os.path.join(HERE, "pictures.py"), home, order["part"], folder, f"{i}/{RUNS}"],
                                         stdin=subprocess.PIPE, stdout=log, stderr=subprocess.STDOUT, env=env, text=True))
            try:
                runs[-1].communicate(" ".join(order["names"]), timeout=0.1)
            except subprocess.TimeoutExpired:
                pass
        why = None
        while not why:
            if all(r.poll() is not None for r in runs):
                why = "failed" if any(r.returncode for r in runs) else "all drawn"
            elif time.time() - start > LIMIT:
                why = "time limit"
            for f in sorted(os.listdir(folder)):
                if f not in sent and re.fullmatch(r"[0-9a-f]{16}\.png", f):
                    try:
                        with open(os.path.join(folder, f), "rb") as png:
                            data = png.read()
                    except PermissionError:          # Windows (same.py): something still holds the file; the next look takes it
                        why = None if why == "all drawn" else why
                        continue
                    give(f, data)
                    sent.add(f)
                    with contextlib.suppress(PermissionError):      # sent pictures must go: in Google the disk is the memory
                        os.remove(os.path.join(folder, f))
                    last = time.time()
            if time.time() - last > 10:
                give("wait", b"")
                last = time.time()
            time.sleep(0.2)
    finally:                               # also when nobody listens any more: the card must not go on
        for r in runs:
            r.kill()
        for r in runs:
            r.wait()
    log.seek(0)
    return {"why": why, "pictures": len(sent), "seconds": round(time.time() - start, 1), "log": log.read()[-3000:]}


class Service(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def say(self, code, words):
        body = (words + "\n").encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        size = self.headers.get("Content-Length", "")
        if self.path != "/draw" or not size.isdigit() or int(size) > 200_000:
            return self.say(400, "POST /draw, with an order")
        body = self.rfile.read(int(size))
        if not BUSY.acquire(blocking=False):
            return self.say(409, "busy with another order")
        folder = tempfile.mkdtemp()
        try:
            try:
                order = json.loads(body)
                look(order)
                home = repository(order)
            except (No, ValueError, subprocess.TimeoutExpired) as e:
                return self.say(400, str(e))
            self.send_response(200)
            self.send_header("Content-Type", "application/x-tar")
            self.send_header("Transfer-Encoding", "chunked")
            self.send_header("Connection", "close")
            self.end_headers()
            tar = tarfile.open(fileobj=self, mode="w|", bufsize=512)

            def give(name, data):
                t = tarfile.TarInfo(name)
                t.size = len(data)
                tar.addfile(t, io.BytesIO(data))
                self.wfile.flush()
            give("end.json", json.dumps(draw(order, home, folder, give)).encode())
            tar.close()
            self.wfile.write(b"0\r\n\r\n")
        except OSError as e:
            print("the other side is gone:", e, flush=True)
        finally:
            shutil.rmtree(folder, ignore_errors=True)
            BUSY.release()

    def write(self, data):                 # tarfile writes here: one chunk of the answer
        if data:
            self.wfile.write(b"%x\r\n%s\r\n" % (len(data), data))
        return len(data)


if __name__ == "__main__":
    ThreadingHTTPServer(("", int(os.environ.get("PORT", "8080"))), Service).serve_forever()
