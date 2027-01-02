"""Everything at once: is there a new version on the site, and is it good?   python3 test/qa.py [--photos DIR] [--quick] [--done] [--here]

1. Which version is on the site, is it new since the last QA (test/qa_last.json), and is it the one in this checkout? If not: git merge origin/main first.
2. All tests of this folder, and on the site itself: live.cjs, the voice clips, comments.cjs, photo_sets.cjs.
Boaz's comments are the GitHub issues with the label "bandaged app": comments.cjs reads them.
--photos  the sets of photos, as in the README (DIR/drawn, DIR/real). Left out: said at the end, because they must always be read
--quick   only what looks at the site       --done  write down that this version was tested (test/qa_last.json; commit it)
--here    before a push: this checkout, not the site, also the comments, the ready cubes, the menu and the photo sets
Three tests at a time. Exit 1: something is wrong. A comment that is still open is not an error.
A new step of the guide: its tests go in STEPS, one line each; a test that no list names is found by itself and said ("NOT IN QA")."""
import datetime, glob, hashlib, json, os, re, subprocess, sys, time, urllib.request  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT, NAME = os.path.abspath(os.path.join(APP, "../..")), "apps/bandaged-5x5-step2"
SITE, LAST = "https://boaznahum.github.io/cubes-solutions/", os.path.join(APP, "test/qa_last.json")
GUIDE = ["guides/bandaged-5x5/index.html", "guides/assets/style.css"]


def option(name):
    return os.path.abspath(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else None


PHOTOS = option("--photos")


def git(*a):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True).stdout.strip()


def on_site(f, method="GET"):
    """What is on the site; with HEAD: only if it is there"""
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"{SITE}{f}?qa={time.time()}", headers={"Cache-Control": "no-cache"}, method=method), timeout=30) as r:
                return r.read() if method == "GET" else True
        except OSError as e:
            if k == 2:
                return str(e).encode() if method == "GET" else False


def version():
    """(mark of the files on the site, files here that differ from them)"""
    ours = [f for f in git("ls-files", NAME).split("\n") if (f.count("/") == 2 and f.endswith((".html", ".css", "cubes.json"))) or f.startswith(NAME + "/src/") or f.endswith("/index.json")]
    files = ours + GUIDE + [f for f in git("ls-files", "apps/shared").split("\n") if f.count("/") == 2 and f.endswith(".js")]
    with ThreadPoolExecutor(8) as pool:
        got = dict(zip(files, pool.map(on_site, files)))
    return hashlib.sha1(b"".join(hashlib.sha1(got[f]).digest() for f in files)).hexdigest()[:12], [f for f in files if open(os.path.join(ROOT, f), "rb").read() != got[f]]


def clips():
    """Every sentence of the lists on the site has its sound file there"""
    names = [f for f in git("ls-files", NAME + "/voice").split("\n") if f.endswith("/index.json")]
    want = [f"{os.path.dirname(f)}/{c}" for f in names for c in sorted(set(json.loads(on_site(f)).values()))]
    with ThreadPoolExecutor(16) as pool:
        no = [c for c, there in zip(want, pool.map(lambda c: on_site(c, "HEAD"), want)) if not there]
    return (1 if no or not want else 0), f"{len(want)} clips, missing on the site: {', '.join(no) or 'none'}"


NODE = "node test/"
AUTO = "PLAIN=1 node ../shared/test/_auto.cjs bandaged-5x5-step2"
SITE_TESTS = {**{f"the comments, on the site, part {k} of 5": f"PART={k} {NODE}comments.cjs live issues" for k in range(1, 6)}, "the site on four screens": NODE + "live.cjs", "every ready cube, step by step, on the site": "PART=1 " + NODE + "steps.cjs live", "every ready cube, advanced, on the site": "PART=2 " + NODE + "steps.cjs live", "reloads and lost, on the site": "PART=3 " + NODE + "steps.cjs live", "the voice clips on the site": clips}
if PHOTOS:
    SITE_TESTS["the photo sets, on the site"] = f"{NODE}photo_sets.cjs {PHOTOS} live"
