"""Is the reserve in Google faster than the computer at home? One start of the card: a warm-up picture of the 3x3, 10 pictures of the
Polaris clip one after another (as at home), 12 more by three Blenders at once.

    python3 tools/cloud-hw/compare.py FOLDER          # needs CLOUD_HW_URL, and the branch pushed. IT COSTS: README.md
    python3 tools/cloud-hw/compare.py FOLDER card [NAME] [DOLLARS]   # only the 10 pictures, the noise taken out by the card; compared with FOLDER/polaris-10.
                                                      # NAME: a folder for another card, DOLLARS: its price an hour (strong 3.19)
"""
import os
import re
import subprocess
import sys
import time

import order as O

HOME = 3.2                                 # seconds a picture on the RTX 5060: the clip "Corner turn", 133 pictures, 2026-12-26
CLIP = 750                                 # pictures of the clip whose price is asked


def names(guide, part, folder):
    return subprocess.run([sys.executable, os.path.join(O.HERE, "pictures.py"), os.path.join(O.ROOT, "tools", guide, "video"), part, folder],
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, check=True).stdout.split()


def run(guide, part, limit=None, to=None):
    """Orders the pictures of a part. Returns (seconds until each picture came, end.json)."""
    folder = os.path.join(sys.argv[1], to or part)
    os.makedirs(folder, exist_ok=True)
    order = {"branch": O.git("branch", "--show-current"), "commit": O.git("rev-parse", "HEAD"), "guide": guide, "part": part,
             "names": names(guide, part, folder)[:limit]}
    came, start = [], time.time()
    got, end = O.one(order, folder, seen=lambda name: came.append(time.time() - start) if name.endswith(".png") else None)
    if got < len(order["names"]) or not end or end["why"] != "all drawn":
        sys.exit(f"{part}: only {got} of {len(order['names'])} pictures; {end}")
    print(f"\n{part}: {got} pictures in {time.time() - start:.1f} s, the first after {came[0]:.1f} s; in the machine {end['seconds']} s")
    print("\n".join(line for line in end["log"].splitlines() if re.match("DEVICE|PICTURE", line)), flush=True)
    return came, end


def look(old, new, out):
    """The largest and the mean difference of all pictures in two folders (of 255), and one of them side by side."""
    from PIL import Image, ImageChops, ImageStat
    for name in sorted(os.listdir(new)):
        a, b = (Image.open(os.path.join(f, name)).convert("RGB") for f in (old, new))
        d = ImageChops.difference(a, b)
        print(name, "largest difference", max(m for _, m in d.getextrema()), "mean", round(sum(ImageStat.Stat(d).mean) / 3, 3))
    both = Image.new("RGB", (a.width * 2, a.height))
    both.paste(a, (0, 0)), both.paste(b, (a.width, 0))
    both.save(out)


def card(to="polaris-10-card", hour=O.HOUR):
    hour = float(hour)
    _, end = run("cloud-hw", "polaris-10-card", to=to)
    times = [float(s) for s in re.findall(r"^PICTURE \d+ ([\d.]+)", end["log"], re.M)][1:]
    one = sum(times) / len(times)
    print(f"\nA picture: {one:.2f} s; at home {HOME} s. A clip of {CLIP}: {CLIP * one / 60:.0f} minutes, about ${CLIP * one / 3600 * hour + hour / 4:.2f} with 15 idle minutes.")
    look(*(os.path.join(sys.argv[1], f) for f in ("polaris-10", to, to + ".side-by-side.png")))


def main():
    if O.git("ls-remote", "origin", "refs/heads/" + O.git("branch", "--show-current"))[:40] != O.git("rev-parse", "HEAD"):
        sys.exit("push first")
    if sys.argv[2:3] == ["card"]:
        return card(*sys.argv[3:])
    begin = time.time()
    first = run("beginner-3x3", "sample-step2", 1)[0][0]
    alone = [float(s) for s in re.findall(r"^PICTURE \d+ ([\d.]+)", run("cloud-hw", "polaris-10")[1]["log"], re.M)][1:]
    came, _ = run("cloud-hw", "polaris-12-shared")
    spent = time.time() - begin
    one, three = sum(alone) / len(alone), (came[-1] - came[2]) / (len(came) - 3)          # without each Blender's first picture
    best = min(one, three)
    print(f"\n1. From zero to the first picture: {first:.0f} s.")
    print(f"2. A picture: {one:.1f} s with one Blender, {three:.1f} s with three; at home {HOME} s. {'Faster' if best < HOME else 'Slower'} than home: {HOME / best:.1f} times its speed.")
    print(f"3. A clip of {CLIP} pictures: {CLIP * best / 60:.0f} minutes, about ${CLIP * best / 3600 * O.HOUR + O.HOUR / 4:.2f} with 15 idle minutes; at home {CLIP * HOME / 60:.0f} minutes.")
    print(f"This test: {spent / 60:.1f} minutes, about ${(spent / 3600 + 0.25) * O.HOUR:.2f} with 15 idle minutes.")


if __name__ == "__main__":
    main()
