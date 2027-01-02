"""The voice of a finished clip of clips.py on the same clip drawn again: nothing is spoken, the sound is copied as it is.

    python3 revoice.py CLIP OLD-WITH-VOICE.mp4 NEW-SILENT.mp4 OUT.mp4 [CRF]

Only when neither the script's times nor the sentences have changed. How long the old clip stands still at each rest is read from its pictures:
the rest with which the moving pictures of the two clips are most alike. At the end it counts the frames where only one of them moves.
"""
import os
import re
import subprocess
import sys

import numpy as np

import clips as C
import speak as S
import speak_clips  # noqa: F401  (it gives speak.py the sentences of clips.py)

FPS = C.FPS


def small(path, w=320, h=180):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16)


def moving(v):
    """The frames that differ from the one before."""
    return np.array([False] + [(np.abs(b - a) > 12).mean() > 0.002 for a, b in zip(v, v[1:])])


if __name__ == "__main__":
    clip, old, new, out = sys.argv[1:5]
    crf = (sys.argv + ["16"])[5]
    assert not os.path.exists(out), "nothing is overwritten"
    line = C.story(clip)[1]
    cues = [round(t * FPS) for t, _ in S.SAY[clip]]
    v_old, v_new = small(old), small(new)
    n_old = len(v_old)
    assert len(v_new) == len(line), (len(v_new), len(line))
    d_new, d_old = moving(v_new), moving(v_old)
    ends = cues[1:] + [len(line)]

    def order_of(extra):
        hold = {e - 1: x for e, x in zip(ends, extra)}
        return [g for g in range(len(line)) for _ in range(1 + hold.get(g, 0))]
    # the rests are found one after the other: the one with which the moving pictures of the next stretch are the old ones
    extra = []
    for i, e in enumerate(ends[1:]):
        c, shift = ends[i], sum(extra)
        if not S.SAY[clip][i][1]:                            # nothing is said: speak.py adds no rest there
            extra.append(0)
            continue
        move = [k for k in range(c, e) if d_new[k]]
        assert move, (i + 2, "nothing moves in this sentence: its rest can't be found")
        far = [np.mean([np.abs(v_new[k] - v_old[k + shift + x]).mean() for k in move]) for x in range(n_old - len(line) - shift + 1)]
        extra.append(int(np.argmin(far)))
        print(f"sentence {i + 2}: {(c + sum(extra)) / FPS:.2f} s, difference {min(far):.2f}, one frame beside it {min(far[max(0, extra[-1] - 1):extra[-1]] + far[extra[-1] + 1:extra[-1] + 2] + [99]):.2f}")
    extra.append(n_old - len(line) - sum(extra))
    order = order_of(extra)
    assert len(order) == n_old and min(extra) >= 0, (len(order), n_old, extra)
    w, h = map(int, re.search(r"Video:.*? (\d{3,})x(\d{3,})", subprocess.run(["ffmpeg", "-hide_banner", "-i", new], capture_output=True, text=True).stderr).groups())
    size, at, data = w * h * 3 // 2, -1, b""
    read = subprocess.Popen(["ffmpeg", "-v", "error", "-i", new, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
    write = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", "-i", old, "-map", "0:v",
                              "-map", "1:a", "-c:v", "libx264", "-crf", crf, "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for g in order:
        while at < g:
            data, at = read.stdout.read(size), at + 1
        write.stdin.write(data)
    write.stdin.close()
    assert write.wait() == 0, "ffmpeg"
    d = moving(small(out))
    runs = np.nonzero(d != d_old)[0]
    near = [d_old[max(0, k - 3):k + 4].any() and d[max(0, k - 3):k + 4].any() for k in runs]
    print(f"{out}: {len(d)} frames, the old one {n_old}; only one of the two moves in {len(runs)} frames, {near.count(False)} of them not at the edge of a movement")
