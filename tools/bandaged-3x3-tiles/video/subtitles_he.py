"""The Hebrew subtitles for YouTube, aligned to the right (.ytt): the English ones of youtube/, each sentence in the Hebrew of hebrew.txt.

    python3 subtitles_he.py                # youtube/"..., Hebrew subtitles.ytt", one beside each "..., English subtitles.srt"

Same times as the English. It stops if a sentence has no Hebrew.
"""
import glob
import os
import sys
import tempfile

import subtitles as S

sys.path.insert(0, os.path.join(S.K.HERE, "..", ".."))
import srt_to_ytt as Y                                                                              # noqa: E402


def main():
    he = S.hebrew()
    for path in sorted(glob.glob(os.path.join(S.K.HERE, "youtube", "*, English subtitles.srt"))):
        said = [(a, b, w.replace("\n", "|")) for a, b, w in Y.cues(path)]
        missing = [w for *_, w in said if w not in he]
        if missing:
            sys.exit(f"hebrew.txt has no line for ({path}):\n" + "\n".join(missing))
        with tempfile.TemporaryDirectory() as d:
            srt = os.path.join(d, "he.srt")
            with open(srt, "w", encoding="utf-8") as f:
                for i, (a, b, w) in enumerate(said):
                    # the marks round each line keep it right to left, with the full stop on the left
                    lines = ["\u202b" + x + "\u202c" for x in he[w].split("|")]
                    f.write(f"{i + 1}\n{S.stamp(a / 1000)} --> {S.stamp(b / 1000)}\n" + "\n".join(lines) + "\n\n")
            out = path.replace("English subtitles.srt", "Hebrew subtitles.ytt")
            print(Y.convert(srt, out), "subtitles,", os.path.basename(out))


if __name__ == "__main__":
    main()
