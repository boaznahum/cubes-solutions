"""Everything at once: is the Polaris app good?   python3 test/qa.py [live] [--done] [--only=PATTERN | --but=FILE]

All tests of this folder (about an hour here), two at a time, then one test for each issue (comments.cjs; an issue that is still open is no error).
live     the app is on the site: also the site's files against origin/main, and the page there on four screens and issue by issue
--only   only the parts whose name has this pattern;  --but: not the parts that this output of an earlier run calls ok (a run of all is longer than a session's two hours)
--done   write down what was tested (test/qa_last.json; commit it)
By hand: look.cjs, colours.py, stills.py (Blender).
Exit 1: something is wrong."""
import datetime, json, os, re, subprocess, sys, time  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT, LAST, LIVE = os.path.abspath(os.path.join(APP, "../..")), os.path.join(APP, "test/qa_last.json"), "live" in sys.argv[1:]
SITE, NODE = "https://boaznahum.github.io/cubes-solutions/", "node test/"
AUTO = "node ../shared/test/_auto.cjs polaris-cube"
TESTS = {"four screens": NODE + "live.cjs" + ("" if LIVE else " here"), "an update of an open page": NODE + "update.cjs", "a link keeps the reader's way": NODE + "../../shared/test/_link_way.cjs polaris-cube", "issue by issue": NODE + "comments.cjs issues" + (" live" if LIVE else ""),
         "buttons, phone": NODE + "buttons.cjs 390 664", "buttons, small": NODE + "buttons.cjs 320 568", "buttons, on its side": NODE + "buttons.cjs 844 390",
         "the page and its menu": NODE + "page.cjs", "a reload keeps the cube": NODE + "keep.cjs" + (" live" if LIVE else ""), "a slow phone": NODE + "slow.cjs", "the named outline flashes": NODE + "flash.cjs" + (" live" if LIVE else ""), "Back above the ready cubes, and Step 1 like a 2x2": NODE + "like_2x2.cjs" + (" live" if LIVE else ""), "Step 3: the first four and the last four": NODE + "fours.mjs", **{f"2.6: {k}": "env ONLY=" + k + " " + NODE + "new_26.cjs" + (" live" if LIVE else "") for k in ("icons", "click", "zoom", "locks")}, "the row of taps": NODE + "live.mjs", "the row of steps": NODE + "player.mjs", "the stars, every case": NODE + "stars.mjs 2", "ten moves on one line": NODE + "title_fit.cjs", "the steps as data": NODE + "script.mjs 400", "the cube by hand": NODE + "hand.mjs 1000", "any cube by hand": NODE + "hand_any.mjs", "the small cube by hand": NODE + "hand_small.cjs" + (" live" if LIVE else ""), "by hand, as a reader": NODE + "hand.cjs" + (" live" if LIVE else ""), "by hand, Hebrew, small": NODE + "hand.cjs he 320x568" + (" live" if LIVE else ""), "by hand, sides held anyhow": NODE + "hand_turned.mjs 200", "by hand, sides held anyhow, as a reader": NODE + "hand.cjs turned" + (" live" if LIVE else ""), "no name twice": NODE + "keys.mjs", "the lessons are true": NODE + "lesson.mjs", "the ready cubes": "node build/bank.mjs check", **{f"guiding, {what}: {part}": NODE + f"guide.cjs {size} {part}" + (" live" if LIVE else "") for what, size in (("phone", "390x664"), ("small, Hebrew", "320x568 he"), ("on its side", "844x390")) for part in ("steps", "lessons", "walk", "buttons", "lost", "mixed")},
         "Auto, states and room": "env ONLY='states|on and off| x ' " + AUTO, "Auto, its buttons": "env ONLY='the buttons|what ends|without Auto' " + AUTO, "the speed, Auto's break": "env ONLY='the break,|the speed|the voice,' " + AUTO, "Auto, to the end": "env ONLY='to the end' " + AUTO, "Auto covers nothing, phone": NODE + "corner_look.cjs /tmp/corner", "Auto covers nothing, small": NODE + "corner_look.cjs /tmp/corner 320x568", "Auto covers nothing, on its side": NODE + "corner_look.cjs /tmp/corner 667x331",
         "photos, the whole page": NODE + "photo_page.cjs", "photos, the pages on small screens": "sh -c 'd=$(mktemp -d); node test/few_turns.mjs $d 2 && for s in \"375x667 en\" \"320x568 he\" \"844x390 en\" \"667x331 he\"; do node test/photo_look.cjs $d $s || exit 1; done'",
         "photos, tilted": NODE + "find_tilted.mjs 1 30", "photos, in every light": "bash test/photos_all.sh 2",
         "newest files": "node ../shared/test/loader.cjs polaris-cube",
         "the speaker, one voice": NODE + "one_voice.cjs", "the clips, through a whole cube": NODE + "real_voice.cjs" + (" live" if LIVE else ""), "every clip": "python3 build/voice_check.py",
         "the guide's steps": f"python3 test/way.py qa{int(time.time()) % 1000} 1000", "the steps' test is strict": "python3 test/way.py broken", "away and back": NODE + "away.cjs", "every picture comes back after the background": NODE + "picture_lost.cjs" + (" live" if LIVE else ""), "settings: the signs on or off": NODE + "../../shared/test/_settings.cjs" + (" live" if LIVE else ""), "the list of moves closes": NODE + "moves_close.cjs 390x664", "the list of moves closes, small and Hebrew": NODE + "moves_close.cjs 320x568 he", "the list of moves closes, on its side": NODE + "moves_close.cjs 844x390", "a reload in the middle of a page": NODE + "reload.cjs", "the leaves, any cube": NODE + "leaves.mjs 200", "finished stays finished": "node test/steps_kept.mjs 100", "the list's cells of the app": NODE + "cells.cjs" + (" live" if LIVE else ""), "finished stays in colour": "node test/leaves_kept.mjs 20", "stress": f"python3 test/stress.py qa{int(time.time()) % 1000} 60", "stress is strict": "python3 test/stress.py broken", "the clips' moves": "python3 test/rests.py", "the solver of the tests": "python3 test/solver.py",
         "from the guide": "python3 build/from_guide.py --check", "guide's model": "python3 ../../guides/polaris-cube/model.py", "version": "python3 ../../tools/app-version-check.py", "common page": "python3 ../../tools/app-page-check.py"}


