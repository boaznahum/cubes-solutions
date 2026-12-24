"""Writes full-PART.txt: the parts of the full video that still have the old voice (af_heart), with the voice of new videos.

    python3 full_parts.py           # after a change of any part, then voice_lengths.py

The separate videos made before 2026-12-24 keep their voice, so their own scripts stay as they are; the full video made after
that has Umbriel from start to end. Only the voice line differs. Step 2 has the new voice already: its short form for the full
video is part3-step2-short.txt (step2_short.py). youtube.py and join_check.py take the scripts that stand here.
"""
import glob
import os

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    for script in sorted(glob.glob(os.path.join(HERE, "part[1-9]-*.txt"))):
        text, name = open(script, encoding="utf-8").read(), os.path.basename(script)
        if "\nvoice af_heart\n" in "\n" + text:
            text = f"# Written by full_parts.py from {name}, for the full video. Don't edit it here.\n" + text.replace("voice af_heart\n", "voice Umbriel\n", 1)
            open(os.path.join(HERE, "full-" + name), "w", encoding="utf-8").write(text)
            print("full-" + name)
