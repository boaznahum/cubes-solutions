"""The clip of the full corner turn: the solved Polaris, all 8 corners twist half a click, then "Right down" (URF').

    python3 clip.py OUT.mp4 FRAMES_DIR 480 16              # picture width (the height is 9/16 of it), samples
    python3 clip.py OUT.mp4 FRAMES_DIR 480 16 --stills     # only 7 single pictures: start, twist, the turn, the end
    CUBE_GPU=1 python3 clip.py ...                         # with the NVIDIA card

Same hold and move as tools/polaris-cube/review/15-right-down.jpg: yellow star in front, orange on top. The camera
stands still. A frame that is in FRAMES_DIR already is not drawn again, so a stopped run goes on where it was: take a
new folder for another size or quality. The puzzle comes from real3d.py, one folder up, if it is there; else standin.py.
"""
import math
import os
import subprocess
import sys
import time

import bpy
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..")]
if os.path.exists(os.path.join(HERE, "..", "real3d.py")) and "--standin" not in sys.argv:
    import real3d as P
else:
    import standin as P
import standin  # noqa: E402

FPS = 30
PARTS = [("rest", 0.8), ("twist", 1.6), ("rest", 0.6), ("turn", 2.8), ("rest", 1.2)]      # seconds
CORNERS = ["".join(c) for c in ((u, r, f) for u in "UD" for r in "RL" for f in "FB")]
VIEW = (-20, 22)                           # the eye: degrees to the right of the front, and above it
WIDE = 6.6                                 # what the picture shows from left to right (the edge is 2): a corner swings out to 1.73


def smooth(t):
    return t * t * t * (t * (6 * t - 15) + 10)


def timeline():
    """[(twist of all corners, turn of the right corner)] in degrees, one for each frame."""
    twist = turn = 0.0
    out = []
    for what, seconds in PARTS:
        n = round(seconds * FPS)
        for i in range(1, n + 1):
            if what == "twist":
                twist = 60 * smooth(i / n)
            if what == "turn":
                turn = 120 * smooth(i / n)
            out.append((60 if what == "turn" else twist, turn))
    return out


def light(at, power, size):
    from mathutils import Vector
    bpy.ops.object.light_add(type="AREA", location=at)
    o = bpy.context.object
    o.data.energy, o.data.size = power, size
    o.rotation_euler = (-Vector(at)).to_track_quat("-Z", "Y").to_euler()


def scene(width, samples):
    from mathutils import Matrix
    bpy.ops.wm.read_factory_settings(use_empty=True)
    P.build()
    yaw, up = map(math.radians, VIEW)
    eye = np.array([-math.sin(yaw) * math.cos(up), math.sin(up), math.cos(yaw) * math.cos(up)])
    right = np.cross((0, 1, 0), eye)
    right /= np.linalg.norm(right)
    b = [standin.to_blender(v) for v in (right, np.cross(eye, right), eye)]
    cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    bpy.context.collection.objects.link(cam)
    cam.matrix_world = Matrix.Translation([12 * x for x in b[2]]) @ Matrix(b).transposed().to_4x4()
    cam.data.type, cam.data.ortho_scale = "ORTHO", WIDE
    sc = bpy.context.scene
    sc.camera = cam
    light((0.5, -8, 1.5), 330, 6)          # square on to the front, the right and the top
    light((8, -1, 1), 300, 6)
    light((-1, -1.5, 8), 380, 6)
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.9, 0.93, 1, 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.45
    r = sc.render
    r.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", samples, True
    if os.environ.get("CUBE_GPU") == "1":
        sc.cycles.device = graphics_card()
    r.resolution_x, r.resolution_y = width, width * 9 // 16
    r.film_transparent, r.use_persistent_data = True, True
    sc.view_settings.view_transform = "Standard"
    r.image_settings.file_format, r.image_settings.color_mode = "PNG", "RGBA"


def graphics_card():
    """Switches Blender to the NVIDIA card (OptiX, else CUDA); stops when there is none."""
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for kind in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = kind
        except TypeError:                  # not in this build
            continue
        prefs.refresh_devices()
        found = [d for d in prefs.devices if d.type == kind]
        for d in prefs.devices:
            d.use = d.type == kind
        if found:
            return "GPU"
    sys.exit("no NVIDIA card that Blender can use")


def draw(path, twist, turn):
    P.pose(twist={c: twist for c in CORNERS}, turn=("URF", turn))
    bpy.context.scene.render.filepath = os.path.abspath(path)
    bpy.ops.render.render(write_still=True)


def main():
    out, frames, width, samples = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    os.makedirs(frames, exist_ok=True)
    print("the puzzle comes from", P.__file__, flush=True)
    standin.check()
    scene(width, samples)
    if "--stills" in sys.argv:
        for name, twist, turn in (("1-solved", 0, 0), ("2-twist-30", 30, 0), ("3-turning-position", 60, 0), ("4-turn-40", 60, 40),
                                  ("5-turn-60", 60, 60), ("6-turn-80", 60, 80), ("7-turn-120", 60, 120)):
            draw(os.path.join(frames, name + ".png"), twist, turn)
        return
    line, start, drawn = timeline(), time.time(), 0
    names = []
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
