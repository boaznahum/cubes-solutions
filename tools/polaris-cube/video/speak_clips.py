"""The English voice of the clips of clips.py: speak.py with the sentences of clips-script.md.

    python3 speak_clips.py                                    # checks the sentences and prints them beside their moves; no sound, no cost
    python3 speak_clips.py CLIP SILENT.mp4 OUT.mp4 [CRF]      # as speak.py: the clip with the voice, and OUT.srt beside it

SAY: (cue of clips.story(), sentence); "" = nothing is said, but the clip goes on from there only when the sentence before is done.
The sentences are those of clips-script.md, word for word: check() stops if not.
"""
import os
import re
import sys

import clips as C
import speak as S

SAY = {
    "corner": [("start", "R: a turn of the full corner. Half of the puzzle goes round."),
               ("half", "First, twist every corner half a click."),
               ("1", "One click clockwise, round the Right corner."),
               ("end", "The front star went up to the top, the top star to the right, and the right star to the front.")],
    "stars": [("start", "The star moves, on a solved puzzle."), ("half", "Twist every corner half a click."),
              ("1", "R prime."), ("2", "L."), ("3", "R."), ("4", "L prime."), ("5", "y2: turn the whole puzzle half way round."),
              ("6", "The same again. R prime."), ("7", "L."), ("8", "R."), ("9", "L prime."), ("10", "y2."),
              ("end", "Three stars went one place further. The back star, white, is on top. The top star, orange, is in front. "
                      "The front star, yellow, is at the back."),
              ("close", ""),
              ("closed", "The left, right and bottom stars are in place, and so are all the corners.")],
    "elevator": [("start", "The elevator takes a leaf from one corner to another."),
                 ("source", "The source corner is l, top front left. The target corner is d, bottom front right. "
                            "The leaf in pink belongs in the place in cyan."),
                 ("1", "B: the right star comes up to the source, with the place in its gap."),
                 ("2", "l prime: the twist puts the leaf into that gap."),
                 ("3", "B prime: the star goes home, and the leaf rides down to the target."),
                 ("end", "The leaf is home."),
                 ("close", "Twist the corners back, and here the puzzle is solved.")],
}


def script():
    """{clip: all that its voice says}, from the tables of clips-script.md."""
    text = open(os.path.join(S.HERE, "clips-script.md"), encoding="utf-8").read()
    parts = re.split(r"^## \d\. .*$", text, flags=re.M)[1:]
    return {clip: " ".join(row.split("|")[2].strip() for row in part.splitlines() if row.startswith("|") and not row.startswith(("|--", "| Seen")))
            for clip, part in zip(("corner", "stars", "elevator"), parts, strict=True)}


def check(clip):
    """The line of the clip, a frame each, as speak.py wants it."""
    assert " ".join(s for _, s in SAY[clip] if s) == script()[clip], (clip, "not the words of clips-script.md")
    return [(frame, "") for frame in C.story(clip)[1]]


S.SAY = {clip: [(C.story(clip)[2][cue] / S.M.FPS, s) for cue, s in said] for clip, said in SAY.items()}
S.check = check
assert C.FPS == S.M.FPS

if __name__ == "__main__":
    for name in SAY:
        check(name)
    if len(sys.argv) in (4, 5):
        S.make(*sys.argv[1:4], crf=int((sys.argv + [13])[4]))
    else:
        for name in SAY:
            print(f"{name}: ok, {sum(len(s) for _, s in SAY[name])} characters")
            for (cue, _), (t, s) in zip(SAY[name], S.SAY[name]):
                print(f"  {t:5.1f} s  {cue:7}{s}")
