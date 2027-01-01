"""The sound of a film again after the lines of its script were put in another order: the same recorded sentences, each at its new time.

    python3 move_voice.py GIT-REF PARTS OLD.m4a NEW.m4a [en|he]      # GIT-REF: where the scripts are as the old sound was made

PARTS: part1-story, or several, a,b (the full film: all four). Nothing is spoken, so it costs nothing. The sentences themselves must be the
same; only the silence between them gets longer or shorter, and it stops if a voice would be cut.
"""
import os
import subprocess
import sys
import tempfile

import numpy as np

import film as F

RATE = 48000


def times(parts):
    said, frames = [], 0
    for p in parts:
        f = F.Film(p)
        said += [(w, round((frames + at) / F.FPS * RATE)) for w, at in f.said]
        frames += len(f.line)
    return said, round(frames / F.FPS * RATE)


if __name__ == "__main__":
    ref, parts, old, new = sys.argv[1], sys.argv[2].split(","), sys.argv[3], sys.argv[4]
    lang = {"en": "eng", "he": "heb"}[sys.argv[5] if len(sys.argv) > 5 else "en"]
    now, total = times(parts)
    here = F.HERE
    with tempfile.TemporaryDirectory() as tmp:
        for p in parts:
            with open(os.path.join(tmp, p + ".txt"), "wb") as f:
                f.write(subprocess.run(["git", "show", f"{ref}:./{p}.txt"], cwd=here, capture_output=True, check=True).stdout)
        F.HERE = tmp
        before, end = times(parts)
        F.HERE = here
    assert [w for w, _ in now] == [w for w, _ in before], "the sentences are not the same"
    pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", old, "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"],
                                       capture_output=True, check=True).stdout, np.int16)
    pcm = np.pad(pcm, (0, max(0, end - len(pcm))))
    out, lead = np.zeros(total, np.int16), RATE // 20                 # a sentence goes with the 0.05 s before it
    for i, ((w, a), (_, b)) in enumerate(zip(before, now)):
        stop = before[i + 1][1] - lead if i + 1 < len(before) else end
        room = (now[i + 1][1] - lead if i + 1 < len(now) else total) - (b - lead)
        piece = pcm[a - lead:stop]
        assert abs(piece[room:]).max(initial=0) < 200, ("a voice would be cut", w)
        piece = piece[:room]
        out[b - lead:b - lead + len(piece)] = piece
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", "96k",
                    "-metadata:s:a:0", "language=" + lang, new], input=out.tobytes(), check=True)
    moved = [(b - a) / RATE for (_, a), (_, b) in zip(before, now)]
    print(f"{new}: {total / RATE:.2f} s, {len(now)} sentences, moved by {min(moved):.2f} to {max(moved):.2f} s")
