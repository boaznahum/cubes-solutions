"""hebrew.txt as a table, and the time stamps of a subtitle file: for voice_he.py, subtitles_he.py and youtube.py."""
import os

import make as K


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def hebrew():
    """{English sentence as in the scripts: its Hebrew}"""
    lines = [x for x in open(os.path.join(K.HERE, "hebrew.txt"), encoding="utf-8").read().splitlines() if x and x[0] != "#"]
    return dict(zip(lines[::2], lines[1::2]))
