"""The voices of the films of film.py, both by Google's Umbriel, and the subtitles.

    python3 film_voice.py                       # speaks every sentence once (kept in ~/.cache), writes voice_lengths.json; film.py reckons with it
    python3 film_voice.py words                 # what the Hebrew voice is given; speaks nothing
    python3 film_voice.py PART SILENT.mp4 OUT   # OUT.mp4 (English voice), OUT.he.m4a, OUT.en.srt, OUT.he.srt; PART as in film.py, or several: a,b
                                                # SILENT = - : only the sounds and subtitles, also OUT.en.m4a (the film is joined on Boaz's computer)

The pictures aren't changed or made longer here: film.py holds them as long as the longer voice needs.
"""
import json
import os
import re
import subprocess
import sys
import wave
from concurrent.futures import ThreadPoolExecutor

import film as F

ROOT = os.path.abspath(os.path.join(F.HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(F.HERE, "..", "..", "bandaged-5x5", "video"))
ARGS, sys.argv, OURS = sys.argv, ["voice_he.py", "x"], dict(sys.modules)      # (the tool reads sys.argv when it is loaded)
for one in [k for k, m in OURS.items() if (getattr(m, "__file__", "") or "").startswith(ROOT) and k != "__main__"]:
    del sys.modules[one]                                        # it has a model.py, a figures.py of its own cube
import voice  # noqa: E402
import voice_he  # noqa: E402
sys.modules.update(OURS)
sys.argv = ARGS

PARTS = ["part1-story", "part2-step1", "part3-step2", "part4-step3"]
SAID_EN = [(r"(?<![\w'])r(?=[,.: ])", "small r"), (r"(?<![\w'])f(?=[,.: ])", "small f")]      # the eye sees that a letter is small, the ear doesn't


def english(text):
    text = " ".join(text.replace("|", " ").split())
    if "Small letters" in text:
        return text
    for a, b in SAID_EN:
        text = re.sub(a, b, text)
    return text[0].upper() + text[1:]


def hebrew(texts):
    """What the Hebrew voice gets, as in the app: letters of moves as words, a few vowel points."""
    js = "import(process.argv[1]).then(m => console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.spoken))))"
    app = "file://" + os.path.abspath(os.path.join(F.HERE, "..", "..", "..", "apps", "polaris-cube", "src", "he.js"))
    texts = [re.sub(r"(?<![א-ת])(ו)-(?=[A-Za-z])", r"\1", t.replace("|", " ")) for t in texts]
    out = json.loads(subprocess.run(["node", "-e", js, app, json.dumps(texts)], capture_output=True, text=True, check=True).stdout)
    bad = [t for t in out if re.search("[A-Za-z0-9]", t)]
    assert not bad, bad
    return out


def sentences(parts=PARTS):
    """[the texts of the scripts], each once."""
    out = {}
    for p in parts:
        for row in open(os.path.join(F.HERE, p + ".txt"), encoding="utf-8"):
            if row.startswith("text "):
                out[row[5:].strip()] = 1
    return list(out)


def speak(texts):
    """{text: (English wav, seconds, Hebrew wav, seconds)}, without silence at the ends."""
    he = hebrew([F.HEBREW[t] for t in texts])

    def one(pair):
        t, h = pair
        a, b = voice_he.shorter(voice.speak(english(t), "Umbriel")[0], 0.45)
        return t, (a, b) + tuple(voice_he.shorter(voice_he.speak(h, "Umbriel")[0], 0.35))
    with ThreadPoolExecutor(4) as pool:
        return dict(pool.map(one, zip(texts, he)))


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def make(parts, silent, out, sounds=True):
    """sounds=False: only the subtitles, by the lengths in voice_lengths.json; nothing is spoken."""
    said, frames = [], 0
    for p in parts:
        f = F.Film(p)
        F.check(f)
        said += [(words, (frames + at) / F.FPS) for words, at in f.said]
        frames += len(f.line)
    total = frames / F.FPS
    sound = speak(list({w: 1 for w, _ in said})) if sounds else {w: (None, F.KNOWN[F.voices(w)[0]], None, F.KNOWN[F.voices(w)[1]]) for w, _ in said}
    for lang, k in (("en", 0), ("he", 2)):
        for (w, t), (_, after) in zip(said, said[1:] + [("", total)]):
            assert t + sound[w][k + 1] + 0.2 < after, (lang, w, "no room")
        if sounds:
            wav = f"{out}.{lang}.wav"
            voice.track([(t, sound[w][k]) for w, t in said], total, wav)
            target = f"{out}.{lang}.m4a"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "96k",
                            "-metadata:s:a:0", "language=" + {"en": "eng", "he": "heb"}[lang], target], check=True)
            os.remove(wav)
        with open(f"{out}.{lang}.srt", "w", encoding="utf-8", newline="\n") as s:
            for i, ((w, t), (_, after)) in enumerate(zip(said, said[1:] + [("", total)])):
                rows = w.split("|") if lang == "en" else ["\u202b" + re.sub(r"(?<![A-Za-z])([RLBFrfy][2']?)(?![A-Za-z])", "\u2066\\1\u2069", x) + "\u202c" for x in F.HEBREW[w].split("|")]
                s.write(f"{i + 1}\n{stamp(t)} --> {stamp(min(after - 0.05, t + max(sound[w][1], sound[w][3]) + 1))}\n" + "\n".join(rows) + "\n\n")
    if silent == "-":
        return print(f"{out}: {total:.1f} s, {len(said)} sentences, every one has room in both voices")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", out + ".en.m4a", "-map", "0:v", "-map", "1:a", "-c", "copy",
                    "-movflags", "+faststart", out + ".mp4"], check=True)
    os.remove(out + ".en.m4a")
    print(f"{out}.mp4: {total:.1f} s, {len(said)} sentences, every one has room in both voices")


if __name__ == "__main__":
    if sys.argv[1:] == ["words"]:
        texts = sentences()
        for a, b in zip(texts, hebrew([F.HEBREW[t] for t in texts])):
            print(english(a), "\n   ", b)
    elif sys.argv[1:]:
        make(sys.argv[1].split(","), *sys.argv[2:])
    else:
        got = speak(sentences())
        with open(F.LENGTHS, "w", encoding="utf-8", newline="\n") as f:
            lengths = {k: round(v, 2) for t, x in got.items() for k, v in zip(F.voices(t), (x[1], x[3]))}
            json.dump(lengths, f, ensure_ascii=False, indent=0)
        slow = [(t, round(x[3] / x[1], 1)) for t, x in got.items() if x[3] > 1.8 * x[1]]
        print(len(got), "sentences;", "English", round(sum(x[1] for x in got.values())), "s, Hebrew", round(sum(x[3] for x in got.values())), "s; much longer in Hebrew:", slow)
