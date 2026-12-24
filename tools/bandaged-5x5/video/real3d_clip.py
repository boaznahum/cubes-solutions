"""A few seconds of realistic video: turns that end with the cube solved, drawn by real3d.py's Blender cube.

    python3 real3d_clip.py OUT.mp4 FRAMES_DIR "Fw' Uw' Rw'" 1280 24    # turns, picture width, samples (quality)

Every turn is checked on the model (none is blocked, and the end is solved). A frame that is already in FRAMES_DIR
is not drawn again, so a stopped run goes on where it was; use a new folder for other turns or another quality.
"""
import os
import subprocess
import sys

OUT, FRAMES, MOVES, WIDTH, SAMPLES = sys.argv[1:6]
sys.argv = ["real3d.py", os.devnull, "solved", "-", "0", WIDTH, SAMPLES]
import real3d as R  # noqa: E402

M, FPS, STEPS = R.M, 30, 20
os.makedirs(FRAMES, exist_ok=True)
state = M.run(M.invert(MOVES), check=True)
shown = []                                # (picture, how many frames it stays)


def picture(name, stay):
    path = os.path.join(FRAMES, name + ".png")
    if not os.path.exists(path):
        R.draw(path)
    shown.append((path, stay))


for k, mv in enumerate(MOVES.split()):
    turning, axis, full = R.scene(state, mv, 0, True)
    if k == 0:
        picture("000", 24)
    for i in range(1, STEPS + 1):
        t = i / STEPS
        turning.rotation_euler[axis] = full * t * t * (3 - 2 * t)
        picture(f"{k + 1}{i:02d}", 1 if i < STEPS else 5 if k < len(MOVES.split()) - 1 else 50)
    state = M.run(mv, state, check=True)
assert all(M.colour_at(state, i) == M.colour_at(M.SOLVED, i) for i in range(M.NS)), "the end is not solved"

listing = os.path.join(FRAMES, "list.txt")
with open(listing, "w") as f:
    for path, stay in shown:
        f.write(f"file '{os.path.abspath(path)}'\n" * stay)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", str(FPS), "-f", "concat", "-safe", "0", "-i", listing,
                "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-crf", "16", "-movflags", "+faststart", OUT],
               check=True)
print(OUT, f"{sum(n for _, n in shown) / FPS:.1f} s")
