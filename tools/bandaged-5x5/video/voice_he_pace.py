"""Which new Hebrew clips are spoken much faster than usual? Writes them as FILE.m4a|words|seconds, the list for voice_he_near.py.

    python voice_he_pace.py USUAL-LOG.txt NEW-LOG.txt FAST.txt      # the logs are what apps/beginner-3x3/build/voice_he_clips.py prints

The usual length of a sentence comes from USUAL-LOG: so many seconds a letter, a pause (. , :) and a sentence. Pace 0.85: 15 % shorter than usual.
A clip is too fast below 0.855, or if it is that much faster than the same sentence with other colours, and below 0.93 too. Very short clips (up to 8 letters) are not judged.
"""
import re
import statistics
import sys

COLOUR = r"(לבנות|לבנה|לבנים|לבן|צהובות|צהובה|צהובים|צהוב|אדומות|אדומה|אדום|כתומות|כתומה|כתום|ירוקות|ירוקה|ירוק|כחולות|כחולה|כחול)"


def clips(path):
    rows = re.findall(r"^(\S+\.m4a) +([\d.]+) s, take \d+, peak +\d+(?:  <-- unusual)?  (.+)$", open(path, encoding="utf-8").read(), re.M)
    return [(name, float(secs), words.strip()) for name, secs, words in rows]


def parts(words):
    return [len(re.findall("[א-ת]", words)), len(re.findall(r"[.,:!?](?=\s)", words)), 1]


def fit(rows):
    """Least squares: seconds = a * letters + b * pauses + c."""
    x, y = [parts(w) for _, _, w in rows], [s for _, s, _ in rows]
    m = [[sum(r[i] * r[j] for r in x) for j in range(3)] + [sum(r[i] * v for r, v in zip(x, y))] for i in range(3)]
    for i in range(3):
        m[i] = [v / m[i][i] for v in m[i]]
        for j in range(3):
            if j != i:
                m[j] = [a - m[j][i] * b for a, b in zip(m[j], m[i])]
    return [r[3] for r in m]


usual, new = clips(sys.argv[1]), clips(sys.argv[2])
k = fit(usual)
rows = [(s / sum(a * b for a, b in zip(k, parts(w))), n, s, w) for n, s, w in new]
alike = {}
for p, _, _, w in rows:
    alike.setdefault(re.sub(COLOUR, "X", w), []).append(p)
fast = []
for p, n, s, w in sorted(rows):
    same = alike[re.sub(COLOUR, "X", w)]
    if parts(w)[0] > 8 and (p < .855 or (len(same) > 2 and p / statistics.median(same) < .855 and p < .93)):
        fast.append(f"{n}|{w}|{s / p:.1f}")
        print(f"too fast: pace {p:.2f}, {s:.2f} s, usual {s / p:.1f} s  {n} {w}")
print(f"{len(fast)} of {len(rows)} too fast; pace {min(rows)[0]:.2f} to {max(rows)[0]:.2f}, in the middle {statistics.median(r[0] for r in rows):.2f}")
open(sys.argv[3], "w", encoding="utf-8", newline="\n").write("".join(x + "\n" for x in fast))
