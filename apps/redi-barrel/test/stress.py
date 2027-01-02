"""The app's engine gives the same answers as the guide's solver in Python (tools/redi-barrel/solve_by_page.py).

    python3 test/stress.py [HOWMANY]      # default 2000 scrambles: each place seen the same, the same turns, cases and holds
    python3 test/stress.py broken         # engines with a fault in them: each one must be found
"""
import collections, concurrent.futures, json, os, pathlib, re, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; APP = HERE.parent; ROOT = APP.parents[1]
sys.path.insert(0, str(ROOT / "guides/redi-barrel"))
import model as M

FAULTS = [  # file, what is there, what it becomes
    ("recipe.js", "lift: '4i 2i 4 2'", "lift: '4i 2i 4i 2'"), ("recipe.js", "'last right': '2 1i 2i 1', 'last left': '1i 2 1 2i'", "'last right': '1i 2 1 2i', 'last left': '2 1i 2i 1'"),
    ("recipe.js", "'right/UL': '1 2 1i 2i'", "'right/UL': '1 2 1i 2'"), ("engine.js", "r.flat('FL') === 'left'", "true"), ("engine.js", "=== 'front' ? 1 : 2", "=== 'front' ? 2 : 1"),
    ("engine.js", "const BELOW = ['FL', 'DF', 'DL', 'FR'", "const BELOW = ['FL', 'FR', 'DL', 'DF'"), ("engine.js", "'UR' : 'UL', 'UF'].find", "'UF' : 'UF', 'UR'].find"), ("engine.js", "&& r.flat('UL') === 'up'", ""),
    ("engine.js", "if (n === 4) {", "if (n === 5) {"), ("barrel.js", "D: { FR: 'R', FL: 'F', BL: 'L', BR: 'B' }", "D: { FR: 'F', FL: 'L', BL: 'B', BR: 'R' }"), ("barrel.js", "{ FR: 'red', FL: 'blue'", "{ FR: 'blue', FL: 'red'"),
    ("barrel.js", "back = third(PLACE[c]), there = transposed(back)", "there = third(PLACE[c]), back = transposed(there)"),
]


def answers(job):
    first, n, where = job; f = pathlib.Path(where) / f"{first}.json"
    with open(f, "w") as out: subprocess.run([sys.executable, HERE / "python_solutions.py", str(first), str(n)], stdout=out, check=True)
    return str(f)


def app(files, src=APP / "src"): return subprocess.run(["node", HERE / "solve.mjs", *files], capture_output=True, text=True, env={**os.environ, "SRC": str(src)})


def recipes():
    """The app's recipes are those of the page, and model.py checks each one."""
    mine = set(re.findall(r"'((?:[1-4]i? ){3}[1-4]i?)'", (APP / "src/recipe.js").read_text()))
    page = {c for c in re.findall(r"<code[^>]*>([^<]+)</code>", (ROOT / "guides/redi-barrel/index.html").read_text()) if " " in c}
    assert mine == page == {s for _, s, _ in M.CHECKS}, (mine ^ page, "the recipes of the app, of the page and of CHECKS aren't the same")
    print("ok  the", len(mine), "recipes are those of the page and of CHECKS in model.py")


def main():
    broken = sys.argv[1:] == ["broken"]; n = 300 if broken else int(sys.argv[1]) if sys.argv[1:] else 2000
    recipes(); cores = os.cpu_count() or 2; size = -(-n // (cores * 2))
    with tempfile.TemporaryDirectory() as tmp, concurrent.futures.ThreadPoolExecutor(cores) as pool:
        files = list(pool.map(answers, [(k, min(size, n - k), tmp) for k in range(0, n, size)]))
        if broken:
            good = app(files); assert good.returncode == 0, good.stdout + good.stderr       # without a fault it passes
            missed = []
            for i, (name, old, new) in enumerate(FAULTS):
                src = pathlib.Path(tmp) / f"broken{i}/src"; shutil.copytree(APP / "src", src); shutil.copy(APP / "package.json", src.parent)
                text = (src / name).read_text(); assert text.count(old) == 1, ("this fault has no place any more", old); (src / name).write_text(text.replace(old, new))
                r = app(files, src); found = r.returncode != 0
                print("found " if found else "MISSED", name, new, "|", (r.stdout or r.stderr).strip().split("\n")[0][:110]); missed += [] if found else [new]
            assert not missed; print("ok  all", len(FAULTS), "faults are found"); return
        all_ = collections.Counter(); turns = most = done = 0
        for r in pool.map(lambda f: app([f]), files):
            if r.returncode: sys.exit(r.stdout + r.stderr)
            d = json.loads(r.stdout); all_.update(d["met"]); turns += d["turns"]; most = max(most, d["most"]); done += d["n"]
    for c, k in sorted(all_.items()): print(f"{k:7}  {c}")
    assert done == n; print(f"ok  {n} scrambles: the same answers as Python, every turn, case and hold. Turns: mean {round(turns / n)}, most {most}")


if __name__ == "__main__": main()
