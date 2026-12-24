"""How fast this computer draws the realistic cube: 10 pictures with the processors, then the same with the NVIDIA card.

    python realistic_speed.py OUTDIR            # both; about 5 minutes on 4 processors, then the card
    python realistic_speed.py OUTDIR --cpu      # only the processors (--gpu: only the card)

Prints the seconds per picture and writes OUTDIR/speed-cpu.jpg and speed-gpu.jpg, the pictures side by side: the two must
look the same. Needs what realistic.py needs (Python 3.13, bpy, pillow, numpy). On Windows set PYTHONUTF8=1.
"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def draw(folder):
    """10 pictures: 5 of a turn with the hidden faces (step 2), 5 of a turn without (the last step)."""
    sys.path.insert(0, HERE)
    import realistic as Q
    sys.argv = ["real3d.py", os.devnull, "solved", "-", "0", str(Q.SIZE), str(Q.SAMPLES)]
    import real3d as R
    a, b = R.K.start("solve_step2"), R.K.start("solve_step5")
    keys = [Q.cube_key(R.K, a, "all", "Fw", (i + 1) / 6, (), (), 4.6) for i in range(5)]
    keys += [Q.cube_key(R.K, b, "all", "Rw", (i + 1) / 6) for i in range(5)]
    os.makedirs(folder, exist_ok=True)
    times, real = [], R.draw

    def timed(path):
        t = time.time()
        real(path)
        times.append(time.time() - t)
    R.draw = timed
    t = time.time()
    Q.draw_missing(R, folder, keys)
    from PIL import Image
    sheet = Image.new("RGB", (5 * 480, 2 * 480), (170, 175, 182))
    for i, k in enumerate(keys):
        im = Image.open(Q.file_of(folder, k)).convert("RGBA").resize((480, 480))
        sheet.paste(im, (i % 5 * 480, i // 5 * 480), im)
    sheet.save(folder + ".jpg", quality=88)
    print(f"RESULT {os.path.basename(folder)}: with hidden faces {sum(times[1:5]) / 4:.2f} s, without {sum(times[6:]) / 4:.2f} s "
          f"a picture (first ones {times[0]:.1f} and {times[5]:.1f}); all 10 with setting up {time.time() - t:.1f} s", flush=True)


if __name__ == "__main__":
    out = os.path.abspath(sys.argv[1])
    if "--one" in sys.argv:
        draw(out)
    else:
        for name, on in (("speed-cpu", ""), ("speed-gpu", "1")):
            if "--" + ("cpu" if on else "gpu") in sys.argv:
                continue
            r = subprocess.run([sys.executable, os.path.abspath(__file__), os.path.join(out, name), "--one"],
                               env={**os.environ, "CUBE_GPU": on, "PYTHONUTF8": "1"}, capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
            lines = [x for x in r.stdout.splitlines() if x.startswith("RESULT")]
            print("\n".join(lines) if lines else f"{name} failed:\n{(r.stdout + r.stderr)[-1500:]}", flush=True)
