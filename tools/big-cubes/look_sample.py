"""The look of the big cubes beside Boaz's photos (#338): the photo, and the drawn 4x4 from the same place; then, as in the guide, a 4x4
with its three hidden faces, a 5x5 with a layer on its way, and a 6x6.

    python3 -I tools/redi-barrel/heic_to_jpg.py FOLDER              # the photos 5029 and 5030 from Drive, folder "4x4"; they stay out of git
    python3 -B tools/big-cubes/look_sample.py FOLDER OUT.png [SAMPLES]

The place of the camera is worked out from points of the photo (corners of the pieces, read off by eye in the small copy, 1125 x 1500)."""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "guides", "big-cubes")]
import cube3d as C  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
from model import Cube  # noqa: E402

FOLDER, OUT = sys.argv[1:3]
SAMPLES = int(sys.argv[3]) if len(sys.argv) > 3 else 32
U, R, F = (0, 1, 0), (1, 0, 0), (0, 0, 1)
# photo: (colours of the sides U R F in this hold, {point of the cube: pixel})
PHOTOS = {
    "5029": (("red", "blue", "yellow"), {
        (2, 2, 2): (633, 668), (2, 2, -2): (890, 162), (-2, 2, 2): (2, 733), (2, -2, 2): (960, 1240), (-2, -2, 2): (355, 1217), (-2, 2, -2): (316, 297),
        (1, 2, 2): (446, 687), (0, 2, 2): (275, 706), (-1, 2, 2): (120, 722), (2, 2, 1): (712, 517), (2, 2, 0): (783, 385), (2, 2, -1): (848, 264), (2, 1, 2): (718, 825), (2, -1, 2): (890, 1117)}),
    "5030": (("green", "white", "red"), {
        (2, 2, 2): (668, 740), (2, 2, -2): (410, 247), (-2, 2, 2): (258, 1290), (-2, 2, -2): (82, 750), (-2, -2, 2): (805, 1312),
        (1, 2, 2): (555, 893), (0, 2, 2): (450, 1035), (-1, 2, 2): (348, 1170), (2, 2, 1): (600, 595), (2, 2, 0): (527, 465), (2, 2, -1): (462, 347), (2, 1, 2): (828, 778), (2, 0, 2): (975, 822), (2, -1, 2): (1106, 850)}),
}


def solve(points, w, h):
    """The camera's rotation (3), place (3) and focal length"""
    world, pix = np.array(list(points), float), np.array(list(points.values()), float)

    def shot(x):
        c = world @ Rotation.from_rotvec(x[:3]).as_matrix().T + x[3:6]
        return np.stack([w / 2 + x[6] * 1000 * c[:, 0] / -c[:, 2], h / 2 - x[6] * 1000 * c[:, 1] / -c[:, 2]], 1)

    best = None
    for roll in range(0, 360, 45):
        start = (Rotation.from_euler("z", roll, degrees=True) * Rotation.from_euler("yx", [-45, 35], degrees=True)).as_rotvec()
        r = least_squares(lambda x: np.append((shot(x) - pix).ravel(), (x[6] - 1.3) * 3), [*start, 0, 0, -9, 1.3])
        if r.x[5] < -3 and (best is None or r.cost < best.cost):
            best = r
    print("  off by", np.abs(shot(best.x) - pix).mean().round(1), "pixels, focal", best.x[6].round(2))
    return best.x


def beside(name):
    (up, right, front), points = PHOTOS[name]
    photo = Image.open(os.path.join(FOLDER, name + "s.jpg")).convert("RGB")
    w, h = photo.size
    x = solve(points, w, h)
    sc = C.scene(SAMPLES)
    ways = {U: up, R: right, F: front}
    C.cube(4, {p: {n: ways.get(n, "orange") for n in c} for p, c in C.pieces(Cube(4)).items()})
    rot = Matrix(Rotation.from_rotvec(x[:3]).as_matrix().tolist())
    m = (C.B.TURN @ rot.transposed()).to_4x4()
    m.translation = C.B.TURN @ rot.transposed() @ -Vector(x[3:6])
    cam = C.B.camera(sc, w, h)
    cam.matrix_world = m
    cam.data.sensor_fit, cam.data.sensor_width, cam.data.lens = "HORIZONTAL", 36, x[6] * 1000 * 36 / w
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.75
    C.B.light(C.B.TURN @ rot.transposed() @ Vector((-6, 12, 18)), 1900, 10)
    img = C.B.render(sc)
    back = Image.new("RGBA", photo.size, "#d9d7d3")
    back.alpha_composite(img)
    return photo, back.convert("RGB")


def in_guide(n, turns=(), moves="", shadows=()):
    sc = C.scene(SAMPLES)
    pieces = C.pieces(Cube(n).play(moves))
    C.cube(n, pieces, turns)
    for way in shadows:
        C.plate(n, {p: c[way] for p, c in pieces.items() if way in c}, way, n * 1.15)
    C.B.guide_view(sc, n * (3.3 if shadows else 1.75), 750, 750)
    back = Image.new("RGBA", (750, 750), "white")
    back.alpha_composite(C.B.rim(C.B.render(sc)))
    return back.convert("RGB")


PARTS = {**{name: lambda name=name: beside(name) for name in PHOTOS}, "4x4": lambda: [in_guide(4, (), "l' F r F' l F r' F'", ((0, -1, 0), (-1, 0, 0), (0, 0, -1)))], "5x5": lambda: [in_guide(5, [(R, 2, -35)])],
         "6x6": lambda: [in_guide(6, (), "l' F r F' l F r' F'")]}

if __name__ == "__main__":
    if len(sys.argv) > 4:                                       # one part, in a process of its own
        for k, i in enumerate(PARTS[sys.argv[4]]()): i.save(f"{OUT}.{sys.argv[4]}.{k}.png")
        sys.exit()
    with ThreadPoolExecutor(2) as pool:                         # two at a time: Blender itself uses several processors
        list(pool.map(lambda name: subprocess.run([sys.executable, "-B", __file__, FOLDER, OUT, str(SAMPLES), name], check=True, stdout=subprocess.DEVNULL), PARTS))
    sheet = Image.new("RGB", (2250, 1500), "white")
    take = lambda name, k=0: Image.open(f"{OUT}.{name}.{k}.png")
    for k, i in enumerate([take(name, j) for name in PHOTOS for j in (0, 1)]): sheet.paste(i.resize((562, 750)), (k * 562, 0))
    for k, name in enumerate(("4x4", "5x5", "6x6")): sheet.paste(take(name), (k * 750, 750))
    sheet.save(OUT)
    for name in PARTS:
        for k in (0, 1):
            if os.path.exists(f"{OUT}.{name}.{k}.png"): os.remove(f"{OUT}.{name}.{k}.png")