if "--here" in sys.argv:
    SITE_TESTS = {**{f"the comments, this copy, part {k} of 5": f"PART={k} {NODE}comments.cjs issues" for k in range(1, 6)},
                  **{f"every ready cube, this copy, part {k} of 3": f"PART={k} {NODE}steps.cjs" for k in (1, 2, 3)},
                  "the menu": "node ../shared/test/menu.cjs bandaged-5x5-step2", **({"the photo sets, this copy": f"{NODE}photo_sets.cjs {PHOTOS}"} if PHOTOS else {})}
# the longest first. STEPS: the solution of each step of the guide, on random cubes, and is that test strict?
STEPS = {"step 2: stress": "python3 test/stress.py qa 300", "step 2: stress is strict": "python3 test/stress.py broken",
         "can the cube be solved, half of the cubes": "node test/analyse.mjs 0", "can the cube be solved, the other half": "node test/analyse.mjs 1",
         "the cyan outline stays and travels": "node test/slot.mjs",
         "scramble a cube": "node test/scramble.mjs 60", "step 5 as in the 3x3 app": "node test/like3.mjs", "scramble a cube, on the page": "node test/scramble.cjs", "scramble a cube, done with the guide's model": "node test/scramble_model.cjs 12",
         "the words and the outlines of step 6": "node test/words6.mjs", "is that check strict": "node test/words6.mjs broken",
         "purple arrows, and step 4 with a setup": "node test/arrows.mjs", "that test finds mistakes": "node test/arrows.mjs broken",
         "steps 3 and 4: stress": "python3 test/stress34.py qa 200", "steps 3 and 4: stress is strict": "python3 test/stress34.py broken",
         "step 5: stress": "python3 test/stress5.py qa 100", "step 5: stress is strict": "python3 test/stress5.py broken",
         "step 6: stress": "python3 test/stress6.py qa 100", "step 6: stress is strict": "python3 test/stress6.py broken",
         "step 5: every sentence is true": "node test/words5.mjs 60", "step 5: the check of the sentences is strict": "node test/words5.mjs broken",
         "step 1: stress": "python3 test/stress1.py qa 40", "every sentence has its clip": "python3 build/bank.py later qa 25 0 | node test/voice_all.mjs", "every sentence has its clip: strict": "node test/voice_all.mjs broken < /dev/null", "step 1: stress is strict": "python3 test/stress1.py broken", "step 1: every sentence is true": "python3 build/bank.py later qa 16 0 | node test/words1.mjs", "step 1: the check of the sentences is strict": "python3 build/bank.py later qa 16 0 | node test/words1.mjs broken", "the other way, some 600 changes": "PART=0 node test/ways.mjs", "the other way, the other half": "PART=1 node test/ways.mjs"}
