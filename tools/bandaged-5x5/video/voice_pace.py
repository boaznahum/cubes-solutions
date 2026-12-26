"""Which new English clips are spoken much faster or slower than the ones before? Writes them as FILE.m4a|words|seconds, a list for voice_clips_job.sh.

    python voice_pace.py ALLDIR NEW.txt ODD.txt      # ALLDIR has sentences.txt and clips\\ (voice_clips_job.sh); NEW.txt: the new FILE.m4a|words

The usual length of a sentence comes from the clips that are not in NEW.txt: so many seconds a syllable, a pause (. , : inside) and a sentence.
Marked: under 0.88 or over 1.3 of that (0.8 let 14 through that the app session found too fast, 2026-12-26). Single moves ("U W prime.") and clips of up to 3 syllables are printed, not judged. For Hebrew: voice_he_pace.py.
Then: REPLACE=1 NO_ZIP=1 bash voice_clips_job.sh ODD.txt "NAME.zip", and look again.
"""
import os
import re
import statistics
import struct
import sys


def seconds(path):
    """The length in an .m4a's header, without the 0.1 s of silence at each end."""
    data = open(path, "rb").read()
    i = data.index(b"mvhd") + 4
    if data[i] == 0:
        scale, length = struct.unpack(">II", data[i + 12:i + 20])
    else:
        scale, length = struct.unpack(">IQ", data[i + 20:i + 32])
    return length / scale - 0.2


def parts(words):
    syll = sum(max(1, len(re.findall(r"[aeiouy]+", w.lower()))) if len(w) > 1 else (3 if w == "W" else 1) for w in re.findall(r"\w+", words))
    return [syll, len(re.findall(r"[.,:!?](?=\s)", words)), 1]


def fit(rows):
    """Least squares: seconds = a * syllables + b * pauses + c."""
    x, y = [parts(w) for w, _ in rows], [s for _, s in rows]
    m = [[sum(r[i] * r[j] for r in x) for j in range(3)] + [sum(r[i] * v for r, v in zip(x, y))] for i in range(3)]
    for i in range(3):
        m[i] = [v / m[i][i] for v in m[i]]
        for j in range(3):
            if j != i:
                m[j] = [a - m[j][i] * b for a, b in zip(m[j], m[i])]
    return [r[3] for r in m]


folder, new, odd = sys.argv[1:]
new = {ln.split("|")[0]: ln.split("|")[1].strip() for ln in open(new, encoding="utf-8") if ln.strip()}
old = [ln.rstrip("\r\n").split("\t") for ln in open(os.path.join(folder, "sentences.txt"), encoding="utf-8") if ln.strip()]
k = fit([(r[2], seconds(os.path.join(folder, "clips", r[0]))) for r in old if r[0] not in new and parts(r[2])[0] > 3])
print(f"usual: {k[0]:.3f} s a syllable, {k[1]:.2f} s a pause, {k[2]:.2f} s a sentence")
rows, marked = [], []
for name, words in new.items():
    s = seconds(os.path.join(folder, "clips", name))
    if parts(words)[0] <= 3 or re.fullmatch(r"(small )?[A-Z]( W)?( prime| 2)?\.", words):
        print(f"short  {s:.2f} s  {name} {words}")
        continue
    usual = sum(a * b for a, b in zip(k, parts(words)))
    rows.append((s / usual, s, usual, name, words))
for p, s, usual, name, words in sorted(rows):
    if not 0.88 <= p <= 1.3:
        marked.append(f"{name}|{words}|{usual:.1f}\n")
        print(f"{'too fast' if p < 1 else 'too slow'}: {p:.2f} of usual, {s:.2f} s, usual {usual:.1f} s  {name} {words}")
if rows:
    print(f"{len(marked)} of {len(rows)} odd; {min(rows)[0]:.2f} to {max(rows)[0]:.2f} of usual, in the middle {statistics.median(r[0] for r in rows):.2f}")
open(odd, "w", encoding="utf-8", newline="\n").writelines(marked)
