"""A quick look at a script without making the video: one small picture per scene (each picture that stays at least
half a second), on sheets.

    python3 stills.py part8-step6b.txt OUTDIR     # OUTDIR/part8-step6b-stills-1.png ...; no voice, a few seconds
    python3 stills.py part8-step6b.txt OUTDIR 12 40     # only these scenes, each one big (counted from 1, row by row, 24 on a sheet)
"""
import multiprocessing
import os
import sys

SCRIPT, OUT, BIG = sys.argv[1], sys.argv[2], [int(n) for n in sys.argv[3:]]
sys.argv = ["make.py", SCRIPT, "--check"]
import make as K  # noqa: E402
from PIL import Image  # noqa: E402

lines = [ln for ln in open(SCRIPT, encoding="utf-8") if not ln.startswith("voice")]
quiet = os.path.join(OUT, "quiet-" + os.path.basename(SCRIPT))
open(quiet, "w", encoding="utf-8").writelines(("wait 0.5\n" if ln.startswith(("do ", "play ")) else "") + ln for ln in lines)
K.SCRIPT = quiet
PICS = []


def small(i):
    return Image.frombytes("RGB", (K.W, K.H), PICS[i]()).resize((480, 270), Image.LANCZOS)


if __name__ == "__main__":
    def fades(pic, n):                     # a fade must be between two pictures (it is not drawn here)
        assert pic.func is not K.mix or all(callable(x) for x in pic.args[:2]), pic.args[2]
    K.play(fades)
    was, K.film = K.film, lambda emit, secs, picture: was(None, secs, picture)      # no fades
    K.play(lambda pic, n: PICS.append(pic) if n > 7 else None)
    name = os.path.splitext(os.path.basename(SCRIPT))[0]
    for n in BIG:
        Image.frombytes("RGB", (K.W, K.H), PICS[n - 1]()).save(os.path.join(OUT, f"{name}-scene-{n}.png"))
    if BIG:
        os.remove(quiet)
        sys.exit()
    with multiprocessing.get_context("fork").Pool() as pool:
        ims = pool.map(small, range(len(PICS)))
    for k in range(0, len(ims), 24):
        sheet = Image.new("RGB", (4 * 480, 6 * 270), "white")
        for j, im in enumerate(ims[k:k + 24]):
            sheet.paste(im, (j % 4 * 480, j // 4 * 270))
        sheet.save(os.path.join(OUT, f"{name}-stills-{k // 24 + 1}.png"))
    print(len(ims), "scenes")
    os.remove(quiet)
