#!/usr/bin/env python3
"""Stands in for ffprobe, which isn't on Boaz's computer: gives what tools/*/video/full.py asks for, read with ffmpeg. For Ubuntu (WSL2).

    FFMPEG=.../ffmpeg-linux... FFPROBE=.../ffprobe_from_ffmpeg.py python3 full.py

Only for "-show_streams -of json FILE", and only these facts: names, size, pictures a second, time base, sound; the length of the pictures is
counted (number of pictures / pictures a second), not read from the header.
"""
import json
import os
import re
import subprocess
import sys

FFMPEG, path = os.environ["FFMPEG"], sys.argv[-1]


def run(*words):
    return subprocess.run([FFMPEG, "-nostdin", "-hide_banner", "-i", path, *words], capture_output=True, text=True, stdin=subprocess.DEVNULL).stderr


head = run()
v = re.search(r"Stream #0:\d.*?: Video: (\w+) \((.+?)\).*?, (yuv\w+)\b.*?, (\d+)x(\d+)\b.*?, ([\d.]+) fps,.*?, ([\d.]+k?) tbn", head)
a = re.search(r"Stream #0:\d.*?: Audio: (\w+)\b.*?, (\d+) Hz, (\w+)", head)
if not v or not a:
    sys.exit("no picture or no sound found in " + path + "\n" + head[-800:])
if "." in v[6] or not v[7].isdigit():
    sys.exit(f"only whole numbers of pictures a second: {v[6]} fps, {v[7]} tbn")
frames = int(re.findall(r"frame=\s*(\d+)", run("-map", "0:v:0", "-c", "copy", "-f", "null", "-"))[-1])
print(json.dumps({"streams": [
    {"codec_type": "video", "codec_name": v[1], "profile": v[2], "pix_fmt": v[3], "width": int(v[4]), "height": int(v[5]),
     "r_frame_rate": v[6] + "/1", "time_base": "1/" + v[7], "duration": f"{frames / int(v[6]):.6f}"},
    {"codec_type": "audio", "codec_name": a[1], "sample_rate": a[2], "channels": {"mono": 1, "stereo": 2}[a[3]]}]}))
