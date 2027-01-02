"""Everything at once: is there a new version on the site, and is it good?   python3 test/qa.py [--photos DIR] [--quick] [--done]

1. Which version is on the site, is it new since the last QA (test/qa_last.json), and is it the one in this checkout? If not: git merge origin/main first.
2. All tests of this folder, the referee of the simple rules (tools/beginner-3x3/app_test), and on the site itself: live.cjs, comments.cjs, photo_sets.cjs.
Boaz's comments are the GitHub issues with the label "3x3 app": comments.cjs reads them.
--photos  the sets of photos, as in the README (DIR/black, DIR/plain, DIR/real). Left out: said at the end, because they must always be read
--quick   only what looks at the site       --done  write down that this version was tested (test/qa_last.json; commit it)
Three tests at a time, then three alone (two and a half minutes for those). Exit 1: something is wrong. A comment that is still open is not an error."""
import datetime, hashlib, json, os, subprocess, sys, tempfile, time, urllib.request  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT, SITE, LAST = os.path.abspath(os.path.join(APP, "../..")), "https://boaznahum.github.io/cubes-solutions/", os.path.join(APP, "test/qa_last.json")


def option(name):
    return os.path.abspath(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else None


PHOTOS = option("--photos")


def git(*a):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True).stdout.strip()


def on_site(f):
    for k in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(f"{SITE}{f}?qa={time.time()}", headers={"Cache-Control": "no-cache"}), timeout=30).read()
        except OSError as e:
            if k == 2:
                return str(e).encode()


def version():
    """(mark of the files on the site, files here that differ from them)"""
    files = [f for f in git("ls-files", "apps/beginner-3x3").split("\n") if f.count("/") == 2 and f.endswith((".html", ".css", "cubes.json")) or "/src/" in f or f.endswith("/index.json")] + ["guides/beginner-3x3/index.html", "guides/assets/style.css"] + [f for f in git("ls-files", "apps/shared").split("\n") if f.count("/") == 2 and f.endswith(".js")]
    with ThreadPoolExecutor(8) as pool:
        got = dict(zip(files, pool.map(on_site, files)))
    return hashlib.sha1(b"".join(hashlib.sha1(got[f]).digest() for f in files)).hexdigest()[:12], [f for f in files if open(os.path.join(ROOT, f), "rb").read() != got[f]]


REF, NODE = "../../tools/beginner-3x3/app_test/rules.py", "node test/"
TMP = tempfile.mkdtemp()      # for what a test leaves behind
SETS = f" sets={PHOTOS}" if PHOTOS else ""
SITE_TESTS = {"the site on four screens": NODE + "live.cjs", "the comments, on the site": NODE + "comments.cjs live issues"}
SITE_TESTS["the photo sets, on the site"] = f"{NODE}photo_sets.cjs {PHOTOS or '-'} live"
TESTS = {"common page": "python3 ../../tools/app-page-check.py", "page, hard cube": "PART=1 " + NODE + "browser.cjs -", "start": NODE + "start.cjs", "Auto, states and buttons": "ONLY='states|on and off|buttons' " + NODE + "auto.cjs", "the speed, Auto's break": "ONLY='the break|the speed|the voice,' " + NODE + "auto.cjs", "Back, one screen": "node ../shared/test/_back.cjs beginner-3x3", "what is finished stays, in colour": "node ../shared/test/_kept.mjs beginner-3x3", "Auto, to the end": "ONLY='to the end|what ends|without Auto' " + NODE + "auto.cjs", "Auto, room for the switch": "ONLY=' x ' " + NODE + "auto.cjs", "the menu": "node ../shared/test/menu.cjs beginner-3x3", "arrows, one half": "PART=1 " + NODE + "arrows.cjs", "arrows, the other half": "PART=2 " + NODE + "arrows.cjs", "Hebrew page": NODE + "hebrew_page.cjs", "page, yellow layer": "PART=2 " + NODE + "browser.cjs -", "page, scrambled": "PART=3 " + NODE + "browser.cjs -",
         "one voice": NODE + "one_voice.cjs", "the click of a turn": NODE + "click.cjs", "My cubes, reload": NODE + "last.cjs", "a reload in the middle of a page": NODE + "reload.cjs", "lost, and Back": NODE + "lost_back.cjs", "play with the cube, the numbers": NODE + "touch.mjs", "play with the cube": NODE + "play.cjs", "the list of moves": "node test/moves.mjs", "the hidden faces, the room": "node test/view.mjs", "the button Moves": "node ../shared/test/moves_page.cjs beginner-3x3", "Back on every page, and sideways": NODE + "sideways.cjs", "update": NODE + "update.cjs", "entered by hand, the check": NODE + "hand.mjs", "entered by hand, the page": NODE + "hand.cjs", "the shared page for it": "node ../shared/test/byhand.cjs", "the phone takes the pictures": NODE + "picture_lost.cjs", "speaker, language, camera": NODE + "sound.cjs", "to the next step": NODE + "skip.cjs", "to the start of the step": NODE + "first.cjs", "fast forward": NODE + "fast.cjs", "voice off, the pace": NODE + "pace.cjs", "photos, 390 px": NODE + f"photo_page.cjs{SETS}", "photos, 320 px": "SIZE=320,568 " + NODE + f"photo_page.cjs{SETS}", "photos, 375 px Hebrew": "SIZE=375,547 " + NODE + f"photo_page.cjs he{SETS}", "which one is your cube": NODE + "which.cjs", "change of way": NODE + "ways.mjs 150", "a tap too early": NODE + "early.cjs 6000", "reader's steps": NODE + "script.mjs 200", "stress": "python3 test/stress.py qa 300", "stress is strict": "python3 test/stress.py broken",
         "guide's marks": "python3 ../../tools/beginner-3x3/marks.py --check", "photos that are not one cube": NODE + "wrong_photos.mjs", "Boaz's sets in 13 lights": f"{NODE}colours_seen.cjs {TMP}/seen.json test/sets/* && {NODE}colours_seen.mjs {TMP}/seen.json && {NODE}deep_wrong.mjs {TMP}/seen.json", "the named outline flashes": f"python3 build/preview.py {TMP}/site && node ../../tools/beginner-3x3/app_test/flash_look.cjs {TMP}/site {TMP}/flash", "room beside the version": f"{NODE}version_look.cjs {TMP}/look",
         "guide's words": NODE + "page.mjs", "links into the app": NODE + "link.mjs", "a link in the page itself": "node ../shared/test/link.cjs beginner-3x3", "legal": NODE + "legal.mjs", "Hebrew": NODE + "hebrew.mjs", "the signs": NODE + "signs.mjs", "signs and settings": NODE + "settings.cjs", "the lessons": NODE + "lesson.mjs", "the Tutorial, ways back": "PART=1 " + NODE + "tutorial.cjs", "the Tutorial": "PART=2 " + NODE + "tutorial.cjs", "ready cubes": "node build/bank.mjs check", "cube = model": "python3 test/cube_model.py",
         "referee, Boaz's cube": f"python3 {REF} ../..", "referee, cross": f"python3 {REF} ../.. cases", "referee, starts": f"python3 {REF} ../.. start", "referee, random": f"python3 {REF} ../.. random 200 {int(time.time()) % 1000}", "referee is strict": f"python3 {REF} broken"}

