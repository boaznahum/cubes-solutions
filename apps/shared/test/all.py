"""All tests before a push of shared code (#140): the shared tests in every app, then all tests of every app, of this checkout and not of the site.
    python3 apps/shared/test/all.py [--photos APP=DIR ...] [--only WORD ...] [--root DIR] [--list]
--photos  the sets of photos of an app, as its qa.py wants them. Left out: said at the end, because they must always be read
--only    the shared tests ("shared"), one app, or the tests with this word in their name; more than one --only: any of them
--root    another checkout of the repository: was a test wrong before the change too?
--list    only say what would run
The tests of an app are those of its test/qa.py. Three at a time, as the QA sessions found it right; the whole takes about half an hour, so run it in the background. Exit 1: something is wrong."""
import importlib.util, os, subprocess, sys, time  # noqa: E401
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))


def options(name):
    return [sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == name]


ROOT = os.path.abspath((options("--root") or [os.path.join(HERE, "../../..")])[0])
PHOTOS, ONLY = {k: os.path.abspath(v) for k, v in (p.split("=", 1) for p in options("--photos"))}, options("--only")
APPS = sorted(d for d in os.listdir(os.path.join(ROOT, "apps")) if os.path.exists(os.path.join(ROOT, "apps", d, "test/qa.py")))
NODE_PATH = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()


def here(cmd):
    """The same test on this checkout: what looks at the site looks here"""
    words = cmd.split(" ")
    return " ".join("here" if w == "live" and any(x.endswith("live.cjs") for x in words) else w for w in words if w != "live" or any(x.endswith("live.cjs") for x in words)) + (" here" if cmd.endswith("live.cjs") else "")


def tests_of(app):
    """(those that need the whole computer, the others): {name: command}, from the app's own qa.py"""
    was, sys.argv = sys.argv, ["qa.py"] + (["--photos", PHOTOS[app]] if app in PHOTOS else [])
    spec = importlib.util.spec_from_file_location("qa_" + app.replace("-", "_"), os.path.join(ROOT, "apps", app, "test/qa.py"))
    qa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qa)
    sys.argv = was
    return getattr(qa, "ALONE", {}), {n.replace(", on the site", "").replace(" on the site", ""): here(c) for n, c in {**getattr(qa, "SITE_TESTS", {}), **qa.TESTS}.items() if isinstance(c, str)}


NEEDS = {"link.cjs": "link.js", "menu.cjs": "menu.js", "help.cjs": "menu.js", "thing.cjs": "menu.js", "shadows.cjs": "settings.js", "about.cjs": "menu.js", "own_words.cjs": "none.js", "byhand.cjs": "byhand.js", "drawing.cjs": "drawing.js", "voice.mjs": "voice.js", "cubes.cjs": "cubes.js", "bar.cjs": "bar.js", "moves_page.cjs": "moves.js", "reader.mjs": "net.js", "fields.mjs": "net.js", "frame.mjs": "", "logo.cjs": ""}      # the shared file that a shared test is about: an app without it (not changed over yet) can't be tested with it


def uses(app, name):
    """Does this app load the shared file? (name "": any of them)"""
    src = os.path.join(ROOT, "apps", app, "src")
    return any("shared/" + name in open(os.path.join(src, f), encoding="utf-8").read() for f in os.listdir(src) if f.endswith(".js"))


def run(a):
    name, cmd, folder = a
    t = time.time()
    try:
        r = subprocess.run(cmd, shell=True, cwd=folder, env={**os.environ, "NODE_PATH": NODE_PATH}, capture_output=True, text=True, timeout=1800)
        code, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        code, out = 1, "WRONG: no end after 1800 s"
    print(f"{'ok   ' if not code else 'WRONG'} {name} ({time.time() - t:.0f} s)", flush=True)
    return name, code, out


if __name__ == "__main__":
    strange = [x for x in sys.argv[1:] if x.startswith("-") and x not in ("--photos", "--only", "--root", "--list")]
    if strange:      # --help too: only say how it is used, never start everything
        sys.exit(__doc__)
    start, alone, many, without = time.time(), [], [], []
    ours = os.path.join(ROOT, "apps/shared/test")
    for f in sorted(os.listdir(ours)) if os.path.isdir(ours) else []:
        if f.endswith((".mjs", ".cjs")) and not f.startswith("_"):      # _name: a helper, no test
            many += [(f"shared: {f}, {app}", f"node {f} {app}", ours) for app in APPS if uses(app, NEEDS.get(f, ""))]
            without += [f"{f}, {app}" for app in APPS if not uses(app, NEEDS.get(f, ""))]
    for app in APPS:
        one, rest = tests_of(app)
        alone += [(f"{app}: {n}", c, os.path.join(ROOT, "apps", app)) for n, c in one.items()]
        many += [(f"{app}: {n}", c, os.path.join(ROOT, "apps", app)) for n, c in rest.items()]
    if ONLY:
        alone, many = ([t for t in l if any(w in t[0] for w in ONLY)] for l in (alone, many))
    if "--list" in sys.argv:
        print("\n".join(f"{n}: {c}" for n, c, _ in alone + many))
        sys.exit(0)
    got = [run(t) for t in alone]
    with ThreadPoolExecutor(3) as pool:
        got += list(pool.map(run, many))
    print()
    for name, code, out in got:
        if code:
            lines = [x for x in out.split("\n") if any(w in x for w in ("WRONG", "Error", "NOT TRUE", "NO TEST", "NO STATUS", "CHANGED", "GONE", "THE TEST ITSELF"))]
            print(f"--- {name}\n" + "\n".join(lines[:14] or out.strip().split("\n")[-12:]) + "\n")
    bad = [n for n, c, _ in got if c]
    for app in APPS:
        if app not in PHOTOS:
            print(f"NOT TESTED: the photo sets of {app} (--photos {app}=DIR)")
    if without:
        print("NOT RUN, the app doesn't use this shared code yet: " + "; ".join(without))
    print(f"{len(got)} tests, {time.time() - start:.0f} s.", f"{len(bad)} WRONG: " + "; ".join(bad) if bad else "all right" if got else "NOTHING RAN")
    sys.exit(1 if bad or not got else 0)
