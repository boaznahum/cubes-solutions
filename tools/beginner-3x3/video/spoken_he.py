"""What the Hebrew voice gets for the 3x3 videos: numbers as words, letters of moves in Hebrew, and a few pointed words.

    python3 spoken_he.py        # every Hebrew sentence of the new videos (PART-v2), and under it what the voice gets; nothing is spoken
                               # (voice_he.py first makes a few sentences shorter: SHORTER there)

he_all.sh gives this file to voice_he.py (--words). The pointed words and the letters are the 3x3 app's own (apps/beginner-3x3/src/he.js).
It stops at a number or a letter that is left, because the voice says those wrongly ("שלב 1" came out as "שלב אחת").
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
APP = "file://" + os.path.abspath(os.path.join(HERE, "..", "..", "..", "apps", "beginner-3x3", "src", "he.js"))
NUMBERS = [(r"שלב 1(?!\d)", "שלב אחד"),          # Boaz, 2026-12-27
           (r"שלב 2(?!\d)", "שלב שני"), (r"שלב 3(?!\d)", "שלב שלישי"), (r"שלב 4(?!\d)", "שלב רביעי"),
           (r"שלב 5(?!\d)", "שלב חמישי"), (r"שלב 6(?!\d)", "שלב שישי"), (r"3x3", "שלוש על שלוש"), (r"עם 2(?!\d)", "עם שתיים")]


def spoken(texts):
    out = []
    for t in texts:
        t = re.sub("[\u200e\u200f\u202a-\u202e\u2066-\u2069]", "", t).replace("\n", " ").replace("|", " ")
        for a, b in NUMBERS:
            t = re.sub(a, b, t)
        out.append(re.sub(r"(?<![א-ת])(וה|[והבלכמש])-(?=[א-תA-Za-z])", r"\1", t))       # "ה-L" is said as one word
    js = "import(process.argv[1]).then(m => console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.spoken))))"
    out = json.loads(subprocess.run(["node", "-e", js, APP, json.dumps(out)], capture_output=True, text=True, check=True).stdout)
    for a, b in (("הם עֲשו", "הם עָשו"), ("והצהוב עולָה", "והצהוב עולֶה")):                      # "they did", not "do!"; yellow is a he
        out = [t.replace(a, b) for t in out]
    bad = [t for t in out if re.search("[A-Za-z0-9]", t)]
    if bad:
        sys.exit("a number or a letter that the voice would say wrongly: write it as a word\n" + "\n".join(bad))
    return out


if __name__ == "__main__":
    import full
    sys.path.insert(0, os.path.join(HERE, "..", ".."))
    from srt_to_ytt import cues
    for part, _ in full.PARTS:
        lines = [text for _, _, text in cues(os.path.join(HERE, "youtube", part + "-real.he.srt"))]
        print("==", part)
        for line, said in zip(lines, spoken(lines)):
            print(re.sub("[\u202a-\u202e]", "", line).replace("\n", " "), "\n  ->", said)
