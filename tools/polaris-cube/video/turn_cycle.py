"""A clip for Boaz to judge: the turn of the Right corner, three times, a full cycle of 360 degrees, slowly.

The solved Polaris, all 8 corners twist half a click, the Right corner (top right in front) turns clockwise three
times with a rest after each, the corners twist back. In the trial look of ../look_trial.py; real3d.py is not changed.

    python3 turn_cycle.py OUT.mp4 FRAMES_DIR 1280 32 [YAW PITCH]      # picture width (the height is 9/16), samples
    python3 turn_cycle.py x FRAMES_DIR 480 8 28 24 --stills           # only 5 single pictures
    python3 turn_cycle.py OUT.mp4 FRAMES_DIR 1280 32 -25 22 --corner=ULF   # another corner turns: ULF is the Left corner
    CUBE_GPU=1 python3 turn_cycle.py ...                              # with the NVIDIA card

YAW and PITCH: the point of view, 28 24 if not given. The camera stands still. A frame that is in FRAMES_DIR already
is not drawn again: take a new folder for another size, quality or point of view.
"""
import os
import subprocess
import sys
import tempfile
import time

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import look_trial as L  # noqa: E402

FPS = 30
TURN = 4.0                                 # seconds for one turn of 120 degrees: slowly
PARTS = [("rest", 1.0), ("twist", 2.0), ("rest", 0.6)] + [("turn", TURN), ("rest", 1.0)] * 3 + [("back", 2.0), ("rest", 1.2)]
WIDE = 6.6                                 # what the picture shows from left to right (the edge is 2)
SHIFT = 0.023


def smooth(t):
    return t * t * t * (t * (6 * t - 15) + 10)


def timeline():
    """[(twist of all corners, turn of the Right corner)] in degrees, one for each frame."""
    twist = turn = done = 0.0
    out = []
    for what, seconds in PARTS:
        n = round(seconds * FPS)
        for i in range(1, n + 1):
            if what == "twist":
                twist = 60 * smooth(i / n)
            if what == "back":
                twist = 60 - 60 * smooth(i / n)
            if what == "turn":
                turn = done + 120 * smooth(i / n)
            out.append((twist, turn))
        done = turn
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out, frames, width, samples = args[0], args[1], int(args[2]), int(args[3])
    yaw, pitch = (float(args[4]), float(args[5])) if len(args) > 5 else (28.0, 24.0)
    turning = next((a.split("=")[1] for a in sys.argv if a.startswith("--corner=")), "URF")
    os.makedirs(frames, exist_ok=True)
    v = dict(L.NEW)
    R = L.setup(v)
    R.build(R.START)
    L.lips(R, v)
    L.stems(R, v)
    corners = [R.cname(c) for c in R.CORNERS]

    def draw(path, twist, turn):
        R.pose(twist={c: twist for c in corners}, turn=(turning, -turn % 360 if turn % 360 else 0))
        L.lips(R, dict(v, LIP=0))                              # pose() shows the dark plates again
        bpy.context.scene.render.filepath = os.path.abspath(path)
        bpy.ops.render.render(write_still=True)

    R.pose(twist=0)
    with tempfile.TemporaryDirectory() as d:                   # real3d's own render() sets the camera and the light
        R.render(os.path.join(d, "x.png"), front="F", top="U", yaw=yaw, pitch=pitch, px=16, samples=1, scale=WIDE)
    sc = bpy.context.scene
    sc.camera.data.shift_y = SHIFT
    sc.cycles.samples = samples
    if os.environ.get("CUBE_GPU") == "1" and not R.graphics_card(sc):
        sys.exit("no NVIDIA card that Blender can use")
    sc.render.resolution_x, sc.render.resolution_y, sc.render.use_persistent_data = width, width * 9 // 16, True
    if "--stills" in sys.argv:
        for name, twist, turn in (("1-solved", 0, 0), ("2-turning-position", 60, 0), ("3-turn-60", 60, 60),
                                  ("4-turn-120", 60, 120), ("5-turn-300", 60, 300)):
            draw(os.path.join(frames, name + ".png"), twist, turn)
        return
    line, start, drawn, names = timeline(), time.time(), 0, []
    for twist, turn in line:
        name = f"{twist:08.4f}-{turn:08.4f}.png"
        names.append(name)
        path = os.path.join(frames, name)
        if not os.path.exists(path):
            draw(path, twist, turn)
            drawn += 1
            print(f"{len(names)}/{len(line)}, {(time.time() - start) / drawn:.1f} s a picture", flush=True)
    listing = os.path.join(frames, "list.txt")
    with open(listing, "w") as f:
        f.writelines(f"file '{os.path.abspath(os.path.join(frames, n))}'\n" for n in names)
    size = f"{width}x{width * 9 // 16}"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=0xF4F3F0:s={size}:r={FPS}",
                    "-r", str(FPS), "-f", "concat", "-safe", "0", "-i", listing, "-filter_complex",
                    "[0][1]overlay=shortest=1,format=yuv420p", "-frames:v", str(len(names)), "-c:v", "libx264", "-crf", "15",
                    "-movflags", "+faststart", out], check=True)
    print(out, f"{len(names) / FPS:.1f} s")


if __name__ == "__main__":
    main()
