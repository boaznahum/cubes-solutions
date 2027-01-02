"""Everything at once: is the redi-barrel app good?   python3 test/qa.py [live] [--done]

All tests of this folder and the shared ones, four at a time. Each issue by its number: comments.cjs (an issue that is still open is no error).
live     the app is on the site: also the site's files against origin/main, and the page there on four screens and issue by issue
--done   write down what was tested (test/qa_last.json; commit it)
Not here: realistic photos and the voice, which the app has not yet.
Exit 1: something is wrong."""
import datetime, json, os, subprocess, sys, time  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT, LAST, LIVE = os.path.abspath(os.path.join(APP, "../..")), os.path.join(APP, "test/qa_last.json"), "live" in sys.argv[1:]
SITE, NODE = "https://boaznahum.github.io/cubes-solutions/", "node test/"
SHARED = "node ../shared/test/"
TESTS = {"solution, a referee": "python3 test/stress.py", "... and spoiled ones are found": "python3 test/stress.py broken", "every page, every sentence": NODE + "script.mjs", "guide's recipes and words": NODE + "page.mjs", "ready barrels": "node build/bank.mjs check",
         "what can be a barrel": NODE + "legal.mjs", "by hand, the pieces": NODE + "hand.mjs", "by hand, in the page": NODE + "hand.cjs", "Hebrew texts": NODE + "hebrew.mjs", "the Tutorial, what it says": NODE + "lesson.mjs", "the list of moves": NODE + "moves.mjs", "links into the app": NODE + "link.mjs",
         "the shape is the guide's": "python3 test/turns.py", "the drawing plays": NODE + "play.cjs", "one voice": NODE + "one_voice.cjs", "the speaker, with made-up clips": NODE + "voice_button.cjs", "the clips, measured": "python3 build/voice_check.py", **{f"the clips, {p}": f"PART='{p}' " + NODE + "real_voice.cjs" for p in ("en beginner", "he beginner", "en advanced", "he advanced", "en lessons", "he lessons")}, "nowhere \"cube\"": NODE + "word.cjs", "four screens": NODE + "live.cjs" + ("" if LIVE else " here"),
         **{f"small phones, {s}": f"ONLY={s} " + NODE + "narrow.cjs" for s in ("320,568,en", "320,568,he", "390,664,en", "375,553,he")},
         **{f"Auto, {p}": f"ONLY='{p}' " + SHARED + "_auto.cjs redi-barrel" for p in ("to the end", "small|speed|x ", "states|on and off|break", "buttons|locked|what ends")},
         **{"shared: " + n: SHARED + n + " redi-barrel" for n in ("_back.cjs", "_reload.cjs", "_settings.cjs", "_top.cjs", "_slow.cjs", "_lost_back.cjs", "moves_page.cjs", "outlines.cjs", "link.cjs", "help.cjs", "thing.cjs", "shadows.cjs", "menu.cjs", "logo.cjs")},
         "issue by issue": NODE + "comments.cjs issues 260 316 329 330 334", "guide's model": "python3 ../../guides/redi-barrel/model.py", "version": "python3 ../../tools/app-version-check.py"}
if subprocess.run(["git", "-C", ROOT, "cat-file", "-e", "origin/main:apps/redi-barrel/src/app.js"], capture_output=True).returncode == 0:      # a version was on the site
    TESTS["an update of an open page"] = NODE + "update.cjs"


def git(*a):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True).stdout


def site():
    """The files on the site that are not the ones of origin/main."""
    git("fetch", "-q", "origin", "main")
    files = [f for f in git("ls-tree", "-r", "--name-only", "origin/main", "apps/redi-barrel", "guides/redi-barrel").decode().split() if "/test/" not in f and "/build/" not in f and not f.endswith((".md", ".py"))]
    same = lambda f: subprocess.run(["curl", "-sfL", "--retry", "3", f"{SITE}{f}?qa={time.time()}"], capture_output=True).stdout == git("show", f"origin/main:{f}")  # noqa: E731
    with ThreadPoolExecutor(8) as pool:
        return [f for f, ok in zip(files, pool.map(same, files)) if not ok], any(f.startswith("apps/redi-barrel/") for f in files)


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
        json.dump({"version": version, "app": git("log", "-1", "--format=%h", "--", "apps/redi-barrel/src", "apps/redi-barrel/index.html").decode().strip(), "live": LIVE,
                   "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "wrong": bad}, open(LAST, "w"), indent=1)
    sys.exit(1 if bad else 0)
