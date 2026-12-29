"""A short sample of a finished film with the logo on it, for Boaz to look at (2026-12-29, #216). The film itself isn't changed.

    python3 logo_sample.py FILM.mp4 OUT.mp4 [START [SECONDS [SIZE]]]
        # part 1, 0 12.2: the first two sentences. Part 3, 221.1 14: the busiest place, the sides float past the logo
        # START "all": the whole film, its sound copied as it is; a little smaller, for Drive takes at most 7.5 MB. Then logo_check.py
        # SIZE of 1280 px; without it that of tools/logo_on.py. Whether it hides something: logo_room.py

The place is that of tools/logo_on.py, for a film 1920 x 1080. The sound is the film's own, nothing is spoken again.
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
start, seconds, big = (sys.argv[3:6] + ["0", "12.2", logo_on.ON_VIDEO[2]][len(sys.argv[3:6]):])
whole = start == "all"
cut = [] if whole else ["-t", seconds]
sound = ["-c:a", "copy"] if whole else ["-c:a", "aac", "-b:a", "128k"]
x, y, size = (round(float(v) * 1920 / 1280) for v in (*logo_on.ON_VIDEO[:2], big))
with tempfile.TemporaryDirectory() as d:
    logo = os.path.join(d, "logo.png")
    Image.open(LOGO).convert("RGBA").resize((size, size), Image.LANCZOS).save(logo)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *([] if whole else ["-ss", start]), "-i", film, "-i", logo, *cut, "-filter_complex",
                    f"[0:v][1:v]overlay={x}:{y}:format=auto,format=yuv420p[v]", "-map", "[v]", "-map", "0:a",
                    "-c:v", "libx264", "-crf", "21" if whole else "16", "-preset", "medium", *sound, "-movflags", "+faststart", out], check=True)
