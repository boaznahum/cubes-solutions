"""Makes the videos with the realistic cube on a Windows computer with an NVIDIA card. After tools/bandaged-5x5/video/make_real_pc.py.

    set PYTHONUTF8=1
    python make_real_pc.py OUTDIR part1-story part2-step1 ...      # one video after the other, in this order
    python make_real_pc.py OUTDIR --join part1-story-v2 ...        # only put together: stops when a cube picture is missing, draws nothing
    python make_real_pc.py OUTDIR --setup                          # once: what the Ubuntu side needs, into OUTDIR\\wsl-lib

Windows draws the cubes with the card (realistic.py, 3 runs at once); WSL's Ubuntu puts the video together (make.py). The
voice is already in sound/ (made with the drawn video, on the computer that has the voice). Run it again after a stop: finished pictures and videos
are kept. A finished video is OUTDIR\\PART-real.mp4, then copied beside its script. The computer doesn't go to sleep while
this runs (no setting is changed). Needs Python 3.13 with bpy, pillow, numpy. Stop it with Ctrl+C.
"""
import ctypes
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1])
CUBES, LIB = os.path.join(OUT, "cubes"), os.path.join(OUT, "wsl-lib")
RUNS = 3


def linux(path):
    return f"/mnt/{path[0].lower()}{path[2:]}".replace("\\", "/")


def say(*words):
    line = time.strftime("%H:%M:%S ") + " ".join(map(str, words))
    print(line, flush=True)
    with open(os.path.join(OUT, "progress.txt"), "a", encoding="utf-8") as f:
        f.write(line + "\n")


def setup():
    subprocess.run([sys.executable, "-m", "pip", "install", "--target", LIB, "--upgrade", "--only-binary=:all:", "--python-version",
                    "3.12", "--implementation", "cp", "--platform", "manylinux_2_28_x86_64", "--platform",
                    "manylinux_2_27_x86_64", "--platform", "manylinux2014_x86_64", "pillow", "imageio-ffmpeg"], check=True)


def ffmpeg():
    d = os.path.join(LIB, "imageio_ffmpeg", "binaries")
    return linux(os.path.join(d, next(n for n in os.listdir(d) if n.startswith("ffmpeg"))))


def pictures(part, share=()):
    log = open(os.path.join(OUT, f"{part}-{share[0][0] if share else 'end'}.log"), "w", encoding="utf-8")
    return subprocess.Popen([sys.executable, "realistic.py", part + ".txt", CUBES, "--half", *share], cwd=HERE, stdout=log,
                            stderr=subprocess.STDOUT, env={**os.environ, "CUBE_GPU": "1", "PYTHONUTF8": "1"})


def make(part):
    done = os.path.join(OUT, part + "-real.mp4")
    if os.path.exists(done):
        return say(part, "is there already")
    start = time.time()
    if "--join" in sys.argv:
        n = subprocess.run([sys.executable, "realistic.py", part + ".txt", CUBES, "--half", "--count"], cwd=HERE, capture_output=True,
                           text=True, env={**os.environ, "PYTHONUTF8": "1"})
        say(part, n.stdout.strip() or n.stderr[-300:])
        if " 0 missing" not in n.stdout:
            sys.exit(f"{part}: stopped, nothing was drawn")
    say(part, "drawing")
    for p in [pictures(part, (f"{i}/{RUNS}",)) for i in range(RUNS)]:
        p.wait()
    if pictures(part).wait():              # what a run that stopped left over
        return say(part, "FAILED: the pictures, see", part + "-end.log")
    say(part, f"pictures ready after {(time.time() - start) / 60:.0f} min; putting the video together")
    log = os.path.join(OUT, part + "-make.log")
    here = os.path.join(HERE, part + "-real.mp4")
    with open(log, "w", encoding="utf-8") as f:
        bad = subprocess.run(["wsl", "-d", "Ubuntu-24.04", "--cd", HERE, "-e", "env", "PYTHONPATH=" + linux(LIB), "PYTHONUTF8=1",
                              "PYTHONDONTWRITEBYTECODE=1", "FFMPEG=" + ffmpeg(), "python3", "make.py", part + ".txt", "--real",
                              linux(CUBES), "--half", "--old-sound"], stdout=f, stderr=subprocess.STDOUT).returncode
    if bad:
        return say(part, "FAILED: the video, see", log)
    shutil.copy(here, done + ".tmp")
    os.replace(done + ".tmp", done)
    say(part, f"READY after {(time.time() - start) / 60:.0f} min, {os.path.getsize(done) / 1e6:.0f} MB")


if __name__ == "__main__":
    os.makedirs(CUBES, exist_ok=True)
    if "--setup" in sys.argv:
        setup()
    else:
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)     # stay awake until this program ends
        for name in [a for a in sys.argv[2:] if a != "--join"]:
            make(name)
        say("all done")