TESTS = {"entered by hand, the check": "node test/hand.mjs", "by hand, sides held any way": "node test/hand_turned.mjs", "entered by hand, the page": NODE + "hand.cjs", "the shared page for it": "node ../shared/test/byhand.cjs", "the phone empties the pictures": NODE + "picture_lost.cjs", "photos, question, cube: back and forward": NODE + "ways_back.cjs", "the other way, as a reader": NODE + "ways.cjs", "one voice": NODE + "one_voice.cjs", "page, a case, the last cube": "PART=2 " + NODE + "browser.cjs", "lost": NODE + "lost.mjs", "seven screen sizes": NODE + "list.cjs", "the cube never moves": NODE + "heights.cjs", "which one is your cube": NODE + "which.cjs", "my cubes": NODE + "mine.cjs", "a colour put right": NODE + "mend.cjs", "to the next step": NODE + "skip.cjs", "Next without the voice": NODE + "next.cjs", "voice off: a second tap on Next": NODE + "second_tap.cjs", "speaker, camera": NODE + "sound.cjs", "Hebrew page": NODE + "hebrew.cjs",
         "page, lost": "PART=1 " + NODE + "browser.cjs", "page, advanced, reload": "PART=3 " + NODE + "browser.cjs", "page, steps 3 and 4": "PART=6 " + NODE + "browser.cjs", "page, steps 5 and 6": "PART=7 " + NODE + "browser.cjs", "page, clips that fail": "PART=5 " + NODE + "browser.cjs", **STEPS, "update": NODE + "update.cjs",
         "photos any way round": "node test/ways_round.mjs 60",
         "a layer turned between two photos": "node test/turned_between.mjs 40", "rows on one page, each with an arrow": "node test/script.mjs", "the lessons are true": "node test/lesson.mjs", "where the sub-steps begin": "node test/substeps.mjs", "the smallest phone: the line under the cube": "node test/small_shots.cjs /tmp", "the text after the phone is turned": "node ../shared/test/_rolled.cjs bandaged-5x5-step2", "the Tutorial and the introduction": NODE + "tutorial.cjs", "the lessons during a step, and back": NODE + "help.cjs", "the hidden faces that matter": "node test/view.mjs", "the size of the cube, the zoom": NODE + "view.cjs", "the signs on the pieces": "node test/signs.mjs", "all clips are good": "python3 build/voice_check.py", "settings": "node ../shared/test/_settings.cjs bandaged-5x5-step2", "the click of a turn": "node ../shared/test/_click.cjs bandaged-5x5-step2", "the icons at the top": "node ../shared/test/_top.cjs bandaged-5x5-step2", "links into the app": "node test/link.mjs", "the list of moves": "node test/moves.mjs", "... and its ways back": "node ../shared/test/moves_page.cjs bandaged-5x5-step2", "a reload in the middle of a page": "node ../shared/test/_reload.cjs bandaged-5x5-step2", "lost, and back to the same page": "node ../shared/test/_lost_back.cjs bandaged-5x5-step2", "photos have numbers and a trash": "node ../shared/test/_numbers.cjs bandaged-5x5-step2", "the 3x3 flashes in cyan": NODE + "flash.cjs", "Auto, states and room": "ONLY='states|on and off| x ' " + AUTO, "Auto, its buttons": "ONLY='the buttons|what ends|without Auto' " + AUTO, "the speed, Auto's break": "ONLY='the break,|the speed|the voice,' " + AUTO, "Back, one screen": "node ../shared/test/_back.cjs bandaged-5x5-step2", "what is finished stays, in colour": "node ../shared/test/_kept.mjs bandaged-5x5-step2", "Auto, to the end": "ONLY='to the end' " + AUTO, "a named outline flashes": NODE + "named.cjs", "voice off: the text rolls, the pace": NODE + "pace.cjs", ">>, step by step": NODE + "fast.cjs learn", ">>, advanced": NODE + "fast.cjs quick", "guide's words": NODE + "page.mjs", "ready cubes": NODE + "bank.mjs", "cube = model": "python3 test/cube_model.py", "Hebrew words": NODE + "hebrew.mjs", "common page for all apps": "python3 ../../tools/app-page-check.py"}
if PHOTOS:
    real = sorted(glob.glob(os.path.join(PHOTOS, "real", "*")))
    TESTS = {"stickers moved": f"node test/stickers.mjs {PHOTOS}/faces.json 6", **({"page, real photos": "PART=4 " + NODE + "browser.cjs '' " + " ".join(f"{real[-1]}/{k}.jpg" for k in range(1, 7))} if real else {}), **TESTS}
ALONE = {"all photo sets": f"python3 test/photos.py {PHOTOS} sets", "reflections on the stickers": f"python3 test/photos.py {PHOTOS} shine"} if PHOTOS else {}      # it uses the whole computer
NO_TEST = {"zoom.cjs", "view_look.cjs", "lesson_look.cjs", "hand_shots.cjs", "version_look.cjs", "lines_cut.cjs", "where_said.mjs", "pages_shots.cjs", "words_of.mjs", "site.cjs", "drawn_shots.cjs", "fast_shots.cjs", "parts6_shots.cjs", "three_shots.cjs", "pace_look.cjs", "safe_shots.cjs", "lit_shots.cjs", "talk_shot.cjs", "slot_shots.cjs", "save_shots.cjs", "step1_shots.cjs", "arrow_shots.cjs", "reading_shots.cjs", "ask.mjs", "ask34.mjs", "ask5.mjs", "ask6.mjs", "ask1.mjs", "buttons.cjs", "analyse_shots.cjs", "real_set.py", "qa.py", "turning.cjs", "hebrew_shots.cjs", "light.mjs", "squares.mjs", "crude_fixes.py", "look.cjs"}      # helpers, pictures for the eye, measurements; light.mjs runs in photos.py


