"""The same 27 pictures of the 3x3 on two computers, timed in the same way: three Blenders at once, as for a real video (#110, #143).

    CUBE_GPU=1 python3 tools/cloud-hw/same.py home FOLDER TREE     # on this computer's own card, free
    python3 tools/cloud-hw/same.py google FOLDER TREE              # in Google. IT COSTS: README.md. Needs CLOUD_HW_URL
    python3 tools/cloud-hw/same.py table GOOGLE_FOLDER HOME_FOLDER # the two next to each other, and whether they look the same

TREE: a checkout of the branch claude/role-3x3-video at the commit below. FOLDER: new and empty; it gets the pictures and times.json.
Two kinds, timed separately: 9 with shadow faces (sample-step1, 3 turns, one for each Blender) and 18 plain ones (part1-story-v2,
9 turns). For each kind, the seconds a picture are measured while all three Blenders draw, without the start and the lonely end.
"""
import json
import os
import sys
import tempfile
import time

import order as O
import server as S

COMMIT = "7d35b4521e52200049e53b893c10f0b9c129ba23"
GUIDE = "beginner-3x3"
KINDS = {"shadow": ("sample-step1", """
    b963db6a8288d912 18e6320342e06adf 8bebe152769f4d88 2cdd01e612b362a4 f221acf8dab19a2a 6aee77335bc3da14 c2cb1f99fc3f0585
    ada43c47f9eecb47 2f0d78148c8ae0c5""".split()), "plain": ("part1-story-v2", """
    7b0cdc0ef8d42a99 e547529089b86d25 b7f855beb675bfd4 1a5b6e80c2816f57 d90fdc15fd7e5a4a ee278598317ac4e7 e7c5633dea8320b6
    dc85262f207433cf 3594211832eae756 40aa5d9de2112cbd ba16eee6feb11ead fdbce75ea329a606 afc5298fc83bed4b f76e111127548d92
    8d7e788dd7874428 1935ea6d313388d1 6b553b51b687dc44 2c4bd75c1ac70966""".split())}
VIDEO = {"the 1752 missing pictures": (1221, 531), "all 4379 pictures": (1221, 3158)}     # with shadow faces, without (video-3x3, 2026-12-27)


def draw(where, folder, tree):
    O.ROOT = tree
    if O.git("rev-parse", "HEAD") != COMMIT:
        sys.exit(f"{tree} is not at {COMMIT[:8]}")
    os.makedirs(folder, exist_ok=True)
    if os.listdir(folder):
        sys.exit(f"{folder} is not empty: take a new one")
    times = {kind: some(where, os.path.join(folder, kind), tree, *KINDS[kind]) for kind in KINDS}
    with open(os.path.join(folder, "times.json"), "w") as f:
        json.dump(times, f)
    for kind, came in times.items():
        print(f"{kind}: the first after {came[0]:.0f} s, then {each(came):.2f} s a picture; they came after (s):", *came)


def some(where, folder, tree, part, names):
    """Draws one kind; returns after how many seconds each picture came."""
    os.mkdir(folder)
    order = {"branch": "claude/role-3x3-video", "commit": COMMIT, "guide": GUIDE, "part": part, "names": names}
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
        with tempfile.TemporaryDirectory() as work:
            end = S.draw(order, os.path.join(tree, "tools", GUIDE, "video"), work, seen)
    if len(came) < len(names):
        sys.exit(f"{part}: only {len(came)} of {len(names)} pictures; {end}")
    return came


def each(came):
    """Seconds a picture, from the 3rd to the last but three: then all three Blenders draw."""
    last = len(came) - (3 if len(came) > 9 else 1)
    return (came[last] - came[2]) / (last - 2)


def on_grey(im):
    """As the video shows it: a see-through point has a colour that nobody sees."""
    from PIL import Image
    return Image.alpha_composite(Image.new("RGBA", im.size, (180, 185, 190, 255)), im).convert("RGB")


def table(google, home):
    from PIL import Image, ImageChops, ImageStat
    print("| | Google | home |\n|---|---|---|")
    rows = [json.load(open(os.path.join(f, "times.json"))) for f in (google, home)]
    line = lambda what, cells: print(f"| {what} |", " | ".join(cells), "|")          # noqa: E731
    line("to the first picture", [f"{r['shadow'][0]:.0f} s" for r in rows])
    line("a picture with shadow faces", [f"{each(r['shadow']):.2f} s" for r in rows])
    line("a plain picture", [f"{each(r['plain']):.2f} s" for r in rows])
    for what, (shadow, plain) in VIDEO.items():
        g, h = ((shadow * each(r["shadow"]) + plain * each(r["plain"])) / 60 for r in rows)
        line(what, [f"{g:.0f} minutes, ${g / 60 * O.HOUR + O.HOUR / 4:.2f}", f"{h:.0f} minutes, $0"])
    for kind, (_, names) in KINDS.items():
        for name in names:
            a, b = (on_grey(Image.open(os.path.join(f, kind, name + ".png")).convert("RGBA")) for f in (google, home))
            d = ImageChops.difference(a, b)
            seen = max(sum(d.getchannel(c).histogram()[11:]) for c in "RGB")
            print(kind, name, "largest difference", max(m for _, m in d.getextrema()), "mean", round(sum(ImageStat.Stat(d).mean) / 3, 3),
                  "points with more than 10 of 255:", seen, "of", a.width * a.height)
        both = Image.new("RGB", (a.width * 2, a.height))
        both.paste(a, (0, 0)), both.paste(b, (a.width, 0))
        both.save(os.path.join(google, kind + "-side-by-side.png"))


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("home", "google", "table"):
        sys.exit(__doc__)
    if sys.argv[1] == "table":
        table(*sys.argv[2:])
    else:
        draw(sys.argv[1], *map(os.path.abspath, sys.argv[2:]))
