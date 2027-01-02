"""Is a whole film with the logo the same film, only with the logo? Compares every frame with the original (#216).

    python3 logo_check.py FILM.mp4 WITH_LOGO.mp4

Each frame of the copy must be the original's frame with the logo of tools/logo_on.py laid on it; four parts of the film are compared at the same time.
Compared in grey, in squares of 24 x 24 of 1920 x 1080. The sound must be the same, byte for byte.
"""
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import logo_on  # noqa: E402

W, H, FPS, SQ, PARTS = 1920, 1080, 30, 24, 4
WORST, LOGO_SEEN = 12, 20          # of 255: the most a square may differ; the least the logo must change its place


def probe(film, what):
    return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", f"stream={what}", "-of", "csv=p=0", film],
                          capture_output=True, text=True, check=True).stdout.strip().strip(",")


def sound(film):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", film, "-map", "0:a", "-c", "copy", "-f", "md5", "-"], capture_output=True, text=True, check=True).stdout


def frames(film, first, n):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-ss", str(max(0, first - 0.5) / FPS), "-i", film, "-frames:v", str(n),
                          "-vf", "format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    while len(raw := p.stdout.read(W * H)) == W * H:
        yield np.frombuffer(raw, np.uint8).reshape(H, W).astype(np.float32)


def part(job):
    a, b, first, n = job
    x, y, size = (round(v * 1.5) for v in logo_on.ON_VIDEO)
    logo = Image.open(logo_on.LOGO).convert("RGBA").resize((size, size), Image.LANCZOS)
    alpha = np.asarray(logo.getchannel("A"), np.float32) / 255
    grey = np.asarray(logo.convert("RGB").convert("L"), np.float32)
    seen = done = 0
    worst, when, least = 0, None, 1e9
    for i, (old, new) in enumerate(zip(frames(a, first, n), frames(b, first, n))):
        place = np.s_[y:y + size, x:x + size]
        changed = (np.abs(new[place] - old[place]) * alpha).sum() / alpha.sum()
        want = old.copy()
        want[place] = old[place] * (1 - alpha) + grey * alpha
        d = np.abs(new - want).reshape(H // SQ, SQ, W // SQ, SQ).mean(axis=(1, 3)).max()
        if d > worst:
            worst, when = d, (first + i) / FPS
        least = min(least, changed)
        seen += changed > LOGO_SEEN
        done += 1
    return done, seen, worst, when, least


if __name__ == "__main__":
    a, b = sys.argv[1:3]
    n, m = int(probe(a, "nb_read_packets")), int(probe(b, "nb_read_packets"))
    edges = [n * i // PARTS for i in range(PARTS + 1)]
    with ProcessPoolExecutor(PARTS) as pool:
        r = list(pool.map(part, [(a, b, s, e - s) for s, e in zip(edges, edges[1:])]))
    done, seen = sum(x[0] for x in r), sum(x[1] for x in r)
    worst, when = max((x[2], x[3]) for x in r)
    same = sound(a) == sound(b)
    print(f"frames: {n} and {m}, compared {done}; the logo is on {seen} (changes its place by at least {min(x[4] for x in r):.0f})")
    print(f"the most a square differs from the original with the logo: {worst:.1f} of 255, at {when:.1f} s; the sound is {'the same' if same else 'NOT the same'}")
    ok = n == m == done == seen and worst < WORST and same
    print("right" if ok else "WRONG")
    sys.exit(not ok)