def run(a):
    name, cmd = a
    t = time.time()
    try:
        if callable(cmd):
            code, out = cmd()
        else:
            r = subprocess.run(cmd, shell=True, cwd=APP, env={**os.environ, "NODE_PATH": NODE_PATH}, capture_output=True, text=True, timeout=1800)
            code, out = r.returncode, r.stdout + r.stderr
    except Exception as e:  # noqa: BLE001  (a test that can't run is a wrong test, the others go on)
        code, out = 1, f"WRONG: {e}"
    print(f"{'ok   ' if not code else 'WRONG'} {name} ({time.time() - t:.0f} s)", flush=True)
    return name, code, out


if __name__ == "__main__":
    NODE_PATH = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    start = time.time()
    git("fetch", "-q", "origin", "main")
    here = "--here" in sys.argv
    mark, other = ("", []) if here else version()
    last = json.load(open(LAST)) if os.path.exists(LAST) else {}
    print("this checkout: " + git("log", "--oneline", "-1") if here else f"on the site: version {mark}, " + ("the one that was tested on " + last["date"] if last.get("version") == mark else f"NEW since the last QA ({last.get('date', 'never')})"))
    ahead = git("log", "--oneline", "HEAD..origin/main", "--", NAME, "guides/bandaged-5x5")
    if other:
        print("This checkout is not what is on the site:", ", ".join(other[:6]), "\n" + (f"main has more: merge it first\n{ahead}" if ahead else "a push needs about a minute, or there are changes here that aren't on main"))
    quick = "--quick" in sys.argv
    got = [] if quick else [run(a) for a in ALONE.items()]
    with ThreadPoolExecutor(3) as pool:
        got += list(pool.map(run, (SITE_TESTS if quick else {**SITE_TESTS, **TESTS}).items()))
    print()
    for name, code, out in got:
        if name in SITE_TESTS and "four" not in name and "ready" not in name:
            print(f"--- {name}\n{out.strip()}\n")
        elif name == "stickers moved":
            print(f"--- {name}\n{out.strip()}\n")
        elif code:
            print(f"--- {name}\n" + "\n".join([x for x in out.split("\n") if "WRONG" in x or "Error" in x][:12] or out.strip().split("\n")[-12:]) + "\n")
    bad = [n for n, c, _ in got if c]
    text = " ".join(str(c) for c in [*SITE_TESTS.values(), *TESTS.values(), *ALONE.values(), "photos.py photo_sets.cjs stickers.mjs shine.mjs shine_squares.mjs"])
    text += " live.cjs" if here else ""      # it looks only at the site
    unknown = [f for f in sorted(os.listdir(os.path.join(APP, "test"))) if re.search(r"\.(cjs|mjs|py)$", f) and f not in NO_TEST and f not in text]
    if unknown:
        print("NOT IN QA:", ", ".join(unknown), "(add them to TESTS or STEPS in test/qa.py)")
        bad += unknown
    if not PHOTOS:
        print("NOT TESTED: the photo sets (--photos)")
    print(f"{time.time() - start:.0f} s.", "WRONG: " + ", ".join(bad) if bad else "all right" + (", but this checkout is not what is on the site" if other else ""))
    if "--done" in sys.argv and not other and not here:
        json.dump({"version": mark, "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "main": git("rev-parse", "--short", "origin/main"), "wrong": bad}, open(LAST, "w"), indent=1)
    sys.exit(1 if bad or other else 0)
