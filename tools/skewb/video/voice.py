"""The voices of all Skewb videos, English and Hebrew: Google's Umbriel reads the scripts' sentences and hebrew.txt.

    python3 voice.py --words                              # what each voice is given, and how many characters; speaks nothing
    PAID_VOICE=skewb:CHARACTERS python3 voice.py          # speaks what isn't spoken yet, then writes sound/ (tools/paid_voice.py)
    python3 voice.py --full FOLDER                        # the Hebrew voices as they are called in Drive, the full video's too

sound/lengths.json: the seconds of every sentence in both languages. make.py holds each sentence for the longer of the two, so neither
voice is ever hurried. sound/PART.m4a and PART.he.m4a: the whole voice of a part, as long as its film.
Each sentence is spoken TAKES times (the voice says it a little differently each time) and the take of middle length is used: one that went
wrong is much longer or shorter than the others. Long pauses inside are made short. Spoken clips are kept in ~/.cache/bandaged-video.
"""
import base64
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import wave
from concurrent.futures import ThreadPoolExecutor

import numpy as np

import make as K
from full import PARTS

VOICE, TAKES, PAUSE, EDGE = "Umbriel", 3, 0.35, 0.05
SOUND = os.path.join(K.HERE, "sound")
CODE = {"en": "en-US", "he": "he-IL"}
NUMBERS = [(r"שלב 1(?!\d)", "שלב ראשון"), (r"שלב 2(?!\d)", "שלב שני"), (r"שלב 3(?!\d)", "שלב שלישי"), (r"שלב 4(?!\d)", "שלב רביעי"),
           (r"(?<=ב)שלבים 2, 3 ו-4", "שלבים שתיים, שלוש וארבע")]
POINTS = {"שפונה": "שפונָה", "עולה": "עולֶה", "מסובבות": "מסובָבות"}        # more of them in the app's he.js (ONLY)


