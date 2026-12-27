"""The clip of the full corner turn: the solved Polaris, all 8 corners twist half a click, then "Right down" (URF').

    python3 clip.py OUT.mp4 FRAMES_DIR 480 16              # picture width (the height is 9/16 of it), samples
    python3 clip.py OUT.mp4 FRAMES_DIR 480 16 --stills     # only 7 single pictures: start, twist, the turn, the end
    CUBE_GPU=1 python3 clip.py ...                         # with the NVIDIA card

Same hold and move as tools/polaris-cube/review/15-right-down.jpg: yellow star in front, orange on top. The camera
stands still. A frame that is in FRAMES_DIR already is not drawn again, so a stopped run goes on where it was: take a
new folder for another size or quality. The puzzle, its colours and its light come from ../real3d.py, the same for the guide, the app and the videos.
"""
import os
import subprocess
import sys
import tempfile
import time

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import real3d as P  # noqa: E402

FPS = 30
PARTS = [("rest", 0.8), ("twist", 1.6), ("rest", 0.6), ("turn", 2.8), ("rest", 1.2)]      # seconds
CORNERS = ["".join(c) for c in ((u, r, f) for u in "UD" for r in "RL" for f in "FB")]
VIEW = (20, 22)                            # real3d.py's yaw and pitch: the front, the right and the top are seen
WIDE = 6.6                                 # what the picture shows from left to right (the edge is 2): a corner swings out to 1.73


SHIFT = 0.023                              # the camera a little up: as much room above the puzzle as below it, over the clip
FRONT = 1.0                                # real3d.py has light enough since 2026-12-27: nothing extra on the front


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


def split_skirts():
    """real3d.py's skirts (hidden below the star plates) belong to their corner. In a turn the cut goes between a corner
    and a leaf, and the skirt under that leaf would stay on the wrong side and pass through other pieces. So each skirt
    is cut at the planes of its corner's leaves, and the part beyond a plane goes with that leaf. Call it after build()."""
    import bmesh
    import numpy as np
    for p in P.CORNERS:
        home = P.build.pieces[("corner", p)]
        for o in list(home.children):
            for f in P.faces_of(p):
                g = P.rot(p, f)
                t = next(h for h in P.faces_of(p) if h not in (f, g))
                n = P.to_blender(np.array(t, float) - 0.2 * (np.array(f, float) + np.array(g, float)))
                halves = []
                for beyond in (True, False):
                    bm = bmesh.new()
                    bm.from_mesh(o.data)
                    bmesh.ops.triangulate(bm, faces=bm.faces)
                    cut = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-7, plane_co=(0, 0, 0),
                                                 plane_no=n, clear_outer=beyond, clear_inner=not beyond)["geom_cut"]
                    bmesh.ops.holes_fill(bm, edges=[e for e in cut if isinstance(e, bmesh.types.BMEdge) and e.is_boundary])
                    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
                    halves.append(bm)
                under, rest = halves
                if len(under.faces) and max(abs(v.co @ v.co.__class__(n)) for v in under.verts) > 1e-4:
                    mesh = o.data.copy()
                    under.to_mesh(mesh)
                    new = bpy.data.objects.new(f"{o.name}-under-{P.FACE[f]}", mesh)
                    bpy.context.collection.objects.link(new)
                    new.parent = P.build.pieces[("leaf", p, f)]
                    rest.to_mesh(o.data)
                    if not len(rest.faces):
                        bpy.data.objects.remove(o)
                        break
                under.free(), rest.free()


def scene(width, samples):
    """Builds the puzzle once. real3d.py's own render() sets the camera and the light, with one tiny picture."""
    P.build()
    split_skirts()
    P.pose(twist=0)
    with tempfile.TemporaryDirectory() as d:
        P.render(os.path.join(d, "x.png"), yaw=VIEW[0], pitch=VIEW[1], px=16, samples=1, scale=WIDE)
    sc = bpy.context.scene
    sc.camera.data.shift_y = SHIFT
    bpy.data.objects["F"].data.energy *= FRONT
    sc.cycles.samples = samples
    if os.environ.get("CUBE_GPU") == "1" and not P.graphics_card(sc):
        sys.exit("no NVIDIA card that Blender can use")
    sc.render.resolution_x, sc.render.resolution_y, sc.render.use_persistent_data = width, width * 9 // 16, True


def draw(path, twist, turn):
    P.pose(twist={c: twist for c in CORNERS}, turn=("URF", turn))
    bpy.context.scene.render.filepath = os.path.abspath(path)
    bpy.ops.render.render(write_still=True)


def main():
    out, frames, width, samples = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    os.makedirs(frames, exist_ok=True)
    P.check()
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
