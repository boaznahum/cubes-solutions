"""Runs another session's script in Windows; only its calls of "ffmpeg" go to Ubuntu (Windows here has no ffmpeg, Ubuntu no numpy).

    NW/video-python/Scripts/python.exe run_with_ubuntu_ffmpeg.py SCRIPT.py ARGS...

Paths in the ffmpeg call must be relative: both sides then see the same folder. The script itself isn't changed.
"""
import os
import runpy
import subprocess
import sys

NW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "not-worktrees")
WHERE = os.path.join(NW, "video-output", "bandaged-5x5", "wsl-lib", "imageio_ffmpeg", "binaries")
name = next(n for n in os.listdir(WHERE) if n.startswith("ffmpeg-linux"))
path = os.path.abspath(os.path.join(WHERE, name)).replace("\\", "/")
UBUNTU = ["wsl.exe", "-d", "Ubuntu-24.04", "--", f"/mnt/{path[0].lower()}{path[2:]}"]


class Popen(subprocess.Popen):             # subprocess.run uses it too
    def __init__(self, args, *more, **named):
        if isinstance(args, (list, tuple)) and args[0] == "ffmpeg":
            args = UBUNTU + list(args[1:])
        super().__init__(args, *more, **named)


subprocess.Popen = Popen
sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
runpy.run_path(sys.argv[0], run_name="__main__")
