"""Is PART-real.mp4 right? Compares it with the drawn PART.mp4 and makes a sheet of its half turns.

    python3 realistic_compare.py PART OUTDIR        # e.g. part3-step2; well under a minute

Prints size, length and whether the sound is the same, and the errors if the file is damaged. OUTDIR/PART-turns.png:
half turns (every kind there is in the video) soon after their start, the realistic cube above the drawn one: in each
pair the same layer must turn the same way.
"""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

PART, OUT = sys.argv[1], os.path.abspath(sys.argv[2])
sys.argv = ["make.py", PART + ".txt", "--old-sound"]
import make as K  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

FILES = [PART + "-real.mp4", PART + ".mp4"]


def out(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.strip()


def half_turns():
    """(frame number, move) of each half turn, about a third of its way in time."""
    real, now, found, at, seen = K.frame, [None, 0], [], [0], [None]

    def frame(sc, move=None, part=0.0):
        now[:] = [move, part]
        return None

    def emit(_, n):
        move, part = now
        if move and move.endswith("2") and 0.12 < part < 0.4 and seen[0] != move:
            found.append((at[0], move))
            seen[0] = move
        if not move or part >= 0.9:
            seen[0] = None
        at[0] += n
    K.frame = frame
    K.fade = lambda *_: lambda t: None
    K.play(emit)
    K.frame = real
    return found, at[0]


def picture(file, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{(n + .1) / K.FPS:.4f}", "-i", file, "-frames:v", "1", "-vf", "scale=480:270",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return Image.frombytes("RGB", (480, 270), raw)


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        sizes = [pool.submit(out, "ffprobe", "-v", "error", "-show_entries", "stream=width,nb_frames,duration", "-of", "csv=p=0", f) for f in FILES]
        sound = [pool.submit(out, "ffmpeg", "-v", "error", "-i", f, "-map", "0:a", "-f", "md5", "-") for f in FILES]
        damaged = pool.submit(subprocess.run, ["ffmpeg", "-v", "error", "-i", FILES[0], "-f", "null", "-"], capture_output=True, text=True)
        turns, total = half_turns()
        for f, s in zip(FILES, sizes):
            print(f, s.result().split())
        print("frames by the script:", total)
        print("sound:", "the same" if sound[0].result() == sound[1].result() else "DIFFERENT")
        print("decoding:", damaged.result().stderr[:300] or "clean")
        names = sorted({m for _, m in turns})
        firsts = [next(t for t in turns if t[1] == m) for m in names]
        some = (firsts + [t for t in turns if t not in firsts][::max(1, (len(turns) - len(firsts)) // 12)])[:20]
        shots = list(pool.map(lambda a: picture(*a), [(f, n) for n, _ in some for f in FILES]))
    print(len(turns), "half turns:", " ".join(names))
    sheet = Image.new("RGB", (5 * 480, (len(some) + 4) // 5 * 560), "white")
    for i, (n, m) in enumerate(some):
        x, y = i % 5 * 480, i // 5 * 560
        sheet.paste(shots[2 * i], (x, y))
        sheet.paste(shots[2 * i + 1], (x, y + 270))
        ImageDraw.Draw(sheet).text((x + 6, y + 6), f"{m} at {n / K.FPS:.1f} s", font=K.font(9), fill="black")
    os.makedirs(OUT, exist_ok=True)
    sheet.save(os.path.join(OUT, PART + "-turns.png"))
