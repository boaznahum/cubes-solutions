"""Everything at once: is the Skewb app good?   python3 test/qa.py [live] [--done]

All tests of this folder, four at a time, then one test for each issue (comments.cjs; an issue that is still open is no error).
live     the app is on the site: also the site's files against origin/main, and the page there on four screens and issue by issue
--done   write down what was tested (test/qa_last.json; commit it)
Not yet: photos (#149), the voice: one_voice.cjs (#150), an update of a page that is open: update.cjs (when there is a second version).
Exit 1: something is wrong."""
import datetime, json, os, subprocess, sys, time  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT, LAST, LIVE = os.path.abspath(os.path.join(APP, "../..")), os.path.join(APP, "test/qa_last.json"), "live" in sys.argv[1:]
SITE, NODE = "https://boaznahum.github.io/cubes-solutions/", "node test/"
AUTO = "node ../shared/test/_auto.cjs skewb"
TESTS = {"features": NODE + "features.cjs" + (" live" if LIVE else ""), "an update of an open page": NODE + "update.cjs", "a tap before the app is ready": NODE + "early.cjs",
         "issue by issue": NODE + "comments.cjs issues" + (" live" if LIVE else ""), "four screens": NODE + "live.cjs" + ("" if LIVE else " here"),
         "the lessons, what they say": NODE + "lesson.mjs", "the lessons in the page": NODE + "tutorial.cjs", "the signs": NODE + "signs.mjs", "larger, nothing cut": NODE + "view.cjs", "the zoom": NODE + "zoom.cjs", "an old place in a row": NODE + "old_row.cjs", "the outlines stay": "AT=4 node ../shared/test/outlines.cjs skewb",
         "the settings": "node ../shared/test/_settings.cjs skewb", "the click of a turn": "node ../shared/test/_click.cjs", "the icons at the top": "node ../shared/test/_top.cjs skewb",
         "buttons, phone": NODE + "buttons.cjs 390 760", "buttons, small": NODE + "buttons.cjs 320 640", "buttons, on its side": NODE + "buttons.cjs 800 380",
         "Auto, states and room": "ONLY='states|on and off| x ' " + AUTO, "Auto, its buttons": "ONLY='the buttons|what ends|without Auto' " + AUTO, "the speed, Auto's break": "ONLY='the break,|the speed|the voice,' " + AUTO, "Back, one screen": "node ../shared/test/_back.cjs skewb", "what is finished stays, in colour": "node ../shared/test/_kept.mjs skewb 100", "Auto, to the end": "ONLY='to the end' " + AUTO,
         "every turn is seen": NODE + "turns.cjs 1000 2", "... also with quick taps": NODE + "turns.cjs 300 5 fast",
         "reader's steps": NODE + "script.mjs 500", "stress": f"python3 test/stress.py qa{int(time.time()) % 1000} 500", "stress is strict": "python3 test/stress.py broken",
         "guide's marks": "python3 ../../tools/skewb/marks.py --check", "guide's words": NODE + "page.mjs", "links": NODE + "links.mjs", "links into the app": NODE + "link.mjs", "the list of moves": "node test/moves.mjs", "... and its ways back": "node ../shared/test/moves_page.cjs skewb", "a reload in the middle of a page": "node ../shared/test/_reload.cjs skewb", "lost, and back to the same page": "node ../shared/test/_lost_back.cjs skewb", "photos have numbers and a trash": "node ../shared/test/_numbers.cjs skewb", "six photos -> one Skewb": NODE + "assemble.mjs 40", "drawn photos, read": NODE + "read_photos.mjs 3 tilted", "drawn photos, stickerless": NODE + "read_photos.mjs 3 shine 11 plastic", "can this Skewb be": NODE + "legal.mjs", "entered by hand, the check": NODE + "hand.mjs", "entered by hand, the page": NODE + "hand.cjs" + (" live" if LIVE else ""), "the shared page for it": "node ../shared/test/byhand.cjs", "every picture comes back": NODE + "picture_lost.cjs" + (" live" if LIVE else ""), "real photos, corners by hand": NODE + "real_photos.mjs 20", "stickerless, found without a dot": NODE + "plastic.mjs 2", "the real scrambled Skewb": NODE + "real_scrambled.mjs", "... in the page": NODE + "real_page.cjs", "the second tap jumps": NODE + "second_tap.cjs", "the page after a jump": NODE + "jump.cjs", "the named outline flashes": NODE + "flash.cjs en" + (" live" if LIVE else ""), "... in Hebrew": NODE + "flash.cjs he" + (" live" if LIVE else ""), "narrow phones, 320": NODE + "narrow.cjs 320 568", "narrow phones, 360": NODE + "narrow.cjs 360 640", "photos in the page": NODE + "photo_page.cjs", "list of the voice": NODE + "../../../tools/skewb/voice/sentences_page.mjs --check", "the speaker, with made-up clips": NODE + "voice_button.cjs", "no voice of the phone": NODE + "one_voice.cjs", "the clips themselves": NODE + "real_voice.cjs 1", "every clip is good": "python3 build/voice_check.py", "one face twice": NODE + "twice.mjs 4", "six photos of the guide's model": "python3 test/photos_model.py 60", "Hebrew": NODE + "hebrew.mjs", "ready Skewbs": "node build/bank.mjs check",
         "Skewb = model": "python3 test/cube_model.py", "guide's model": "python3 ../../guides/skewb/model.py", "version": "python3 ../../tools/app-version-check.py", "common page": "python3 ../../tools/app-page-check.py"}


def git(*a):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True).stdout


def site():
    """The files on the site that are not the ones of origin/main."""
    git("fetch", "-q", "origin", "main")
    files = [f for f in git("ls-tree", "-r", "--name-only", "origin/main", "apps/skewb", "guides/skewb").decode().split() if "/test/" not in f and "/build/" not in f and not f.endswith((".md", ".py"))]
    same = lambda f: subprocess.run(["curl", "-sfL", "--retry", "3", f"{SITE}{f}?qa={time.time()}"], capture_output=True).stdout == git("show", f"origin/main:{f}")  # noqa: E731
    with ThreadPoolExecutor(8) as pool:
        return [f for f, ok in zip(files, pool.map(same, files)) if not ok], any(f.startswith("apps/skewb/") for f in files)


def run(a):
    name, cmd = a
    t = time.time()
    try:
        r = subprocess.run(cmd, shell=True, cwd=APP, env={**os.environ, "NODE_PATH": NODE_PATH}, capture_output=True, text=True, timeout=3600 if name == "issue by issue" else 400)   # every issue, one after another
        code, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        code, out = 1, "WRONG: no end after 400 s"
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
            print(f"\n--- {name}\n" + "\n".join(out.strip().split("\n")[-(200 if name == "issue by issue" else 40):]))
    bad += [n for n, c, _ in got if c]
    print("\n" + ("WRONG: " + ", ".join(bad) if bad else "all right"))
    if "--done" in sys.argv:
        version = open(os.path.join(APP, "src/version.js")).read().split("VERSION = '")[1].split("'")[0]
        json.dump({"version": version, "app": git("log", "-1", "--format=%h", "--", "apps/skewb/src", "apps/skewb/index.html").decode().strip(), "live": LIVE,
                   "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "wrong": bad}, open(LAST, "w"), indent=1)
    sys.exit(1 if bad else 0)
