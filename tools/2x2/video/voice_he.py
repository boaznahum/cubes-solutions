"""The Hebrew voice of a script: hebrew.txt spoken by Google's Umbriel, each sentence at its own time and at its normal speed.

    python3 voice_he.py sample-step3 [VIDEO.mp4 OUT.mp4]      # sound/sample-step3.he.m4a; and the video with this voice

It speaks each sentence several times (the voice says it a little differently each time), makes long pauses inside it short,
and takes the shortest. A sentence that is said before turns must end before them. GAP: the least time between two sentences;
END: from the last word to the end of the film. A sentence with no room stops it: hold the picture longer (wait), or shorten
the words in hebrew.txt. Asking Google: ../../bandaged-5x5/video/voice_he.py.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import wave
from concurrent.futures import ThreadPoolExecutor

import make as K
from subtitles import hebrew

OTHER = os.path.join(K.HERE, "..", "..", "bandaged-5x5", "video")
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")
TAKES, PAUSE, LATE, GAP, END = 8, 0.25, 0.9, 0.4, 0.8          # LATE: a sentence may start this much late, when the one before it is long


def google():
    args, sys.argv = sys.argv, ["voice_he.py", "x"]     # (the other tool reads sys.argv when it is loaded)
    here = sys.modules.pop("voice_he", None)
    sys.path.insert(0, OTHER)
    import voice_he as other
    sys.path.remove(OTHER)
    sys.argv = args
    if here:
        sys.modules["voice_he"] = here
    return other


def shorter(path):
    """The take without silence at its ends, and no pause longer than PAUSE."""
    out = path[:-4] + f"-{PAUSE}.wav"
    with wave.open(path) as f:
        rate, data = f.getframerate(), f.readframes(f.getnframes())
    log = subprocess.run([FFMPEG, "-i", path, "-af", "silencedetect=-40dB:d=0.1", "-f", "null", "-"], capture_output=True, text=True).stderr
    total = len(data) / 2 / rate
    starts = [max(0.0, float(x)) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)] + [total]
    keep, at = [], 0.0
    for a, b in zip(starts, ends):
        room = 0.06 if a < 0.02 or b > total - 0.02 else PAUSE
        if b - a > room:
            half = room / 2
            keep.append((at, a + (0 if a < 0.02 else half)))
            at = b - (0 if b > total - 0.02 else half)
    keep.append((at, total))
    with wave.open(out, "wb") as f:
        f.setparams((1, 2, rate, 0, "NONE", ""))
        for a, b in keep:
            f.writeframes(data[2 * round(a * rate):2 * round(b * rate)])
        return out, f.getnframes() / rate


def takes(G, text, voice="Umbriel"):
    def one(i):
        path = os.path.join(G.CACHE, "he-" + hashlib.sha256(f"{voice}|take {i}|{text}".encode()).hexdigest()[:16] + ".wav")
        if not os.path.exists(path):
            a = G.ask("text:synthesize", {"input": {"text": text},
                                          "voice": {"languageCode": "he-IL", "name": f"he-IL-Chirp3-HD-{voice}"},
                                          "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": G.RATE}})
            with open(path + ".part", "wb") as f:
                f.write(G.base64.b64decode(a["audioContent"]))
            os.replace(path + ".part", path)
        return shorter(path)
    os.makedirs(G.CACHE, exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        return sorted(pool.map(one, range(TAKES)), key=lambda x: x[1])


def main(part, video=None, out=None):
    G, he = google(), hebrew()
    lengths = json.load(open(os.path.join(K.HERE, "sound", part + ".json"), encoding="utf-8"))
    total, _, log = K.play(os.path.join(K.HERE, part + ".txt"), lengths=lengths)
    texts = [(t, w) for t, kind, w in log if kind == "text"]
    turns = [t for t, kind, _ in log if kind == "turns"]
    said, free, bad = [], 0.0, False
    for i, (t, w) in enumerate(texts):
        a, after = max(t, free), texts[i + 1][0] if i + 1 < len(texts) else total
        turn = next((x for x in turns if t < x < after), None)
        until = turn or (after + LATE - GAP if i + 1 < len(texts) else total - END)
        all_takes = takes(G, G.spoken(he[w]))
        path, length = all_takes[0]
        free = a + length + GAP
        said.append((a, path))
        ok = a + length <= until + 0.05
        bad |= not ok
        print(f"{'ok ' if ok else 'TOO LONG'} {a:5.1f} s + {length:.1f} s, room until {until:.1f}; the takes: "
              + " ".join(f"{x[1]:.1f}" for x in all_takes))
    if bad:
        sys.exit("no room for a sentence")
    sound = os.path.join(K.HERE, "sound", part + ".he.m4a")
    with tempfile.TemporaryDirectory() as d:
        G.track(said, total, os.path.join(d, "a.wav"))
        subprocess.run([FFMPEG, "-y", "-v", "error", "-i", os.path.join(d, "a.wav"), "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000",
                        "-c:a", "aac", "-b:a", "128k", "-metadata:s:a:0", "language=heb", sound], check=True)
    print("wrote", sound)
    if video:
        subprocess.run([FFMPEG, "-y", "-v", "error", "-i", video, "-i", sound, "-map", "0:v", "-map", "1:a", "-c", "copy",
                        "-metadata:s:a:0", "language=heb", "-movflags", "+faststart", out], check=True)
        print("wrote", out)


if __name__ == "__main__":
    main(*sys.argv[1:])
