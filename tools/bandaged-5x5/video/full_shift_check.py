"""After one part of the full video changed: is every subtitle after it moved by one and the same time, and does Hebrew keep the English times?

    python3 full_shift_check.py OLD.srt NEW.srt NEW-Hebrew.srt
"""
import re
import sys


def read(name):
    out = []
    for b in open(name, encoding="utf-8").read().strip().split("\n\n"):
        _, time, *words = b.split("\n")
        h, m, s, ms = map(int, re.match(r"(\d+):(\d+):(\d+),(\d+)", time).groups())
        out.append((h * 3600000 + m * 60000 + s * 1000 + ms, time, " ".join(words)))
    return out


old, new, he = map(read, sys.argv[1:4])
n = 0
while n < min(len(old), len(new)) and old[-1 - n][2] == new[-1 - n][2]:
    n += 1
head = next(i for i, (a, b) in enumerate(zip(old, new)) if a[:3] != b[:3])
moved = [b[0] - a[0] for a, b in zip(old[-n:], new[-n:])]
print(f"{len(old)} -> {len(new)} subtitles; the first {head} are the same; the last {n} moved by {min(moved) / 1000} to {max(moved) / 1000} s, from: {new[-n][2]}")
same = [a[1] for a in new] == [b[1] for b in he]
print("Hebrew times:", "the same" if same else "DIFFERENT")
sys.exit(not same or max(moved) - min(moved) > 5)
