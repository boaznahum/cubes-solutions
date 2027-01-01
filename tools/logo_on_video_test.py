"""Does the logo of a video hide anything (#216)? Every scene of every script of the 2x2 and the 3x3 is drawn once, and once in the middle of a turn, and the place under the logo must be empty:
only the background. The bandaged 5x5 is made on the computer with the voice, so its make.py keeps that place free by itself (see the numbers in its render()).

    python3 tools/logo_on_video_test.py
    python3 tools/logo_on_video_test.py beginner-3x3 part2-step1-v2.txt ...      # one guide, or only some of its scripts
"""
import importlib
import multiprocessing
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDES = ("2x2", "beginner-3x3")


def look(job):
    """(the biggest jump of brightness between two neighbours beside each other, under the logo and 6 px around it; the picture's name)"""
    import numpy as np
    from PIL import Image
    pic, name = job
    K, logo_on = sys.modules["make"], sys.modules["logo_on"]
    kept = []
    logo_on.video = lambda im, ss: kept.append(im.copy())
    pic()
    x, y, size = (v * K.SS for v in logo_on.ON_VIDEO)
    e = 6 * K.SS
    a = np.asarray(kept[0].convert("L").crop((max(0, x - e), max(0, y - e), x + size + e, y + size + e))).astype(int)
    return int(max(np.abs(np.diff(a, axis=0)).max(), np.abs(np.diff(a, axis=1)).max())), name


def scenes(script):
    """look() at every different scene of one script"""
    K, jobs, seen = sys.modules["make"], [], set()

    def emit(pic, n):
        if pic.func is not K.render:                     # a fade between two pictures that are looked at themselves
            return
        sc, move, part = pic.args
        key = (sc["title"], sc["card"], tuple(sc["place"]), tuple(sc["faces"]), bool(sc["goal"]), str(move), bool(part) and .3 < part < .7)
        if key not in seen and (not part or key[-1]):
            seen.add(key)
            jobs.append((pic, f"{script}: {sc['title'] or sc['card']} {move or ''}"))
    K.play(os.path.abspath(script), emit, voiced="guess")
    return [look(job) for job in jobs]


if len(sys.argv) > 1 and sys.argv[1] in GUIDES:
    folder = os.path.join(HERE, sys.argv[1], "video")
    os.chdir(folder)
    sys.path[:0] = [folder, HERE]
    sys.argv = ["make.py", *sys.argv[2:]]
    importlib.import_module("make")
    sys.modules["voice"] = None                              # nothing may be spoken here, a Google voice costs money: an "import voice" stops the test
    scripts = sorted((f for f in os.listdir(".") if f.startswith(("part", "sample")) and f.endswith(".txt")), key=os.path.getsize, reverse=True)
    if sys.argv[1:]:                                         # only the scripts named
        scripts = [f for f in scripts if f in sys.argv[1:]]
    with multiprocessing.get_context("fork").Pool(os.cpu_count()) as pool:      # a script each, side by side: to play one takes longer than to draw its scenes
        found = [f for part in pool.imap_unordered(scenes, scripts, 1) for f in part]
    bad = [f for f in found if f[0] > 6]
    print(f"{'WRONG' if bad else 'ok'}: {folder.split(os.sep)[-2]}: {len(found)} different scenes, the biggest jump under the logo is {max(found)[0]}")
    for f in bad[:10]:
        print("   ", *f)
    sys.exit(bool(bad))
sys.exit(any([subprocess.run([sys.executable, __file__, g]).returncode for g in GUIDES]))
