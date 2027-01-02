"""How fast is this computer at the tests of the 3x3 app? The same 12 tests everywhere, so that two computers can be compared. Works on Windows too.

    python3 tools/beginner-3x3/bench.py [WORKERS ...]      WORKERS: how many tests at a time; without it 3 (as test/qa.py) and then one for each two processors
    python3 tools/beginner-3x3/bench.py only NAME          one test, to see that everything is installed

Needs node and playwright with its Chromium (NODE_PATH, or `npm root -g`). Run it with nothing else running. It changes nothing in the repository."""
import os, platform, subprocess, sys, time  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
APP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../apps/beginner-3x3"))
NPM = "npm.cmd" if os.name == "nt" else "npm"
ENV = {**os.environ, "NODE_PATH": os.environ.get("NODE_PATH") or subprocess.run([NPM, "root", "-g"], capture_output=True, text=True).stdout.strip()}
TESTS = [("start", "start.cjs", {}), ("ways back", "tutorial.cjs", {"PART": "1"}), ("Tutorial", "tutorial.cjs", {"PART": "2"}), ("lost", "lost_back.cjs", {}), ("settings", "settings.cjs", {}), ("reload", "reload.cjs", {}),
         ("one voice", "one_voice.cjs", {}), ("lessons", "lesson.mjs", {}), ("script", "script.mjs", {}), ("signs", "signs.mjs", {}), ("view", "view.mjs", {}), ("Hebrew", "hebrew.mjs", {})]


def run(t):
    name, file, env = t
    t0 = time.time()
    try:
        r = subprocess.run(["node", "test/" + file], cwd=APP, env={**ENV, **env}, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
        code, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        code, out = 1, "no end after 600 s"
    print(f"  {'ok   ' if not code else 'WRONG'} {name} {time.time() - t0:.0f} s" + ("" if not code else "  " + " | ".join([x for x in out.split("\n") if "WRONG" in x or "Error" in x][:3])[:300]), flush=True)
    return code


if __name__ == "__main__":
    args, n = sys.argv[1:], os.cpu_count()
    print(f"{platform.system()} {platform.machine()}, {n} processors, {platform.processor()}")
    if args[:1] == ["only"]:
        sys.exit(run(next(t for t in TESTS if t[0] == args[1])))
    for w in [int(a) for a in args] or sorted({3, max(3, n // 2)}):
        t0 = time.time(); print(f"{w} at a time:")
        with ThreadPoolExecutor(w) as pool:
            bad = sum(1 for c in pool.map(run, TESTS) if c)
        print(f"RESULT {w} at a time: {time.time() - t0:.0f} s, {len(TESTS) - bad} of {len(TESTS)} right", flush=True)
