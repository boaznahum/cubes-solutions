"""The video's voice: reads a sentence aloud. Used by make.py --voice.

    python3 voice.py Umbriel "Some words" out.wav       # try a voice

Two kinds: a Google voice, by its name ("Chirp 3 HD": Umbriel, for all new videos; Boaz, 2026-12-24), and an offline one (Kokoro-82M,
Apache-2.0), with a _ in its name (af_heart, in the videos until then). This file is the same in the 5x5's and the 3x3's folder.
Google needs its key, as voice_he.py of the 5x5 says; every sentence is kept, so it is paid for once. For the offline voice:

Needs onnxruntime and numpy (pip), and node + npm. The first run downloads about 120 MB from npm (the
model, the voices, the pronunciation tool) into ~/.cache/bandaged-video; spoken sentences are kept there too.
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import base64
import tarfile
import time
import urllib.error
import urllib.request
import wave

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import paid_voice  # noqa: E402

CACHE = os.path.expanduser("~/.cache/bandaged-video")
MODEL_SHA = "fbae9257e1e05ffc727e951ef9b9c98418e6d79f1c9b6b13bd59f5c9028a1478"
RATE = 24000
SYMBOLS = """0$ 1; 2: 3, 4. 5! 6? 9— 10… 11" 12( 13) 14“ 15” 17\u0303 18ʣ 19ʥ 20ʦ 21ʨ 22ᵝ 23ꭧ 24A 25I 31O 33Q 35S 36T 39W 41Y 42ᵊ
43a 44b 45c 46d 47e 48f 50h 51i 52j 53k 54l 55m 56n 57o 58p 59q 60r 61s 62t 63u 64v 65w 66x 67y 68z 69ɑ 70ɐ 71ɒ 72æ 75β 76ɔ
77ɕ 78ç 80ɖ 81ð 82ʤ 83ə 85ɚ 86ɛ 87ɜ 90ɟ 92ɡ 99ɥ 101ɨ 102ɪ 103ʝ 110ɯ 111ɰ 112ŋ 113ɳ 114ɲ 115ɴ 116ø 118ɸ 119θ 120œ 123ɹ 125ɾ
126ɻ 128ʁ 129ɽ 130ʂ 131ʃ 132ʈ 133ʧ 135ʊ 136ʋ 138ʌ 139ɣ 140ɤ 142χ 143ʎ 147ʒ 148ʔ 156ˈ 157ˌ 158ː 162ʰ 164ʲ 169↓ 171→ 172↗ 173↘ 177ᵻ"""
IDS = {t[-1]: int(t[:-1]) for t in SYMBOLS.split()} | {" ": 16}
SAY = [(r"\b3x3\b", "three by three"), (r"\b5x5\b", "five by five"), (r"\|", " "),
       (r"\b([UDFBLR])w\b", r"\1 W")]     # written -> spoken


def package(name, version):
    """An npm package, only unpacked (none of its code is run by npm)."""
    d = os.path.join(CACHE, name)
    if not os.path.isdir(d):
        tgz = subprocess.run(["npm", "pack", f"{name}@{version}", "--silent"], cwd=CACHE, check=True,
                             capture_output=True, text=True).stdout.split()[-1]
        with tarfile.open(os.path.join(CACHE, tgz)) as t:
            t.extractall(d, filter="data")
        os.remove(os.path.join(CACHE, tgz))
    return os.path.join(d, "package")


_session = []


def session():
    if not _session:
        import onnxruntime
        d = package("kokoro-q8-shards", "1.0.0")
        data = b"".join(open(os.path.join(d, f"kokoro-q8.part{i}.bin"), "rb").read() for i in range(6))
        if hashlib.sha256(data).hexdigest() != MODEL_SHA:
            sys.exit("the voice model is not the expected file")
        _session.append(onnxruntime.InferenceSession(data))
    return _session[0]


def phonemes(text):
    js = ("const {phonemize}=require(process.argv[1]);"
          "phonemize(process.argv[2],'en-us').then(p=>console.log(JSON.stringify(p)))")
    out = []
    for part in re.findall(r"[^.,:;?!]+|[.,:;?!]", text):      # the tool drops the punctuation: keep it
        if part in ".,:;?!":
            out.append(part)
        elif part.strip():
            r = subprocess.run(["node", "-e", js, os.path.join(package("phonemizer", "1.2.1"), "dist", "phonemizer.cjs"), part.strip()], check=True,
                               capture_output=True, text=True).stdout
            out.append(" " + " ".join(json.loads(r)))
    return "".join(out).strip().replace("r", "ɹ").replace("ʲ", "j").replace("x", "k").replace("ɬ", "l")


def google(text, voice, speed=1.0):
    """The sentence as 16-bit sound, from Google Cloud Text-to-Speech."""
    paid_voice.allow(text)
    headers = {"Content-Type": "application/json"}
    key = os.environ.get("GOOGLE_TTS_KEY_FILE") or os.path.expanduser("~/.config/cube-solutions/google-tts-key.txt")
    if os.path.exists(key):                # not in the cloud: there the key is added on the way out
        headers["X-Goog-Api-Key"] = open(key, encoding="utf-8").read().strip()
    body = {"input": {"text": text}, "voice": {"languageCode": "en-US", "name": f"en-US-Chirp3-HD-{voice}"},
            "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": RATE}}
    if speed != 1:
        body["audioConfig"]["speakingRate"] = speed
    r = urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize", json.dumps(body).encode(), headers)
    for wait in (15, 30, 60, 60, None):
        try:
            sound = base64.b64decode(json.load(urllib.request.urlopen(r, timeout=60))["audioContent"])
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or not wait:  # 429: too many sentences in a minute, so wait
                sys.exit(f"Google says {e.code}: {e.read().decode()[:600]}")
            time.sleep(wait)
    paid_voice.spoke(text, f"en {voice}")
    with wave.open(io.BytesIO(sound)) as f:
        assert (f.getnchannels(), f.getsampwidth(), f.getframerate()) == (1, 2, RATE)
        return f.readframes(f.getnframes())


def speak(text, voice):
    """The wav file of the text, and its length in seconds."""
    os.makedirs(CACHE, exist_ok=True)
    for a, b in SAY:
        text = re.sub(a, b, text)
    path = os.path.join(CACHE, hashlib.sha256(f"{voice}|{text}".encode()).hexdigest()[:16] + ".wav")
    if not os.path.exists(path) and "_" not in voice:
        sound = google(text, voice)
        with wave.open(path + ".part", "wb") as f:           # whole or not at all
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(RATE)
            f.writeframes(sound)
        os.replace(path + ".part", path)
    if not os.path.exists(path):
        import numpy as np
        ids = [IDS[c] for c in phonemes(text) if c in IDS]
        styles = np.fromfile(os.path.join(package("kokoro-js", "1.2.1"), "voices", voice + ".bin"), np.float32)
        wav = session().run(None, {"input_ids": np.array([[0] + ids + [0]], np.int64),
                                   "style": styles.reshape(-1, 256)[min(len(ids), 509)][None],
                                   "speed": np.array([0.95], np.float32)})[0].ravel()
        with wave.open(path, "wb") as f:
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(RATE)
            f.writeframes((np.clip(wav, -1, 1) * 32767).astype("<i2").tobytes())
    with wave.open(path) as f:
        return path, f.getnframes() / RATE


def track(said, seconds, out):
    """One wav of the whole video: said = [(when, wav file)]."""
    import numpy as np
    a = np.zeros(int(seconds * RATE) + 1, np.int16)
    for when, path in said:
        with wave.open(path) as f:
            x = np.frombuffer(f.readframes(f.getnframes()), "<i2")
        i = int(when * RATE)
        x = x[:len(a) - i]
        a[i:i + len(x)] = x
    with wave.open(out, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes(a.tobytes())


if __name__ == "__main__":
    p, s = speak(sys.argv[2], sys.argv[1])
    open(sys.argv[3], "wb").write(open(p, "rb").read())
    print(f"{s:.1f} s", sys.argv[3])
