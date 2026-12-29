"""A short sample of a finished film with the logo on it, for Boaz to look at (2026-12-29, #216). The film itself isn't changed.

    python3 logo_sample.py FILM.mp4 OUT.mp4 [SECONDS]        # from the beginning; 12.2 s of part 1: the first two sentences

Size and place are those of tools/logo_on.py, for a film 1920 x 1080. The sound is the film's own, nothing is spoken again.
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image

TOOLS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, TOOLS)
import logo_on  # noqa: E402

LOGO = os.path.join(TOOLS, "..", "guides", "assets", "logo", "logo-round.png")     # the one that Boaz confirmed

film, out = sys.argv[1:3]
seconds = sys.argv[3] if len(sys.argv) > 3 else "12.2"
x, y, size = (round(v * 1920 / 1280) for v in logo_on.ON_VIDEO)
with tempfile.TemporaryDirectory() as d:
    logo = os.path.join(d, "logo.png")
    Image.open(LOGO).convert("RGBA").resize((size, size), Image.LANCZOS).save(logo)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", film, "-i", logo, "-t", seconds, "-filter_complex",
                    f"[0:v][1:v]overlay={x}:{y}:format=auto,format=yuv420p[v]", "-map", "[v]", "-map", "0:a",
                    "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-c:a", "copy", "-movflags", "+faststart", out], check=True)
