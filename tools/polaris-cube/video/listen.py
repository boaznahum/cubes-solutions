"""Turns the sound of a clip with a voice back into text, sentence by sentence, beside its .srt.

    pip install pocketsphinx
    python3 listen.py CLIP.mp4                         # reads CLIP.srt beside it

pocketsphinx is small and brings its English model with it (the better ones can't be fetched in the cloud), so it is asked
twice: freely, any words at all; and with a list, all sentences of the .srt and each with one other word in place of a word
that matters (clockwise for anticlockwise, up for down, left for right ...). A sentence is right when one of the two gives exactly its words.
"""
import os
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

SWAP = [("anticlockwise", "clockwise"), ("up", "down"), ("left", "right"), ("upper", "lower"), ("source", "target"), ("top", "front"),
        ("white", "yellow"), ("orange", "yellow"), ("blue", "green"), ("half", "one"), ("back", "front"), ("first", "last")]
EXTRA = {"anticlockwise": "AE N T IY K L AA K W AY Z", "skewb": "S K Y UW B", "undoes": "AH N D AH Z", "corner's": "K AO R N ER Z"}


def words(s):
    return re.sub(r"[^a-z' ]", "", re.sub("[1-8]", lambda n: "one two three four five six seven eight".split()[int(n[0]) - 1], s.lower()).replace("-", " ")).split()


def others(w):
    out = {tuple(w)}
    for i, x in enumerate(w):
        for a, b in SWAP:
            if x in (a, b):
                out.add(tuple(w[:i] + [b if x == a else a] + w[i + 1:]))
    return out


def hear(job):
    sound, said, everything = job
    from pocketsphinx import Decoder
    free = Decoder(samprate=16000, loglevel="FATAL")
    for x, p in EXTRA.items():
        free.add_word(x, p, True)
    lists = Decoder(samprate=16000, lm=None, loglevel="FATAL")
    for x, p in EXTRA.items():
        lists.add_word(x, p, True)
    for x in sorted({x for s in everything for x in s}):
        assert lists.lookup_word(x), f"not in the dictionary: {x}"
    lists.add_jsgf_string("s", "#JSGF V1.0; grammar g; public <s> = " + " | ".join(" ".join(s) for s in everything) + ";")
    lists.activate_search("s")
    got = []
    for d in (free, lists):
        d.start_utt()
        d.process_raw(sound, full_utt=True)
        d.end_utt()
        got.append(d.hyp().hypstr if d.hyp() else "")
    return said, got[0], got[1]


if __name__ == "__main__":
    clip = sys.argv[1]
    seconds = lambda t: sum(float(x) * f for x, f in zip(t.replace(",", ".").split(":"), (3600, 60, 1)))  # noqa: E731
    rows = [[*b.split("\n")[:2], " ".join(b.split("\n")[2:])] for b in open(os.path.splitext(clip)[0] + ".srt", encoding="utf-8").read().strip().split("\n\n")]
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", clip, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], check=True, capture_output=True).stdout
    everything = sorted(set().union(*(others(words(r[2])) for r in rows)))
    jobs = []
    for r in rows:
        a, b = map(seconds, r[1].split(" --> "))
        quiet = bytes(16000)                               # half a second of silence on both sides
        jobs.append((quiet + pcm[int(a * 16000) * 2:int((b + 0.1) * 16000) * 2] + quiet, r[2], everything))
    with ProcessPoolExecutor() as pool:
        heard = list(pool.map(hear, jobs))
    bad = 0
    for said, free, best in heard:
        ok = words(said) in (best.split(), free.split())   # a very short word: the list can add a stray one
        bad += not ok
        print("ok   " if ok else "WRONG", said, "\n        freely:", free, "" if ok else f"\n        list:   {best}")
    print(f"{clip}: {len(rows) - bad} of {len(rows)} sentences are heard as written, out of {len(everything)} on the list")
    sys.exit(bad > 0)
