"""Everything at once: is the bandaged 3x3 app good?   python3 test/qa.py [live] [--done] [--only=PATTERN]

All tests of this folder, three at a time, then one test for each issue (comments.cjs; an issue that is still open is no error). Some minutes: run it in the background.
live     the app is on the site: also the site's files against origin/main, and the page there on four screens and issue by issue
--only   only the parts whose name has this pattern
--done   write down what was tested (test/qa_last.json; commit it)
Exit 1: something is wrong."""
import datetime, json, os, re, subprocess, sys, time  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT, NAME, LIVE = os.path.abspath(os.path.join(APP, "../..")), "bandaged-3x3-tiles", "live" in sys.argv[1:]
SITE, NODE, PY = "https://boaznahum.github.io/cubes-solutions/", "node test/", "python3 test/"
TESTS = {"four screens": NODE + "live.cjs" + ("" if LIVE else " here"), "issue by issue": NODE + "comments.cjs issues" + (" live" if LIVE else ""), "an update of an open page": NODE + "update.cjs", "a link keeps the reader's way": NODE + "../../shared/test/_link_way.cjs bandaged-3x3-tiles", "every text has room": NODE + "texts.cjs", "what is finished keeps its colours": NODE + "kept.mjs", "the lessons are true": NODE + "lessons.mjs", "the introduction and the count": NODE + "intro.cjs" + (" live" if LIVE else ""), "the words are the guide's": NODE + "words.mjs", "the numbers of the loop": NODE + "numbers.mjs", "the signs travel": NODE + "travel.mjs", "a click for each turn": NODE + "click.cjs" + (" live" if LIVE else ""), "the icons at the top": NODE + "icons.cjs" + (" live" if LIVE else ""), "the faces that are drawn": NODE + "view.mjs", "the size of the cube": NODE + "view.cjs" + (" live" if LIVE else ""), "the arrow to the place": NODE + "arrows.mjs", "the arrows while a page is played": NODE + "arrows.cjs" + (" live" if LIVE else ""), "the place of each piece": NODE + "places.mjs", "the list of moves": NODE + "moves.mjs", "Moves, and back to the same step": NODE + "../../shared/test/moves_page.cjs bandaged-3x3-tiles" + (" live" if LIVE else ""), "a lesson over a step, and back": NODE + "help.cjs" + (" live" if LIVE else ""), "Back": NODE + "../../shared/test/_back.cjs bandaged-3x3-tiles" + (" live" if LIVE else ""), "held sideways, every page": NODE + "../../shared/test/sideways.cjs bandaged-3x3-tiles" + (" live" if LIVE else ""), "the signs are true": NODE + "signs.mjs", "the switch for the signs": NODE + "signs_switch.cjs" + (" live" if LIVE else ""), "the outlines stay": NODE + "../../shared/test/outlines.cjs bandaged-3x3-tiles 9" + (" live" if LIVE else ""), "the Tutorial": NODE + "lessons.cjs", "the row of buttons": NODE + "../../shared/test/bar.cjs bandaged-3x3-tiles",
         **{f"the whole app, {w}": NODE + f"pages.cjs '' {w}" for w in (320, 360, 375, 390, 667)},
         "the cube and the solution, as in model.py": PY + "stress.py 300", "real photos": PY + "photos.py", "real photos, made hard": PY + "hard_photos.py 2", "a face twice, or only alike": PY + "same_face.py", "made-up photos": NODE + "read_squares.mjs", **{f"photos that don't fit, {k}": NODE + f"wrong_photos.mjs {k}" for k in range(4)},
         "a square put right": NODE + "mend.mjs", "scrambles": NODE + "scramble.mjs", "Auto, with the voice": f"env ONLY='voice on|^the voice,' node ../shared/test/_auto.cjs {NAME} -" + (" live" if LIVE else ""), "the shared voice": f"node ../shared/test/voice.mjs {NAME}", "pictures come back after the background": NODE + "picture_lost.cjs" + (" live" if LIVE else ""), "every sentence has its clip": NODE + "clips.mjs", "the voice and its button": NODE + "one_voice.cjs" + (" live" if LIVE else ""), "no two cubes alike": NODE + "all_cubes.mjs",
         "the logo": f"node ../shared/test/logo.cjs {NAME}", "guide's model": f"python3 ../../guides/{NAME}/model.py", "version": "python3 ../../tools/app-version-check.py", "common page": "python3 ../../tools/app-page-check.py"}
for _a in sys.argv[1:]:
    if _a.startswith("--only="):
        TESTS = {k: v for k, v in TESTS.items() if re.search(_a[7:], k)}


def git(*a):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True).stdout


def site():
    """The files on the site that are not the ones of origin/main; and is the app on main at all?"""
    git("fetch", "-q", "origin", "main")
    files = [f for f in git("ls-tree", "-r", "--name-only", "origin/main", f"apps/{NAME}", f"guides/{NAME}").decode().split() if "/test/" not in f and "/build/" not in f and not f.endswith((".md", ".py"))]
    same = lambda f: subprocess.run(["curl", "-sfL", "--retry", "3", f"{SITE}{f}?qa={time.time()}"], capture_output=True).stdout == git("show", f"origin/main:{f}")  # noqa: E731
    with ThreadPoolExecutor(8) as pool:
        return [f for f, ok in zip(files, pool.map(same, files)) if not ok], any(f.startswith("apps/") for f in files)


def run(a):
    name, cmd = a
    t = time.time()
    try:
        r = subprocess.run("exec " + cmd, shell=True, cwd=APP, env={**os.environ, "NODE_PATH": NODE_PATH}, capture_output=True, text=True, timeout=900)
        code, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        code, out = 1, "WRONG: no end after 900 s"
    print(f"{'WRONG' if code else 'ok   '} {name} ({time.time() - t:.0f} s)", flush=True)
    return name, code, out


if __name__ == "__main__":
    NODE_PATH, bad = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip(), []
    if LIVE:
        other, there = site()
        good = there and not other
        print("the site is origin/main" if good else f"WRONG: not on the site as on main: {', '.join(other[:6]) or 'the app'}")
        bad += [] if good else ["the site"]
    with ThreadPoolExecutor(min(3, os.cpu_count() or 1)) as pool:
        got = list(pool.map(run, TESTS.items()))
    for name, code, out in got:
        if name == "issue by issue" or code:
            print(f"\n--- {name}\n" + "\n".join(out.strip().split("\n")[-40:]))
    bad += [n for n, c, _ in got if c]
    print("\n" + ("WRONG: " + ", ".join(bad) if bad else "all right"))
    if "--done" in sys.argv:
        version = re.search(r"VERSION = '([^']+)'", open(os.path.join(APP, "src/version.js")).read()).group(1)
        json.dump({"version": version, "app": git("log", "-1", "--format=%h", "--", f"apps/{NAME}/src", f"apps/{NAME}/index.html").decode().strip(), "live": LIVE,
                   "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "wrong": bad}, open(os.path.join(APP, "test/qa_last.json"), "w"), indent=1)
    sys.exit(1 if bad else 0)
