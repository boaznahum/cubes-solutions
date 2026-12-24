"""A short sample of every Hebrew voice of Google, to choose one: each says its name, then the same two sentences.

    python3 voice_he_samples.py OUTDIR
    python3 voice_he_samples.py OUTDIR --english Achird Umbriel      # only these, in English (the "Chirp 3 HD" voices speak both)

Writes "woman, Kore.mp3" and so on, and two files with all of them one after the other, women and men. Needs what voice_he.py
needs (its docstring; on Boaz's computer: tools/local-machine-remote-control/STATE.md). About 4,000 characters for all.
"""
import base64
import os
import subprocess
import sys
import wave

OUT, ENGLISH = os.path.abspath(sys.argv[1]), sys.argv[3:] if "--english" in sys.argv else []
sys.argv = ["voice_he_samples.py", OUT]
from voice_he import FFMPEG, RATE, ask

TEXT = "הקול של {}. בסרטון הזה נפתור את הקובייה, צעד אחר צעד. קודם הצלב הלבן, ואחר כך ארבע הפינות הלבנות."
IN_ENGLISH = "This is {}. In this video we solve the cube, step by step. First the white cross, and then the four white corners."
NAMES = {"Achernar": "אכרנר", "Aoede": "אאודה", "Autonoe": "אוטונואה", "Callirrhoe": "קלירואה", "Despina": "דספינה", "Erinome": "ארינומה",
         "Gacrux": "גקרוקס", "Kore": "קורה", "Laomedeia": "לאומדיאה", "Leda": "לדה", "Pulcherrima": "פולכרימה", "Sulafat": "סולפאת",
         "Vindemiatrix": "וינדמיאטריקס", "Zephyr": "זפיר", "Achird": "אכירד", "Algenib": "אלג'ניב", "Algieba": "אלג'יבה",
         "Alnilam": "אלנילם", "Charon": "כארון", "Enceladus": "אנקלדוס", "Fenrir": "פנריר", "Iapetus": "יאפטוס", "Orus": "אורוס",
         "Puck": "פאק", "Rasalgethi": "רסאלגתי", "Sadachbia": "סדאכביה", "Sadaltager": "סדאלתג'ר", "Schedar": "שדאר",
         "Umbriel": "אומבריאל", "Zubenelgenubi": "זובן אל גנובי", "Wavenet-A": "וייבנט איי", "Wavenet-B": "וייבנט בי",
         "Wavenet-C": "וייבנט סי", "Wavenet-D": "וייבנט די", "Standard-A": "סטנדרט איי", "Standard-B": "סטנדרט בי",
         "Standard-C": "סטנדרט סי", "Standard-D": "סטנדרט די"}


def mp3(wav, out):
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", wav, "-b:a", "128k", out], check=True, stdin=subprocess.DEVNULL)


def write(path, sound):
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes(sound)


os.makedirs(OUT, exist_ok=True)
if ENGLISH:
    kinds = {v["name"]: v["ssmlGender"] for v in ask("voices?languageCode=en-US")["voices"]}
    for name in ENGLISH:
        full = "en-US-Chirp3-HD-" + name
        a = ask("text:synthesize", {"input": {"text": IN_ENGLISH.format(name)}, "voice": {"languageCode": "en-US", "name": full},
                                    "audioConfig": {"audioEncoding": "MP3"}})
        out = f"{'woman' if kinds[full] == 'FEMALE' else 'man'}, {name}, English.mp3"
        with open(os.path.join(OUT, out), "wb") as f:
            f.write(base64.b64decode(a["audioContent"]))
        print(out, flush=True)
    sys.exit()
tmp, together = os.path.join(OUT, "sample.tmp.wav"), {"woman": [], "man": []}
voices = sorted(ask("voices?languageCode=he-IL")["voices"], key=lambda v: ("Chirp3" not in v["name"], "Kore" not in v["name"], v["name"]))
for v in voices:                                             # Kore first, the older kinds last
    old, name = "Chirp3" not in v["name"], v["name"].replace("he-IL-", "").replace("Chirp3-HD-", "")
    who = {"FEMALE": "woman", "MALE": "man"}[v["ssmlGender"]]
    a = ask("text:synthesize", {"input": {"text": TEXT.format(NAMES.get(name, name))}, "voice": {"languageCode": "he-IL", "name": v["name"]},
                                "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": RATE}})
    with open(tmp, "wb") as f:
        f.write(base64.b64decode(a["audioContent"]))
    with wave.open(tmp) as f:
        assert (f.getnchannels(), f.getsampwidth(), f.getframerate()) == (1, 2, RATE)
        sound = f.readframes(f.getnframes())
    assert max(sound) > 0, name
    together[who].append(sound + bytes(2 * RATE))            # a second of silence after each
    mp3(tmp, os.path.join(OUT, f"{who}, {name}{' (older kind)' if old else ''}.mp3"))
    print(f"{who:5} {name:15} {len(sound) / 2 / RATE:.1f} s", flush=True)
for who, sounds in together.items():
    write(tmp, b"".join(sounds))
    mp3(tmp, os.path.join(OUT, f"0 All the {'women' if who == 'woman' else 'men'}, one after the other.mp3"))
os.remove(tmp)