ALONE = {"a lamp on some stickers": NODE + "shine.mjs test/faces.json", "each photo its own light": NODE + "uneven.mjs test/faces.json", "a layer turned between photos": NODE + "turned.mjs test/faces.json"}      # each takes all processors: after the others, one by one, or the tests that measure time complain
if PHOTOS:
    TESTS = {"all photo sets": f"python3 test/photos.py {PHOTOS} sets", "very different light": f"{NODE}light.cjs {PHOTOS}/black", **TESTS}


def run(a):
    name, cmd = a
    t, limit = time.time(), 900 if 'comments' in cmd or 'browser.cjs' in cmd else 300      # browser.cjs, parts 1 and 3: 7 to 9 minutes beside other tests
    try:
        r = subprocess.run(cmd, shell=True, cwd=APP, env={**os.environ, "NODE_PATH": NODE_PATH}, capture_output=True, text=True, timeout=limit)
        code, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        code, out = 1, f"WRONG: no end after {limit} s"
    print(f"{'ok   ' if not code else 'WRONG'} {name} ({time.time() - t:.0f} s)", flush=True)
    return name, code, out


if __name__ == "__main__":
    NODE_PATH = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    git("fetch", "-q", "origin", "main")
    mark, other = version(); main_then = git("rev-parse", "--short", "origin/main")      # at the start: main can move while the tests run
    last = json.load(open(LAST)) if os.path.exists(LAST) else {}
    print(f"on the site: version {mark}, " + ("the one that was tested on " + last["date"] if last.get("version") == mark else f"NEW since the last QA ({last.get('date', 'never')})"))
    ahead = git("log", "--oneline", "HEAD..origin/main", "--", "apps/beginner-3x3", "guides/beginner-3x3")
    if other:
        print("This checkout is not what is on the site:", ", ".join(other[:6]), "\n" + (f"main has more: merge it first\n{ahead}" if ahead else "a push needs about a minute, or there are changes here that aren't on main"))
    todo = SITE_TESTS if "--quick" in sys.argv else {**SITE_TESTS, **TESTS}
    with ThreadPoolExecutor(3) as pool:
        got = list(pool.map(run, todo.items()))
    if "--quick" not in sys.argv:
        got += [run(a) for a in ALONE.items()]
    print()
    for name, code, out in got:
        if name in SITE_TESTS and "four" not in name:
            print(f"--- {name}\n{out.strip()}\n")
        elif code:
            print(f"--- {name}\n" + "\n".join([x for x in out.split("\n") if "WRONG" in x or "Error" in x][:12] or out.strip().split("\n")[-12:]) + "\n")
    bad = [n for n, c, _ in got if c]
    if not PHOTOS:
        print("NOT TESTED: the made-up photo sets and those in Drive (--photos)")
    print("WRONG: " + ", ".join(bad) if bad else "all right" + (", but this checkout is not what is on the site" if other else ""))
    if "--done" in sys.argv and not other:
        json.dump({"version": mark, "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "main": main_then, "wrong": bad}, open(LAST, "w"), indent=1)
    sys.exit(1 if bad or other else 0)
