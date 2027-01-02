"""The Hebrew voice of a script: the 2x2's voice_he.py, with the words and numbers of the Bicube.

    python3 voice_he.py --words                       # what the voice is given for every line of hebrew.txt; speaks nothing
    PAID_VOICE=... python3 voice_he.py part1-story [VIDEO.mp4 OUT.mp4]      # sound/part1-story.he.m4a; and the video with this voice

Each sentence is spoken twice and the shorter take is used; only one that is longer than make.py reckoned is spoken four times (each
take is paid for, and kept). First make.py SCRIPT --sound. PAID_VOICE: ../../paid_voice.py.
"""
import importlib.util
import os
import re
import sys

import make as K                           # first, so that the 2x2's file takes this cube's make and subtitles
import subtitles

spec = importlib.util.spec_from_file_location("voice_he_2x2", os.path.join(K.HERE, "..", "..", "2x2", "video", "voice_he.py"))
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)

ONES = dict(zip("123456789", "אחת שתיים שלוש ארבע חמש שש שבע שמונה תשע".split()))
V.NUMBERS = [(r"3x3", "שלוש על שלוש"), ("Bicube", "בייקיוב"),
             (r"([1-9])\.([1-9])", lambda m: f"{ONES[m[1]]} נקודה {ONES[m[2]]}"), (r"[1-9]", lambda m: ONES[m[0]])]
POINTED = {"עברו": "עִברו", "עקבו": "עִקבו", "חפשו": "חַפשו", "נסו": "נַסו"}      # two readings: do it, or they did it
plain, many = V.spoken, V.takes


def spoken(texts):
    return [re.sub(r"(?<![א-ת])(" + "|".join(POINTED) + r")(?![א-ת])", lambda m: POINTED[m[1]], t) for t in plain(texts)]


def takes(G, text, voice="Umbriel"):
    V.TAKES = 2
    out = many(G, text, voice)
    if out[0][1] > 0.3 + 0.085 * len(text):
        V.TAKES = 4
        out = many(G, text, voice)
    return out


V.spoken, V.takes = spoken, takes

if __name__ == "__main__":
    if sys.argv[1:] == ["--words"]:
        V.show()
    else:
        V.main(*sys.argv[1:])
