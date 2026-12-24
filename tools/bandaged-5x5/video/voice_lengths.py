"""Writes voice_lengths.json: how many seconds the voice needs for every sentence of all the parts.

    python3 voice_lengths.py        # needs what voice.py needs; run it again when a script's words change

With it, make.py --old-sound makes a video with exactly the same timing on a computer that doesn't have the voice.
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import voice  # noqa: E402

found = {}
for script in sorted(glob.glob(os.path.join(HERE, "part[1-9]-*.txt")) + glob.glob(os.path.join(HERE, "sample-*.txt"))
                     + glob.glob(os.path.join(HERE, "step2-advanced-*.txt")) + glob.glob(os.path.join(HERE, "full-*.txt"))):
    speaker = None
    for line in open(script, encoding="utf-8"):
        cmd, _, arg = line.strip().partition(" ")
        if cmd == "voice":
            speaker = arg
        elif cmd == "text" and speaker:
            found[f"{speaker}|{arg}"] = voice.speak(arg, speaker)[1]
json.dump(found, open(os.path.join(HERE, "voice_lengths.json"), "w", encoding="utf-8"), indent=0, ensure_ascii=False)
print(len(found), "sentences")
