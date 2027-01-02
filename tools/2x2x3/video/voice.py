"""The voices of all 2x2x3 videos, English and Hebrew: Google's Umbriel reads the scripts' sentences and hebrew.txt.

    python3 voice.py --words                              # what each voice is given, and how many characters; speaks nothing
    PAID_VOICE=2x2x3:CHARACTERS python3 voice.py          # speaks what isn't spoken yet, then writes sound/ (tools/paid_voice.py)
    python3 voice.py --full FOLDER                        # the Hebrew voices as they are called in Drive, the full video's too
    python3 voice.py --hear FOLDER                        # the English voices, each with its words: then, in FOLDER, for each part
                                                          # python3 .../tools/polaris-cube/video/listen.py part1-story.m4a (it turns them back into text)

How it speaks, which take it uses and what is in sound/: ../../skewb/video/voice.py, which does the work. Here is only what the voices are
given: the letters of the moves, and the numbers, as words.
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys

import make as K                           # first: the Skewb's file then finds this make.py and this full.py, not its own

_spec = importlib.util.spec_from_file_location("voice_skewb", os.path.join(K.TOOLS, "skewb", "video", "voice.py"))
V = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(V)

ROW = re.compile(r"\b([UDEFR]2?) (?=[UDEFR]2?\b)")        # R2 D R2: a small rest between two moves
NUMBERS = [("2x2x3", "שתיים על שתיים על שלוש"), (r"שלב 1(?!\d)", "שלב ראשון"), (r"שלב 2(?!\d)", "שלב שני"), (r"שלב 3(?!\d)", "שלב שלישי")]
AFTER = [(r"(?<![A-Za-z])E(?![A-Za-z])", "אִי"), ("שפונה", "שפונֶה"), (r"(?<![א-ת])וי(?![א-ת])", "וִי")]    # what the 2x2's app doesn't have: it drops points that it doesn't know


def given(said):
    """{language: [what the voice gets]}: letters and numbers as words, in Hebrew a few vowel points, as in the app."""
    en, he = [], []
    for w in said:
        t = ROW.sub(r"\1, ", w.replace("|", " ")).replace("2x2x3", "two by two by three")
        t = re.sub(r"(?<=tep )[123]", lambda m: ("one", "two", "three")[int(m[0]) - 1], t)
        en.append(re.sub(r"\b([UDEFRyz])2\b", lambda m: m[1].upper() + " two", re.sub(r"\by\b", "Y", t)))
        t = ROW.sub(r"\1, ", K.hebrew()[w].replace("|", " "))
        for a, b in NUMBERS:
            t = re.sub(a, b, t)
        he.append(t)
    js = "import(process.argv[1]).then(m => console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.spoken))))"
    app = "file://" + os.path.abspath(os.path.join(K.TOOLS, "..", "apps", "2x2", "src", "he.js"))
    he = json.loads(subprocess.run(["node", "-e", js, app, json.dumps(he)], capture_output=True, text=True, check=True).stdout)
    for a, b in AFTER:
        he = [re.sub(a, b, t) for t in he]
    bad = [t for t in he if re.search("[A-Za-z0-9]", t)] + [t for t in en if re.search("[0-9]", t)]
    if bad:
        sys.exit("a number or a letter that the voice would say wrongly: write it as a word\n" + "\n".join(bad))
    return {"en": en, "he": he}


def hear(folder):
    """For listen.py: each part's English voice, and beside it an .srt with the words as they are spoken."""
    import youtube as Y
    os.makedirs(folder, exist_ok=True)
    for part, _ in V.PARTS:
        length, _, said = Y.timed(part)
        words = [w for _, w in said]
        Y.srt(os.path.join(folder, part + ".srt"), said, length, dict(zip(words, given(words)["en"])).get)
        shutil.copyfile(os.path.join(SOUND, part + ".m4a"), os.path.join(folder, part + ".m4a"))


V.given = given
full, SOUND = V.full, V.SOUND

if __name__ == "__main__":
    if sys.argv[1:2] == ["--full"]:
        full(sys.argv[2])
    elif sys.argv[1:2] == ["--hear"]:
        hear(sys.argv[2])
    elif sys.argv[1:] == ["--words"]:
        words = given(V.sentences())
        print("\n".join(f"{a}\n  {b}" for a, b in zip(words["en"], words["he"])))
        print({k: sum(map(len, v)) for k, v in words.items()}, f"characters, each sentence {V.TAKES} times")
    else:
        V.main()