for _a in sys.argv[1:]:
    if _a.startswith("--only="):
        TESTS = {k: v for k, v in TESTS.items() if re.search(_a[7:], k)}
    if _a.startswith("--but="):
        _ok = re.findall(r"^ok +(.+) \(\d+ s\)$", open(_a[6:]).read(), re.M)
        TESTS = {k: v for k, v in TESTS.items() if k not in _ok}


def git(*a):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True).stdout


def site():
    """The files on the site that are not the ones of origin/main."""
    git("fetch", "-q", "origin", "main")
    files = [f for f in git("ls-tree", "-r", "--name-only", "origin/main", "apps/polaris-cube", "guides/polaris-cube").decode().split() if "/test/" not in f and "/build/" not in f and not f.endswith((".md", ".py"))]
    same = lambda f: subprocess.run(["curl", "-sfL", "--retry", "3", f"{SITE}{f}?qa={time.time()}"], capture_output=True).stdout == git("show", f"origin/main:{f}")  # noqa: E731
    with ThreadPoolExecutor(8) as pool:
        return [f for f, ok in zip(files, pool.map(same, files)) if not ok], any(f.startswith("apps/polaris-cube/") for f in files)


def run(a):
    name, cmd = a
    t = time.time()
    try:
        r = subprocess.run("exec " + cmd, shell=True, cwd=APP, env={**os.environ, "NODE_PATH": NODE_PATH}, capture_output=True, text=True, timeout=1800)
        code, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        code, out = 1, "WRONG: no end after 1800 s"
    print(f"{'WRONG' if code else 'ok   '} {name} ({time.time() - t:.0f} s)", flush=True)
    return name, code, out


if __name__ == "__main__":
    NODE_PATH = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    bad = []
    if LIVE:
        other, there = site()
        print("the site is origin/main" if there and not other else f"WRONG: not on the site as on main: {', '.join(other[:6]) or 'the app'}")
        bad += [] if there and not other else ["the site"]
    with ThreadPoolExecutor(2) as pool:
        got = list(pool.map(run, TESTS.items()))
    for name, code, out in got:
        if name == "issue by issue" or code:
            print(f"\n--- {name}\n" + "\n".join(out.strip().split("\n")[-14:]))
    bad += [n for n, c, _ in got if c]
    print("\n" + ("WRONG: " + ", ".join(bad) if bad else "all right"))
    if "--done" in sys.argv:
        version = open(os.path.join(APP, "src/version.js")).read().split("VERSION = '")[1].split("'")[0]
        json.dump({"version": version, "app": git("log", "-1", "--format=%h", "--", "apps/polaris-cube/src", "apps/polaris-cube/index.html").decode().strip(), "live": LIVE,
                   "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "wrong": bad}, open(LAST, "w"), indent=1)
    sys.exit(1 if bad else 0)
