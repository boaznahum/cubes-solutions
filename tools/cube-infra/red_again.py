"""The red tests of all.py again, one at a time, on two checkouts side by side: red only because the computer was busy, red on main too, or red because of our change?

    python3 tools/cube-infra/red_again.py BRANCH_ROOT MAIN_ROOT OUT_DIR [--limit SECONDS] "NAME OF THE TEST" ...

BRANCH_ROOT, MAIN_ROOT: two worktrees. NAME: as all.py prints it, or a part of it. OUT_DIR gets the whole output of each. Nothing else may run beside it.
Exit 1: a test is red on the branch and right on main."""
import os
import re
import subprocess
import sys
import time

args, limit = sys.argv[1:], 1800
if "--limit" in args:
    k = args.index("--limit")
    limit = int(args[k + 1])
    del args[k:k + 2]
if len(args) < 4:
    sys.exit(__doc__)
branch, main, out, *names = args
out = os.path.abspath(out)
os.makedirs(out, exist_ok=True)
NODE = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()


def commands(root):
    """{name: command} of this checkout, from its own all.py"""
    text = subprocess.run([sys.executable, "apps/shared/test/all.py", "--list"], cwd=root, capture_output=True, text=True, check=True).stdout
    return {m[1]: m[2] for m in re.finditer(r"^(.+?): ((?:node|python3|bash|[A-Z_]+=).*)$", text, re.M)}


def start(root, name, cmd, file):
    app = name.split(": ")[0]
    folder = os.path.join(root, "apps/shared/test" if app == "shared" else f"apps/{app}")
    return subprocess.Popen(["timeout", str(limit), "bash", "-c", cmd], cwd=folder, env={**os.environ, "NODE_PATH": NODE}, stdout=open(file, "w"), stderr=subprocess.STDOUT)


ours, theirs, worse = commands(branch), commands(main), 0
for want in names:
    for name in [n for n in ours if want in n] or sys.exit(f'no test "{want}"'):
        t, file = time.time(), os.path.join(out, re.sub(r"\W+", "-", name))
        runs = [start(branch, name, ours[name], file + ".branch.txt")] + ([start(main, name, theirs[name], file + ".main.txt")] if name in theirs else [])
        ends = [p.wait() for p in runs] + [None]
        worse += bool(ends[0]) and ends[1] == 0
        say = {0: "ok", 124: f"no end after {limit} s", None: "not there"}
        print(f"{name}: branch {say.get(ends[0], 'RED')}, main {say.get(ends[1], 'RED')} ({time.time() - t:.0f} s)", flush=True)
sys.exit(1 if worse else 0)