def other():
    """voice_he.py of the 5x5: it asks Google, and holds the guard of the paid voice. It reads sys.argv when it is loaded."""
    args, sys.argv = sys.argv, ["voice_he.py", "x"]
    folder = os.path.join(K.TOOLS, "bandaged-5x5", "video")
    sys.path.insert(0, folder)
    spec = importlib.util.spec_from_file_location("voice_he_5x5", os.path.join(folder, "voice_he.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    sys.path.remove(folder)
    sys.argv = args
    return module


def sentences():
    """Every sentence of the five scripts, once, in their order."""
    return list(dict.fromkeys(w for part, _ in PARTS for _, kind, w in K.play(os.path.join(K.HERE, part + ".txt"), lengths=K.Guess())[1] if kind == "text"))


def given(said):
    """{language: [what the voice gets]}: in Hebrew numbers as words and a few vowel points, as in the app."""
    he = []
    for t in (K.hebrew()[w].replace("|", " ") for w in said):
        for a, b in NUMBERS:
            t = re.sub(a, b, t)
        he.append(re.sub(r"[א-ת]+", lambda m: POINTS.get(m[0], m[0]), t))
    js = "import(process.argv[1]).then(m => console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.spoken))))"
    app = "file://" + os.path.abspath(os.path.join(K.TOOLS, "..", "apps", "skewb", "src", "he.js"))
    he = json.loads(subprocess.run(["node", "-e", js, app, json.dumps(he)], capture_output=True, text=True, check=True).stdout)
    bad = [t for t in he if re.search("[A-Za-z0-9]", t)]
    if bad:
        sys.exit("a number or a letter that the voice would say wrongly: write it as a word\n" + "\n".join(bad))
    return {"en": [w.replace("|", " ") for w in said], "he": he}


def tidy(path):
    """The take as numbers, without silence at its ends, and no pause longer than PAUSE."""
    with wave.open(path) as f:
        rate, a = f.getframerate(), np.frombuffer(f.readframes(f.getnframes()), "<i2")
    step = rate // 100
    loud = np.abs(a[:len(a) // step * step].reshape(-1, step).astype(int)).max(1) > 330      # -40 dB
    at = np.flatnonzero(loud)
    if not len(at):
        sys.exit(f"a take with no voice: {path}")
    edge, half = round(EDGE * 100), round(PAUSE * 50)
    keep, first = [], max(0, at[0] - edge)
    for x, y in zip(at, at[1:]):
        if y - x > 2 * half:
            keep.append((first, x + half))
            first = y - half
    keep.append((first, at[-1] + 1 + 2 * edge))
    return np.concatenate([a[x * step:y * step] for x, y in keep]), rate


def take(G, lang, text):
    """The take of middle length."""
    def one(i):
        path = os.path.join(G.CACHE, f"{lang}-" + hashlib.sha256(f"{VOICE}|take {i}|{text}".encode()).hexdigest()[:16] + ".wav")
        if not os.path.exists(path):
            for again in (True, False):
                try:
                    a = G.ask("text:synthesize", {"input": {"text": text}, "voice": {"languageCode": CODE[lang], "name": f"{CODE[lang]}-Chirp3-HD-{VOICE}"},
                                                  "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": G.RATE}})
                    break
                except OSError:                                  # the line broke: once more
                    if not again:
                        raise
            with open(f"{path}.{os.getpid()}", "wb") as f:       # whole or not at all
                f.write(base64.b64decode(a["audioContent"]))
            os.replace(f"{path}.{os.getpid()}", path)
        return tidy(path)[0]
    takes = sorted((one(i) for i in range(TAKES)), key=len)
    if len(takes[-1]) > 1.35 * len(takes[0]):
        print(f"   takes differ: {' '.join(f'{len(x) / G.RATE:.1f}' for x in takes)} s, {text}")
    return takes[TAKES // 2]


def track(G, said, seconds, out, lang):
    """said: [(when, sound)]; one file, as long as the film."""
    a = np.zeros(round(seconds * G.RATE), np.int16)
    for when, x in said:
        i = round(when * G.RATE)
        assert i + len(x) <= len(a) and not a[i:i + len(x)].any(), (out, when)       # never two sentences at once
        a[i:i + len(x)] = x
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, "a.wav")
        with wave.open(wav, "wb") as f:
            f.setparams((1, 2, G.RATE, 0, "NONE", ""))
            f.writeframes(a.tobytes())
        # 160k: at 96k the encoder once put a click of +2 dB on a first word
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "160k",
                        "-metadata:s:a:0", "language=" + {"en": "eng", "he": "heb"}[lang], "-movflags", "+faststart", out], check=True)


def main():
    G, said = other(), sentences()
    texts = given(said)
    os.makedirs(G.CACHE, exist_ok=True)
    os.makedirs(SOUND, exist_ok=True)
    with ThreadPoolExecutor(8) as pool:
        sound = {lang: dict(zip(said, pool.map(lambda t: take(G, lang, t), texts[lang]))) for lang in CODE}       # noqa: B023
    with open(K.LENGTHS, "w", encoding="utf-8") as f:
        json.dump({w: [round(len(sound["en"][w]) / G.RATE, 3), round(len(sound["he"][w]) / G.RATE, 3), K.hebrew()[w]] for w in said}, f, indent=0, ensure_ascii=False)
    for part, _ in PARTS:
        seconds, log = K.play(os.path.join(K.HERE, part + ".txt"))
        for lang, end in (("en", ".m4a"), ("he", ".he.m4a")):
            track(G, [(t, sound[lang][w]) for t, kind, w in log if kind == "text"], seconds, os.path.join(SOUND, part + end), lang)


def full(folder):
    """The Hebrew voice of each video and of the full one, with their names for Drive."""
    import youtube as Y
    os.makedirs(folder, exist_ok=True)
    sound, total, rate = b"", 0.0, 48000
    for (part, _), label in zip(PARTS, Y.LABELS[1:]):
        path, length = os.path.join(SOUND, part + ".he.m4a"), Y.timed(part)[0]
        data = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(rate), "-"], capture_output=True, check=True).stdout
        assert abs(len(data) / 2 / rate - length) < 0.1, (part, len(data) / 2 / rate, length)
        total += length
        want = 2 * round(total * rate)                           # from the beginning, so that nothing adds up
        sound = (sound + data)[:want].ljust(want, b"\0")
        with open(path, "rb") as a, open(os.path.join(folder, label + ", Hebrew voice.m4a"), "wb") as b:
            b.write(a.read())
    out = os.path.join(folder, Y.LABELS[0] + ", Hebrew voice.m4a")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ac", "1", "-ar", str(rate), "-i", "-", "-c:a", "aac", "-b:a", "64k",
                    "-metadata:s:a:0", "language=heb", "-movflags", "+faststart", out], input=sound, check=True)
    print(f"{out}: {Y.clock(total)}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--full"]:
        full(sys.argv[2])
    elif sys.argv[1:] == ["--words"]:
        words = given(sentences())
        print("\n".join(f"{a}\n  {b}" for a, b in zip(words["en"], words["he"])))
        print({k: sum(map(len, v)) for k, v in words.items()}, f"characters, each sentence {TAKES} times")
    else:
        main()
