"""A bridge: lets the reserve draw the Polaris clip of tools/polaris-cube/video/clip.py, which has no realistic.py of its own.

The machine in Google draws what the realistic.py of an order's guide says (../pictures.py). This one is the guide "cloud-hw"; its
parts are the .txt files here, one line each: how many pictures of the clip, spread over all of it, and "together" (one Blender after
another) or "shared" (three Blenders at once), and "card" if the card, not the processors, takes the noise out of the picture. For the speed test, ../compare.py. The size and quality are home's: 1920 wide, 128 samples.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
POLARIS = os.path.join(HERE, "old", "tools", "polaris-cube", "video")      # as on 2026-12-26 (290f127): the test compares with pictures of that day, and needs no shapely
WIDTH, SAMPLES = map(int, os.environ.get("REHEARSAL", "1920 128").split())


def clip():
    sys.path.insert(0, POLARIS)
    import clip as C
    return C


def keys(part):
    """[(how shared, 0, number of the picture)]: the first two decide which Blender draws it."""
    count, how = open(part, encoding="utf-8").read().split()[:2]
    return [(how if how == "together" else i, 0, i) for i in range(int(count))]


def file_of(folder, key):
    return os.path.join(folder, f"{0xc1000000 + key[2]:016x}.png")


def poses(count):
    """The pictures: (twist, turn), different ones only, evenly over the clip."""
    every = list(dict.fromkeys(clip().timeline()))
    return [every[round(i * (len(every) - 1) / max(1, count - 1))] for i in range(count)]


def draw_all(folder, some, count):
    if not some:
        return
    began = time.time()
    C = clip()
    import bpy
    C.scene(WIDTH, SAMPLES)
    sc = bpy.context.scene
    if "card" in open(sys.argv[1], encoding="utf-8").read().split():
        sc.cycles.denoising_use_gpu = True
    prefs = bpy.context.preferences.addons["cycles"].preferences
    print("DEVICE", sc.cycles.device, prefs.compute_device_type, [d.name for d in prefs.devices if d.use], "denoising on the card:", sc.cycles.denoising_use_gpu, f"scene ready after {time.time() - began:.1f} s", flush=True)
    for key in some:
        t = time.time()
        path = file_of(folder, key)
        C.draw(path[:-4] + ".part.png", *poses(count)[key[2]])
        os.replace(path[:-4] + ".part.png", path)
        print(f"PICTURE {key[2]} {time.time() - t:.2f}", flush=True)


def main():
    part, folder = os.path.abspath(sys.argv[1]), sys.argv[2]
    all_keys = keys(part)
    for k in all_keys:
        file_of(folder, k)
    if "--count" not in sys.argv:
        draw_all(folder, all_keys, len(all_keys))
