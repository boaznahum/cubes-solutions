"""Everything at once: is the 2x2x3 app good?   python3 test/qa.py [live] [--done]

All tests of this folder, four at a time, then one test for each issue (comments.cjs; an issue that is still open is no error).
live     the app is on the site: also the site's files against origin/main, and the page there on four screens and issue by issue
--done   write down what was tested (test/qa_last.json; commit it)
Not here: realistic photos (make_photos.py, photos.py), the clips by ear (build/voice_listen.py, needs pocketsphinx).
Exit 1: something is wrong."""
import datetime, json, os, subprocess, sys, time  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT, LAST, LIVE = os.path.abspath(os.path.join(APP, "../..")), os.path.join(APP, "test/qa_last.json"), "live" in sys.argv[1:]
SITE, NODE = "https://boaznahum.github.io/cubes-solutions/", "node test/"
SHARED = "node ../shared/test/"
BEFORE = next((" " + c for v, c in {"1.0": "62988efc", "1.1": "ed36f387a", "1.2": "ed36f387a"}.items() if f"'{v}'" in open(os.path.join(APP, "src/version.js")).read()), "")      # 1.0: no older version was on the site; 1.1: app.js is the same as in 1.0, so update.cjs can't find the older one itself
TESTS = {"an update of an open page": NODE + "update.cjs" + BEFORE, "issue by issue": NODE + "comments.cjs issues" + (" live" if LIVE else ""), "four screens": NODE + "live.cjs" + ("" if LIVE else " here"),
         "solution, every sentence": NODE + "script.mjs", "every position, a referee after each case": NODE + "stress.mjs", "... and spoiled ones are found": NODE + "stress.mjs broken", "the guide's own cube": "python3 test/model_check.py", "cube = model": "python3 test/cube_model.py",
         "guide's words": NODE + "page.mjs", "links into the app": NODE + "link.mjs", "the list of moves": NODE + "moves.mjs", "the light in the photos": NODE + "read.mjs", "ready cubes": "node build/bank.mjs check", "Hebrew texts": NODE + "hebrew.mjs", "no voice, and none promised": NODE + "one_voice.cjs",
         "six faces -> one cube": NODE + "assemble.mjs 300", "by hand, the check": NODE + "hand.mjs", "by hand, part 1": "PART=1 " + NODE + "hand.cjs", "by hand, part 2": "PART=2 " + NODE + "hand.cjs", "by hand, part 3": "PART=3 " + NODE + "hand.cjs", "the named outline flashes": NODE + "flash.cjs",
         "photos in the page": NODE + "photo_page.cjs", "photos in the page, smallest phone": "SIZE=320,568 " + NODE + "photo_page.cjs", "scramble a cube": NODE + "scramble.cjs", "the phone is turned": NODE + "turned.cjs", "the picture is taken away": NODE + "picture_lost.cjs",
         "Next before the turn": NODE + "skip.cjs", "Next, tapped twice": NODE + "next_twice.cjs", "faster": NODE + "fast.cjs", "the pace": NODE + "pace.cjs", "the click of a turn": NODE + "click.cjs",
         "guiding, part 1": "PART=1 " + NODE + "browser.cjs -", "guiding, part 2": "PART=2 " + NODE + "browser.cjs -", "guiding, part 3": "PART=3 " + NODE + "browser.cjs -", "guiding, part 4": "PART=4 " + NODE + "browser.cjs -", "guiding, part 5": "PART=5 " + NODE + "browser.cjs -",
         "small phones, English": "ONLY=320,568,en " + NODE + "narrow.cjs", "small phones, Hebrew": "ONLY=320,568,he " + NODE + "narrow.cjs",
         "the Tutorial, what it says": NODE + "lesson.mjs", "the Tutorial, part 1": "PART=1 " + NODE + "tutorial.cjs", "the Tutorial, part 2": "PART=2 " + NODE + "tutorial.cjs",
         "the signs": NODE + "signs.mjs", "the hidden faces, the cube's size": NODE + "view.cjs", "the zoom": NODE + "zoom.cjs",
         **{"shared: " + n: SHARED + n + " 2x2x3" for n in ("_auto.cjs", "_back.cjs", "_reload.cjs", "_settings.cjs", "_top.cjs", "_slow.cjs", "_lost_back.cjs", "moves_page.cjs", "outlines.cjs", "sideways.cjs", "link.cjs", "help.cjs", "menu.cjs")}, "shared: _kept.mjs": SHARED + "_kept.mjs 2x2x3 100",
         "guide's model": "python3 ../../guides/2x2x3/model.py", "version": "python3 ../../tools/app-version-check.py", "common page": "python3 ../../tools/app-page-check.py"}


def git(*a):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True).stdout


def site():
    """The files on the site that are not the ones of origin/main."""
    git("fetch", "-q", "origin", "main")
    files = [f for f in git("ls-tree", "-r", "--name-only", "origin/main", "apps/2x2x3", "guides/2x2x3").decode().split() if "/test/" not in f and "/build/" not in f and not f.endswith((".md", ".py"))]
    same = lambda f: subprocess.run(["curl", "-sfL", "--retry", "3", f"{SITE}{f}?qa={time.time()}"], capture_output=True).stdout == git("show", f"origin/main:{f}")  # noqa: E731
    with ThreadPoolExecutor(8) as pool:
        return [f for f, ok in zip(files, pool.map(same, files)) if not ok], any(f.startswith("apps/2x2x3/") for f in files)


def run(a):
    name, cmd = a
    t = time.time()
    try:
        r = subprocess.run(cmd, shell=True, cwd=APP, env={**os.environ, "NODE_PATH": NODE_PATH}, capture_output=True, text=True, timeout=900)
        code, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        code, out = 1, "WRONG: no end after 900 s"
    print(f"{'WRONG' if code else 'ok   '} {name} ({time.time() - t:.0f} s)", flush=True)
    return name, code, out


if __name__ == "__main__":
    NODE_PATH = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    bad = []
    if LIVE:
        other, there = site()
        print("the site is origin/main" if there and not other else f"WRONG: not on the site as on main: {', '.join(other[:6]) or 'the app'}")
        bad += [] if there and not other else ["the site"]
    with ThreadPoolExecutor(4) as pool:
        got = list(pool.map(run, TESTS.items()))
    for name, code, out in got:
        if name == "issue by issue" or code:
            print(f"\n--- {name}\n" + "\n".join(x for k, x in enumerate(out.strip().split("\n")) if k >= len(out.strip().split("\n")) - 14 or x.startswith(("OPEN", "WRONG", "ERROR"))))
    bad += [n for n, c, _ in got if c]
    still = [w.split()[1] for n, _, out in got if n == "issue by issue" for w in out.split("\n") if w.startswith("OPEN ")]
    print("\n" + ("WRONG: " + ", ".join(bad) if bad else "all right") + (f"; issues still OPEN: {', '.join(still)}" if still else "; no issue is open"))
    if "--done" in sys.argv:
        version = open(os.path.join(APP, "src/version.js")).read().split("VERSION = '")[1].split("'")[0]
        json.dump({"version": version, "app": git("log", "-1", "--format=%h", "--", "apps/2x2x3/src", "apps/2x2x3/index.html").decode().strip(), "live": LIVE,
                   "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "wrong": bad}, open(LAST, "w"), indent=1)
    sys.exit(1 if bad else 0)
