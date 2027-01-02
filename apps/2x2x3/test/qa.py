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
TESTS = {"an update of an open page": NODE + "update.cjs", "issue by issue": NODE + "comments.cjs issues" + (" live" if LIVE else ""), "four screens": NODE + "live.cjs" + ("" if LIVE else " here"),
         "solution, 300 cubes": NODE + "script.mjs 300", "every position, a referee after each case": NODE + "stress.mjs", "... and spoiled ones are found": NODE + "stress.mjs broken", "the guide's own cube": "python3 test/model_check.py",
         "guide's marks": "python3 ../../tools/2x2x3/marks.py --check", "guide's words": NODE + "page.mjs", "links into the app": NODE + "link.mjs", "the list of moves": "node test/moves.mjs", "... and its ways back": "node ../shared/test/moves_page.cjs 2x2x3", "a reload in the middle of a page": "node ../shared/test/_reload.cjs 2x2x3", "lost, and back to the same page": "node ../shared/test/_lost_back.cjs 2x2x3", "ready cubes": "node build/bank.mjs check", "Hebrew texts": NODE + "hebrew.mjs",
         "six faces -> one cube": NODE + "assemble.mjs 300", "real photos": "python3 test/photos.py sets", "how to hold the cube": NODE + "hold.mjs", "entered by hand, the check": NODE + "hand.mjs", "entered by hand, the page": NODE + "hand.cjs", "the named outline flashes": NODE + "flash.cjs", "the shared page for it": "node ../shared/test/byhand.cjs", "photos in the page": NODE + "photo_page.cjs -", "photos in the page, Hebrew": NODE + "photo_page.cjs - he",
         "the clips, measured": "python3 build/voice_check.py", "the speaker, with made-up clips": NODE + "voice_button.cjs", "the voice, stopped in the middle": NODE + "voice_stops.cjs", "no voice of the phone": NODE + "one_voice.cjs", "the clips themselves": NODE + "real_voice.cjs 1 8",
         "Next before the turn": NODE + "skip.cjs", "Next, tapped twice": NODE + "next_twice.cjs", "faster": NODE + "fast.cjs", "voice off": NODE + "pace.cjs", "Auto, states and buttons": "ONLY='states|on and off|buttons' " + NODE + "auto.cjs", "the speed, Auto's break": "ONLY='the break|the speed|the voice,' " + NODE + "auto.cjs", "Back, one screen": "node ../shared/test/_back.cjs 2x2x3", "what is finished stays, in colour": "node ../shared/test/_kept.mjs 2x2x3 100", "Auto, to the end": "ONLY='to the end|what ends|without Auto' " + NODE + "auto.cjs", "Auto, room for the switch": "ONLY=' x ' " + NODE + "auto.cjs", "the picture is taken away": NODE + "picture_lost.cjs",
         "guiding, part 1": "PART=1 " + NODE + "browser.cjs -", "guiding, part 2": "PART=2 " + NODE + "browser.cjs -", "guiding, part 3": "PART=3 " + NODE + "browser.cjs -",
         "small phones, English": "ONLY=320,568,en " + NODE + "narrow.cjs", "small phones, Hebrew": "ONLY=320,568,he " + NODE + "narrow.cjs",
         "the Tutorial, what it says": NODE + "lesson.mjs", "the Tutorial, the ways back": "PART=1 " + NODE + "tutorial.cjs", "the Tutorial and the introduction": "PART=2 " + NODE + "tutorial.cjs",
         "the signs": NODE + "signs.mjs", "the hidden faces, the cube's size": NODE + "view.cjs", "the zoom": NODE + "zoom.cjs", "the click of a turn": NODE + "click.cjs",
         "outlines in every step": "node ../shared/test/outlines.cjs 2x2x3", "on a phone held sideways": "node ../shared/test/sideways.cjs 2x2x3", "a link from the guide": "node ../shared/test/link.cjs 2x2x3", "a slow phone, a new cube": "node ../shared/test/_slow.cjs 2x2x3", "the gear": "node ../shared/test/_settings.cjs 2x2x3", "icons at the top": "node ../shared/test/_top.cjs 2x2x3",
         "photo page, small phone, English": "SIZE=320,568 " + NODE + "photo_page.cjs -", "photo page, small phone, Hebrew": "SIZE=375,547 " + NODE + "photo_page.cjs - he",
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
            print(f"\n--- {name}\n" + "\n".join(out.strip().split("\n")[-14:]))
    bad += [n for n, c, _ in got if c]
    still = [w.split()[1] for n, _, out in got if n == "issue by issue" for w in out.split("\n") if w.startswith("OPEN ")]
    print("\n" + ("WRONG: " + ", ".join(bad) if bad else "all right") + (f"; issues still OPEN: {', '.join(still)}" if still else "; no issue is open"))
    if "--done" in sys.argv:
        version = open(os.path.join(APP, "src/version.js")).read().split("VERSION = '")[1].split("'")[0]
        json.dump({"version": version, "app": git("log", "-1", "--format=%h", "--", "apps/2x2x3/src", "apps/2x2x3/index.html").decode().strip(), "live": LIVE,
                   "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "wrong": bad}, open(LAST, "w"), indent=1)
    sys.exit(1 if bad else 0)
