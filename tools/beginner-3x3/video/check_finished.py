"""Checks the finished videos, frame by frame and second by second. Needs numpy and ffmpeg; about 10 seconds a minute of video at most.

    python check_finished.py VIDEOS part1-story-v2 ...      # VIDEOS/PART-real.mp4
    python check_finished.py VIDEOS full                    # full-real.mp4, and its joins against the parts
    python check_finished.py --file X.mp4 X.en.srt          # any video with its subtitles

- flicker: a frame that differs from the one before and the one after, though these two are alike; and black frames
- the sound: how long, how loud, when the last word ends
- every sentence: is something spoken while its subtitle is there, and is it quiet just before the next one
- the full video: as many frames as the parts together, and at every join the same pictures as the end and the beginning of the parts
FFMPEG = another program. Ends with "ok", or with what is wrong.
"""
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")
W, H, FPS, RATE = 320, 180, 30, 16000


def frames(path):
    p = subprocess.Popen([FFMPEG, "-v", "error", "-i", path, "-an", "-fps_mode", "passthrough", "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(W * H)) == W * H:
        yield np.frombuffer(b, np.uint8).astype(np.int16)
    assert p.wait() == 0, path


def apart(a, b):
    """How different two frames are: the mean of the 1 % of the picture that differs most."""
    d = np.abs(a - b)
    return float(np.partition(d, -W * H // 100)[-W * H // 100:].mean())


def look(path):
    """(frames, seconds with a flicker, black frames, first two and last two frames)"""
    bad, black, n, last, ends = [], 0, 0, [], []
    for f in frames(path):
        n += 1
        black += f.max() < 40
        if len(last) == 2:
            a, b = last
            around, before, after = apart(a, f), apart(a, b), apart(b, f)
            if min(before, after) > 12 and around < min(before, after) / 3:
                bad.append(round((n - 2) / FPS, 2))
        if n <= 2:
            ends.append(f)
        last = (last + [f])[-2:]
    return n, bad, black, ends, last


def sound(path):
    b = subprocess.run([FFMPEG, "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"], check=True, capture_output=True).stdout
    return np.frombuffer(b, np.float32)


def loud(path):
    t = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    return re.findall(r"^ +I: +(\S+) LUFS", t, re.M)[-1], re.findall(r"^ +Peak: +(\S+) dBFS", t, re.M)[-1]


def cues(srt):
    for block in open(srt, encoding="utf-8-sig").read().strip().split("\n\n"):
        _, time, *words = block.split("\n")
        yield *[sum(float(x) * k for x, k in zip(t.replace(",", ".").split(":"), (3600, 60, 1))) for t in time.split(" --> ")], " ".join(words)


def check(path, srt):
    wrong = []
    n, bad, black, first, last = look(path)
    a = sound(path)
    level = np.array([np.sqrt(np.mean(a[i:i + RATE // 20] ** 2) + 1e-12) for i in range(0, len(a) - RATE // 20, RATE // 20)])        # 20 a second
    talk = level > 0.01
    end = np.flatnonzero(talk)[-1] / 20
    lufs, peak = loud(path)
    print(f"{os.path.basename(path)}: {n} frames = {n / FPS:.1f} s, sound {len(a) / RATE:.1f} s, last word ends at {end:.1f}; {lufs} LUFS, peak {peak}")
    if bad:
        wrong.append(f"flicker at {bad[:20]}")
    if black:
        wrong.append(f"{black} black frames")
    if abs(n / FPS - len(a) / RATE) > 0.1:
        wrong.append("sound and pictures aren't equally long")
    said = list(cues(srt))
    for (t0, t1, words) in said:
        part = talk[int(t0 * 20):int(t1 * 20)]
        if part.sum() < 4 or not part[:30].any():
            wrong.append(f"nothing spoken at {t0:.1f}: {words}")
        if t0 > 0.2 and talk[max(0, int(t0 * 20) - 2):int(t0 * 20)].all():
            wrong.append(f"still speaking when this begins, {t0:.1f}: {words}")
    if end < said[-1][0] or end > said[-1][1] + 0.3:
        wrong.append("the last word isn't in the last subtitle")
    print(f"   {len(said)} sentences;", "ok" if not wrong else "\n   ".join(["WRONG"] + wrong))
    return n, first, last, not wrong


if __name__ == "__main__":
    if sys.argv[1] == "--file":
        sys.exit(not check(*sys.argv[2:4])[3])
    folder, names, good = sys.argv[1], sys.argv[2:], True
    texts = os.path.join(HERE, "youtube")
    for name in names:
        n, _, _, ok = check(os.path.join(folder, name + "-real.mp4"), os.path.join(texts, name + "-real.en.srt"))
        good &= ok
        if name != "full":
            continue
        import full
        at, joins, parts = 0, [], []
        for part, _ in full.PARTS:
            count, _, _, first, last = look(os.path.join(folder, part + "-real.mp4"))
            parts.append((at, first, last))
            joins += [at, at + 1, at + count - 2, at + count - 1]
            at += count
        want = {k: f for start, first, last in parts for k, f in zip([start, start + 1], first)}
        want |= {start - 2 + k: f for (start, *_), (_, _, last) in zip(parts[1:] + [(at,)], parts) for k, f in enumerate(last)}
        off = [round(k / FPS, 2) for k, f in enumerate(frames(os.path.join(folder, "full-real.mp4"))) if k in want and apart(f, want[k]) > 2]
        ok = at == n and not off
        good &= ok
        print(f"   the parts together: {at} frames; at the joins:", "ok, the same pictures" if ok else f"WRONG at {off}")
    sys.exit(not good)
