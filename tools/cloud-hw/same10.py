"""The same 10 pictures on two computers, timed in the same way: three Blenders at once, as for a real video (#110, #143).

    CUBE_GPU=1 python3 tools/cloud-hw/same10.py home FOLDER TREE     # on this computer's own card, free
    python3 tools/cloud-hw/same10.py google FOLDER TREE              # in Google. IT COSTS: README.md. Needs CLOUD_HW_URL
    python3 tools/cloud-hw/same10.py table GOOGLE_FOLDER HOME_FOLDER # the two next to each other, and whether they look the same

TREE: a checkout of the branch claude/role-3x3-video at the commit below. FOLDER: new and empty; it gets the pictures and times.json.
The pictures: 10 of the script sample-step1 with shadow faces, from its three turns, so that each Blender has its own turn.
"""
import json
import os
import sys
import time

import order as O
import server as S

COMMIT = "7d35b4521e52200049e53b893c10f0b9c129ba23"
GUIDE, PART = "beginner-3x3", "sample-step1"
NAMES = """b963db6a8288d912 18e6320342e06adf 71039210b90df2e1 20c8a86b5b6e6289 0a2ea81a36f9c9ff e146d1e385680f53 faddd5fca177d221 701776f62e402493 e7f7210a6f3e8370 0fca3b41db75864c""".split()
VIDEO = {"the 1752 missing pictures": (1221, 531), "all 4379 pictures": (1221, 3158)}     # with shadow faces, without (video-3x3, 2026-12-27)


def draw(where, folder, tree):
    O.ROOT = tree
    if O.git("rev-parse", "HEAD") != COMMIT:
        sys.exit(f"{tree} is not at {COMMIT[:8]}")
    os.makedirs(folder, exist_ok=True)
    if os.listdir(folder):
        sys.exit(f"{folder} is not empty: take a new one")
    order = {"branch": "claude/role-3x3-video", "commit": COMMIT, "guide": GUIDE, "part": PART, "names": NAMES}
    came, start = [], time.time()

    def seen(name, data=None):
        if name.endswith(".png"):
            came.append(round(time.time() - start, 2))
            if data:
                with open(os.path.join(folder, name), "wb") as f:
                    f.write(data)
    if where == "google":
        _, end = O.one(order, folder, seen=seen)
    else:
        work = os.path.join(folder, "work")
        os.mkdir(work)
        end = S.draw(order, os.path.join(tree, "tools", GUIDE, "video"), work, seen)
    if len(came) < len(NAMES):
        sys.exit(f"only {len(came)} of {len(NAMES)} pictures; {end}")
    with open(os.path.join(folder, "times.json"), "w") as f:
        json.dump(came, f)
    print("a picture came after (s):", *came)
    print(f"start {came[0]:.0f} s, then {each(came):.2f} s a picture")


def each(came):
    """Seconds a picture while all three Blenders draw: from the 3rd to the 9th (the 10th is drawn by one Blender alone)."""
    return (came[8] - came[2]) / 6


def table(google, home):
    from PIL import Image, ImageChops, ImageStat
    print("| | Google | home |\n|---|---|---|")
    rows = [json.load(open(os.path.join(f, "times.json"))) for f in (google, home)]
    print("| to the first picture |", " | ".join(f"{r[0]:.0f} s" for r in rows), "|")
    print("| a picture with shadow faces |", " | ".join(f"{each(r):.2f} s" for r in rows), "|")
    for what, (shadow, plain) in VIDEO.items():
        google_min, home_min = ((shadow + plain / 2) * each(r) / 60 for r in rows)      # a plain picture is one render, not two, and a smaller one
        print(f"| {what} | {google_min:.0f} minutes, ${google_min / 60 * O.HOUR + O.HOUR / 4:.2f} | {home_min:.0f} minutes, $0 |")
    for name in NAMES:
        a, b = (Image.open(os.path.join(f, name + ".png")).convert("RGBA") for f in (google, home))
        d = ImageChops.difference(a, b)
        print(name, "largest difference", max(m for _, m in d.getextrema()), "mean", round(sum(ImageStat.Stat(d).mean) / 4, 3))
    both = Image.new("RGBA", (a.width * 2, a.height), (180, 185, 190, 255))
    both.alpha_composite(a, (0, 0)), both.alpha_composite(b, (a.width, 0))
    both.convert("RGB").save(os.path.join(google, "side-by-side.png"))


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("home", "google", "table"):
        sys.exit(__doc__)
    if sys.argv[1] == "table":
        table(*sys.argv[2:])
    else:
        draw(sys.argv[1], *map(os.path.abspath, sys.argv[2:]))
