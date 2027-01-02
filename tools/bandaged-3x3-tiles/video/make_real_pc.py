"""The Bicube's films with the realistic cube on a Windows computer with an NVIDIA card: the 2x2's make_real_pc.py, for this folder.

    set PYTHONUTF8=1
    python make_real_pc.py OUTDIR --setup                          # once: what the Ubuntu side needs, into OUTDIR\\wsl-lib
    python make_real_pc.py OUTDIR part1-story part2-step1 ...      # one film after the other: OUTDIR\\PART-real.mp4

How it works, and what it needs: tools/2x2/video/make_real_pc.py. Nothing is spoken: the voice is in sound/. Run it again after a stop.
On Linux: real_films.sh.
"""
import ctypes
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("make_real_pc_2x2", os.path.join(HERE, "..", "..", "2x2", "video", "make_real_pc.py"))
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)
V.HERE = HERE

if __name__ == "__main__":
    os.makedirs(V.CUBES, exist_ok=True)
    if "--setup" in sys.argv:
        V.setup()
    else:
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)     # stay awake until this program ends
        for name in sys.argv[2:]:
            V.make(name)
        V.say("all done")
