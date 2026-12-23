"""How long Blender needs for one cube picture with some settings (to choose realistic.py's).

    python3 speed.py THREADS SAMPLES DENOISE(0/1) [pictures]
"""
import os
import sys
import tempfile
import time

import make as K
import realistic

threads, samples, denoise, n = [int(a) for a in (sys.argv[1:] + ["3"])[:4]]
R = realistic.blender()
key = K.cube_key(K.start("solve_step1"), "step2", "R'", 0.5, {(1, -1, 1), (1, -1, -1)})
part = realistic.scene(R, K, *key[:2])
import bpy  # noqa: E402

sc = bpy.context.scene
sc.render.threads, sc.cycles.samples, sc.cycles.use_denoising = threads, samples, bool(denoise)
for i in range(n):
    t = time.time()
    part(0.2 + 0.1 * i)
    realistic.draw(os.path.join(tempfile.gettempdir(), f"speed{os.getpid()}.png"))
    print(f"RESULT threads {threads}, samples {samples}, denoise {denoise}: {time.time() - t:.1f} s", flush=True)
os.remove(os.path.join(tempfile.gettempdir(), f"speed{os.getpid()}.png"))
