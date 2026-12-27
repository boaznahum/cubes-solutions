"""One picture of the corner-turn clip, drawn with real3d.py as it is now, with the clip's camera (the video
session's clip.py: yaw 20, pitch 22, width 6.6, 16:9, camera a little up). Used to look at a flaw in one frame and
to compare real3d.py before and after a change, side by side.

    python3 real3d_clip_still.py OUT.png SECONDS [WIDTH] [SAMPLES]      # e.g. 3.5 1920 32
    python3 real3d_clip_still.py --sheet OUT.jpg A.png B.png X0 Y0 X1 Y1   # A and B side by side, and the box
                                                                           # X0..Y1 of both, 4 times bigger

The times follow clip.py: rest 0.8, twist 1.6, rest 0.6, turn 2.8, rest 1.2 seconds, 30 pictures a second.
"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

PARTS = [("rest", 0.8), ("twist", 1.6), ("rest", 0.6), ("turn", 2.8), ("rest", 1.2)]
FPS, VIEW, WIDE, SHIFT = 30, (20, 22), 6.6, 0.023


def smooth(t):
    return t * t * t * (t * (6 * t - 15) + 10)


def at(seconds):
    """(twist of all corners, turn of the Right corner) at that time, as clip.py's timeline()."""
    twist = turn = 0.0
    frame, k = round(seconds * FPS), 0
    for what, length in PARTS:
        n = round(length * FPS)
        for i in range(1, n + 1):
            if what == "twist":
                twist = 60 * smooth(i / n)
            if what == "turn":
                turn = 120 * smooth(i / n)
            k += 1
            if k == frame:
                return (60 if what == "turn" else twist), turn
    return 60, 120


def still(out, seconds, width=1920, samples=32):
    import bpy
    import real3d as P
    P.build()
    P.pose(twist=0)
    with tempfile.TemporaryDirectory() as d:
        P.render(os.path.join(d, "x.png"), yaw=VIEW[0], pitch=VIEW[1], px=16, samples=1, scale=WIDE)
    sc = bpy.context.scene
    sc.camera.data.shift_y = SHIFT
    sc.cycles.samples = samples
    sc.render.resolution_x, sc.render.resolution_y = width, width * 9 // 16
    twist, turn = at(seconds)
    P.pose(twist={c: twist for c in ("URF", "URB", "ULF", "ULB", "DRF", "DRB", "DLF", "DLB")}, turn=("URF", turn))
    sc.render.filepath = os.path.abspath(out)
    bpy.ops.render.render(write_still=True)
    print(out, f"twist {twist:.1f}, turn {turn:.1f}")


def sheet(out, a, b, box):
    from PIL import Image
    ims = []
    for p in (a, b):
        im = Image.open(p).convert("RGBA")
        bg = Image.new("RGBA", im.size, (244, 243, 240, 255))
        bg.alpha_composite(im)
        ims.append(bg.convert("RGB"))
    w, h = ims[0].size
    half = [im.resize((w // 2, h // 2)) for im in ims]
    x0, y0, x1, y1 = box
    zoom = [im.crop(box).resize(((x1 - x0) * 4, (y1 - y0) * 4), Image.NEAREST) for im in ims]
    zw, zh = zoom[0].size
    s = Image.new("RGB", (max(w, 2 * zw + 20), h // 2 + zh + 20), (255, 255, 255))
    s.paste(half[0], (0, 0))
    s.paste(half[1], (w // 2, 0))
    s.paste(zoom[0], (0, h // 2 + 20))
    s.paste(zoom[1], (zw + 20, h // 2 + 20))
    s.save(out, quality=90)


if __name__ == "__main__":
    if sys.argv[1] == "--sheet":
        sheet(sys.argv[2], sys.argv[3], sys.argv[4], tuple(int(v) for v in sys.argv[5:9]))
    else:
        still(sys.argv[1], float(sys.argv[2]), *(int(v) for v in sys.argv[3:5]))
