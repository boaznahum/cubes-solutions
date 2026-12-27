"""Sheets to look at a finished film: one picture of each sentence, and one in the middle of each turn.

    python3 film_sheets.py part3-step2 FILM.mp4 OUTDIR     # OUTDIR/part3-step2-sentences-1.png ..., -turns-1.png ...

Look for: the right layer turns, the blue move is the one that turns, outlines, ticks, no two texts on each other, words free.
The times come from the script and sound/ (make.py SCRIPT --sound); FILM may be a small copy, but with all frames.
"""
import json
import os
import subprocess
import sys

import make as K


def sheet(film, times, out, cols, width):
    frames = "+".join(f"eq(n\\,{round(t * K.FPS)})" for t in times)
    subprocess.run([os.environ.get("FFMPEG", "ffmpeg"), "-v", "error", "-y", "-i", film, "-vf",
                    f"select='{frames}',scale={width}:-1,tile={cols}x{-(-len(times) // cols)}", "-fps_mode", "passthrough",
                    "-frames:v", "1", out], check=True)
    print("wrote", out)


def turn_seconds(script):
    """The seconds of one turn after "do", as the script's last "speed" says."""
    return next((float(ln.split()[1]) for ln in reversed(open(script, encoding="utf-8").readlines()) if ln.startswith("speed ")), 0.6)


def main(part, film, out):
    script = os.path.join(K.HERE, part + ".txt")
    lengths = json.load(open(os.path.join(K.HERE, "sound", part + ".json"), encoding="utf-8"))
    total, _, log = K.play(script, lengths=lengths)
    starts, each = [t for t, kind, _ in log if kind == "text"] + [total], turn_seconds(script)
    turns = [(t, len(w.split())) for t, kind, w in log if kind == "turns"]
    said = []
    for a, b in zip(starts, starts[1:]):           # just before the turns, or well inside the sentence
        first = next((t for t, _ in turns if a < t < b), None)
        said.append(first - 0.3 if first else min(a + 3.2, b - 0.5))
    middle = [t + i * each + 0.41 * each for t, n in turns for i in range(n)]
    os.makedirs(out, exist_ok=True)
    for name, times, cols, width, many in (("sentences", said, 4, 480, 16), ("turns", middle, 6, 320, 24)):
        for i in range(0, len(times), many):
            sheet(film, times[i:i + many], os.path.join(out, f"{part}-{name}-{i // many + 1}.png"), cols, width)


if __name__ == "__main__":
    main(*sys.argv[1:])
