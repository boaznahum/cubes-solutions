"""The Hebrew voice: reads the Hebrew subtitles aloud with Google Cloud Text-to-Speech, each one at its own time.

    python3 voice_he.py list                                                   # the Hebrew voices
    python3 voice_he.py VIDEO.mp4 HEBREW.srt OUT.mp4 --voice Umbriel [--part 5-5,9-10] [--small] [--turns SECONDS.txt] [--pause 0.3]

--words FILE.py: that file's spoken([texts]) says what the voice gets (the 3x3: ../../beginner-3x3/video/spoken_he.py), in place of the one here.
--one-take: each sentence is sent to Google once; one that must be faster is made faster here (ffmpeg, same pitch), not spoken again.
  Its pauses are cut to 0.25 s, and it ends 0.3 s before the next subtitle where 1.2 times as fast is enough.
OUT.m4a makes only the sound, as long as the video: for YouTube's Hebrew audio track.
--small: a full video's sound in under 7 MB, which the Drive connection takes.

Puts the Hebrew in place of the English sound; the pictures don't change. --part keeps only these subtitles (by number), for
a sample.
--turns: a file with the seconds at which turns begin, one a line (youtube.py of the 3x3 writes it). A sentence is then said
before them, up to 1.2 times as fast; one that is still too long is named, and speaks on: shorten it, or hold the picture longer.
--pause 0.3: names every sentence that has less quiet than this before the next one begins (measured in the sound itself);
such two sound as if they run into each other. It also names every sentence that is still spoken less than 0.1 s before the
next subtitle comes, so that the next one begins late. Shorten the first of the two.
A long sentence may push the next one up to a second; if that is not enough it is read a little faster (it says how
much, and stops above 1.35 times).
The key is a network secret of the cloud environment (host texttospeech.googleapis.com, header X-Goog-Api-Key), added to the
request on its way out: it is never in this script. On Boaz's computer it is in a file outside git and Drive, KEY_FILE below
(saved with tools/local-machine-remote-control/save-google-key.ps1; in WSL set GOOGLE_TTS_KEY_FILE to it). Never print it. Spoken sentences are kept in ~/.cache/bandaged-video, so nothing is
paid for twice. 30 seconds are about 350 characters; about 1 million a month are free (cloud.google.com/text-to-speech/pricing).
"""
import base64
import functools
import hashlib
import json
import os
import re
import runpy
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import wave
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import paid_voice
from srt_to_ytt import cues
ARGS = sys.argv[:]
from youtube import seconds       # (it changes sys.argv)
sys.argv = ARGS
from voice import CACHE, RATE, track

FFMPEG = os.environ.get("FFMPEG", "ffmpeg")
URL = "https://texttospeech.googleapis.com/v1/"
KEY_FILE = os.environ.get("GOOGLE_TTS_KEY_FILE") or os.path.expanduser("~/.config/cube-solutions/google-tts-key.txt")
FASTEST = 1.35
FAST_FOR_TURNS = 1.2
LATE = 1.0                    # a sentence may start this much late (s), when the one before it is long
LONG = []
SENT = []                     # characters sent to Google: what is billed
WORDS = None                  # --words
ONE_TAKE = False              # --one-take
LETTER = {"U": "יוּ", "D": "דִי", "F": "אֶף", "B": "בִּי", "L": "אֶל", "R": "אָר", "M": "אֶם", "E": "אִי", "S": "אֶס", "T": "טִי", "X": "אֶקס", "y": "וואי"}
SHORTER = [(r"הבא: שלב \d, ", "הבא: "), (r" במדריך הכתוב יש את כל התמונות\.", ""),       # subtitles with too little time to say
           (r"^שלב 2, לאט\. הצלב הלבן גמור\.$", "שלב 2, לאט."),
           (r"^תמונת הראי\. תכלת: פנויה\? קו דק: כמו בציור\? אדום: הכול ריק\?$", "תמונת הראי. תכלת, קו דק, אדום: מתאים?"),
           (r"^ארבע, המקור\. מסתכלים על כל", "ארבע, המקור: כל"), (r"^נעשה חיפוש אחד\.", "חיפוש אחד."), (r"^הבא, שלב 3: ", "הבא: "),
           (r"^הבא בתור, שלב 6: (.*) הקובייה נשארת הפוכה\.", r"הבא בתור: \1"),
           (r"^איזה מהשניים\? הסתכלו", "הסתכלו"),
           (r"^שום מקרה ירוק לא מתאים, בשום צד\? אז כחול, מקרה 9\. אריח עומד רק מסתובב\..*", "שום מקרה ירוק לא מתאים? אז כחול, מקרה 9. אריח עומד רק מסתובב."),
           (r"^עומד: מקרים 1 ו-2\. על הלבן: מקרים 3, 4 ו-5\.$", "עומד: אחת ושתיים. על הלבן: שלוש עד חמש."),
           (r"^(?:הוא שוכב )?לרוחב: מקרים 6 ו-7\. (?:שוכב )?על הצהוב: מקרה 8\.$", "לרוחב: שש ושבע. על הצהוב: שמונה."),
           (r"^רואים את הקובייה כ-3x3 גדולה\. קודם הצד הצהוב, אחריו שאר ה-3x3, ובסוף החלקים הקטנים\.$", "זו 3x3 גדולה. קודם הצהוב, אחריו שאר ה-3x3, ובסוף החלקים הקטנים."),
           (r"^קודם עוברים מהר על השלבים העיקריים\. אחר כך עוברים לאט על כל אחד מהם\.$", "קודם מהר על השלבים, אחר כך לאט."),
           (r"^אז יש בשכבה האמצעית קצה שנמצא במקום לא נכון\. מחזיקים אותו מלפנים מימין, ועושים פעם אחת את המהלכים ימינה\.$", "אז קצה בשכבה האמצעית לא במקומו. מחזיקים אותו מלפנים מימין, ועושים את המהלכים ימינה."),
           (r"^הוא יוצא למעלה\. אז מכניסים אותו למקומו\.$", "הוא יוצא, ואז נכנס למקומו."),
           (r"^עכשיו הצלב הלבן למעלה\. מסתכלים על ארבעת הקצוות הלבנים: באילו מהם הלבן למעלה\?$", "עכשיו הצלב הלבן: באילו קצוות הלבן למעלה?"),
           (r"^שניים, זה ליד זה: צורת L\. מחזיקים כך שהם מאחור ומשמאל\.$", "שניים, צורת L: מאחור ומשמאל."),
           (r"^הקצה הקדמי והאחורי גמורים\. מסובבים את הקובייה, כך ששני הקצוות האחרונים מלפנים ומאחור\.$", "הקצה הקדמי והאחורי גמורים. מסובבים את הקובייה: שני האחרונים מלפנים ומאחור."),
           (r"^הנה הלא נכונים בפאה הקדמית\. לא משנה איזה חלק של אותו צבע מגיע לאיזה מקום\.$", "הנה הלא נכונים בפאה הקדמית. לא משנה איזה חלק מאותו צבע מגיע לאן."),
           (r"^עכשיו הקובייה שלנו\. הפאה הכחולה: רק האמצע של שורה 2 לא נכון\.$", "הקובייה שלנו. בכחולה, רק אמצע שורה 2 לא נכון."),
           (r"^אין מרכז T כחול למעלה\. יש אחד בפאה השמאלית\. מסובבים את הקובייה, y': הפאה השמאלית עוברת לחזית\.$", "אין מרכז T כחול למעלה, יש בפאה השמאלית. מסובבים, y': השמאלית עוברת לחזית."),
           (r"^אין תכלת, אין קו דק ואין אדום\. אז אין עוד מה לבדוק\.$", "אין עוד מה לבדוק.")]
AFTER = {"'": " גֵרֵש", "2": " שתיים", "": ""}


def spoken(text):
    """The subtitle as it is said: moves and sizes in Hebrew words, no direction marks."""
    text = re.sub("[\u200e\u200f\u202a-\u202e]", "", text).replace("\n", " ")
    for a, b in SHORTER:
        text = re.sub(a, b, text)
    if WORDS:
        return WORDS((text,))[0]
    text = re.sub(r" \([a-z]+\)", "", text)                   # an English word shown only for the eye
    text = re.sub(r"\b3x3\b", "שלוש על שלוש", text)
    text = re.sub(r"\b5x5\b", "חמש על חמש", text)
    text = re.sub(r"\b6([abc])\b", lambda m: "שש " + {"a": "אֵיי", "b": "בִּי", "c": "סִי"}[m[1]], text)
    text = re.sub(r"(הקטנות) ([a-z]) ו-([a-z])\b", lambda m: f"{m[1]} {LETTER[m[2].upper()]} ו{LETTER[m[3].upper()]}", text)
    text = re.sub(r"(?<=הקטנה )([udfblr])\b(?!['2])|\b([udfblr])(?= ה?קט[נן])", lambda m: LETTER[(m[1] or m[2]).upper()], text)   # "small" is said once
    text = re.sub(r"(?<![A-Za-z])([UDFBLRMESTXy])(w?)(['2]?)(?![A-Za-z0-9])",
                  lambda m: LETTER[m[1]] + (" דאבל יוּ" if m[2] else "") + AFTER[m[3]], text)
    text = re.sub(r"(?<![A-Za-z])([udfblr])(['2]?)(?![A-Za-z0-9])", lambda m: LETTER[m[1].upper()] + " קטנה" + AFTER[m[2]], text)
    text = re.sub(r"\bw\b", "דאבל יוּ", text)
    text = re.sub(r"(?<![א-ת])(וה|[והבלכמש])-(?=[א-ת])", r"\1", text)          # ה-3x3 is said as one word
    assert not re.search("[A-Za-z]", text), text
    return text


def ask(path, body=None):
    text = body["input"]["text"] if body else ""             # without: only a question, free
    if text:
        paid_voice.allow(text)
    headers = {"Content-Type": "application/json"}
    if os.path.exists(KEY_FILE):                             # not in the cloud: there the key is added on the way out
        headers["X-Goog-Api-Key"] = open(KEY_FILE, encoding="utf-8").read().strip()
    r = urllib.request.Request(URL + path, json.dumps(body).encode() if body else None, headers)
    for wait in (15, 30, 60, 60, None):
        try:
            a = json.load(urllib.request.urlopen(r, timeout=60))
            if text:
                paid_voice.spoke(text, body["voice"]["languageCode"][:2] + " " + body["voice"]["name"].rsplit("-", 1)[-1])
            return a
        except urllib.error.HTTPError as e:
            if e.code != 429 or not wait:                    # 429: too many sentences in a minute, so wait
                raise SystemExit(f"Google says {e.code}: {e.read().decode()[:600]}")
            time.sleep(wait)


def speak(text, voice, speed=1.0):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, "he-" + hashlib.sha256(f"{voice}|{speed:.2f}|{text}".encode()).hexdigest()[:16] + ".wav")
    if not os.path.exists(path):
        SENT.append(len(text))
        a = ask("text:synthesize", {"input": {"text": text}, "voice": {"languageCode": "he-IL", "name": f"he-IL-Chirp3-HD-{voice}"},
                                    "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": RATE, "speakingRate": round(speed, 2)}})
        with open(path + f".{os.getpid()}", "wb") as f:       # whole or not at all
            f.write(base64.b64decode(a["audioContent"]))
        os.replace(f.name, path)
    with wave.open(path) as f:
        assert (f.getnchannels(), f.getsampwidth(), f.getframerate()) == (1, 2, RATE)
        return path, f.getnframes() / RATE


def shorter(path, pause=0.25):
    """The take without silence at its ends, and no pause longer than this."""
    out = path[:-4] + f"-p{pause}.wav"
    with wave.open(path) as f:
        data = f.readframes(f.getnframes())
    total = len(data) / 2 / RATE
    log = subprocess.run([FFMPEG, "-i", path, "-af", "silencedetect=-40dB:d=0.1", "-f", "null", "-"], capture_output=True, text=True).stderr
    starts = [max(0.0, float(x)) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)] + [total]
    keep, at = [], 0.0
    for a, b in zip(starts, ends):
        first, last = a < 0.02, b > total - 0.02
        room = 0.06 if first or last else pause
        if b - a > room:
            keep.append((at, a + (0 if first else room if last else room / 2)))
            at = b - (0 if last else room if first else room / 2)
    keep.append((at, total))
    with wave.open(out, "wb") as f:
        f.setparams((1, 2, RATE, 0, "NONE", ""))
        for a, b in keep:
            f.writeframes(data[2 * round(a * RATE):2 * round(b * RATE)])
        return out, f.getnframes() / RATE


def faster_here(path, speed):
    out = path[:-4] + f"-x{speed:.3f}.wav"
    if not os.path.exists(out):
        subprocess.run([FFMPEG, "-y", "-v", "error", "-i", path, "-af", f"atempo={speed:.3f}", "-ar", str(RATE), "-ac", "1", "-c:a", "pcm_s16le", out], check=True)
    with wave.open(out) as f:
        return out, f.getnframes() / RATE


def fitted(text, voice, room):
    speed = 1.0
    path, length = speak(text, voice)
    if ONE_TAKE:
        path, length = shorter(path)
    if ONE_TAKE and length > room:
        speed = length / room + 0.005
        if speed > FASTEST:
            LONG.append(f"too long ({length:.1f} s for {room:.1f} s), shorten it: {text}")
        return *faster_here(path, min(speed, FASTEST)), min(speed, FASTEST)
    while length > room:
        speed = max(speed + 0.03, speed * length / room)
        if speed > FASTEST:
            LONG.append(f"too long ({length:.1f} s for {room:.1f} s), shorten it: {text}")
            break
        faster = speak(text, voice, speed)
        if faster[1] < length:           # Google sometimes says the same words much slower: then the next speed
            path, length = faster
    return path, length, speed


def pauses(path, words_at):
    """(seconds of quiet before the next sentence, when that one begins, the sentence before it, how long this one is spoken after
    the next subtitle has come), from the finished sound."""
    with wave.open(path) as w:
        rate, step = w.getframerate(), w.getframerate() // 100
        a = memoryview(w.readframes(w.getnframes())).cast("h")
    loud = [max(map(abs, a[i:i + step])) > 300 for i in range(0, len(a) - step, step)]      # 100 a second
    for (_, words, _), (t, _, shown) in zip(words_at, words_at[1:]):
        begins = next(i for i in range(int(t * 100), len(loud)) if loud[i])
        ends = next(i for i in range(int(t * 100) - 1, 0, -1) if loud[i])
        yield (begins - ends - 1) / 100, begins / 100, words, (ends + 1) / 100 - shown


if __name__ == "__main__":
    if sys.argv[1] == "list":
        for v in ask("voices?languageCode=he-IL")["voices"]:
            print(v["name"], v["ssmlGender"])
        sys.exit()
    video, srt, out = sys.argv[1:4]
    voice = sys.argv[sys.argv.index("--voice") + 1]
    ONE_TAKE = "--one-take" in sys.argv
    if "--words" in sys.argv:
        WORDS = functools.cache(lambda t, f=runpy.run_path(sys.argv[sys.argv.index("--words") + 1])["spoken"]: f(list(t)))
    lines = list(cues(srt))
    TURNS = [float(x) for x in open(sys.argv[sys.argv.index("--turns") + 1])] if "--turns" in sys.argv else []
    PAUSE = float(sys.argv[sys.argv.index("--pause") + 1]) if "--pause" in sys.argv else 0
    parts = [(1, len(lines))]
    if "--part" in sys.argv:
        parts = [tuple(map(int, p.split("-"))) for p in sys.argv[sys.argv.index("--part") + 1].split(",")]
    said, words_at, cuts, at = [], [], [], 0.0
    for first, last in parts:
        start = lines[first - 1][0] / 1000 if "--part" in sys.argv else 0.0       # the whole video: also what is before the first words
        end = lines[last][0] / 1000 if last < len(lines) else seconds(video)
        with ThreadPoolExecutor(4) as pool:                      # read them all at normal speed first
            list(pool.map(lambda x: speak(spoken(x[2]), voice), lines[first - 1:last]))
        free = 0.0
        for n in range(first, last + 1):
            a = max(lines[n - 1][0] / 1000, free)
            until = lines[n][0] / 1000 + LATE if n < last else end
            words, turn = spoken(lines[n - 1][2]), next((t for t in TURNS if lines[n - 1][0] / 1000 < t < until), None)
            path, length, speed = fitted(words, voice, until - a - 0.15)
            quiet = lines[n][0] / 1000 - 0.3 if n < last else end
            if ONE_TAKE and a + length > quiet and speed < FAST_FOR_TURNS:
                path, length, speed = fitted(words, voice, max(quiet - a, length * speed / FAST_FOR_TURNS))
            if turn and a + length > turn and speed < FAST_FOR_TURNS:       # said before the turns, if that is not too fast
                path, length, speed = fitted(words, voice, max(turn - a, length * speed / FAST_FOR_TURNS))
            if turn and a + length > turn + 0.05:
                print(f"   speaks {a + length - turn:.1f} s into the turns: {words}")
            free = a + length + 0.15
            words_at.append((at + a - start, words, at + lines[n - 1][0] / 1000 - start))
            said.append((at + a - start, path))
            print(f"{n}: {length:.1f} s, {a - lines[n - 1][0] / 1000:.1f} s late, speed {speed:.2f}")
        cuts.append((start, end))
        at += end - start
    print("characters sent to Google:", sum(SENT))
    if LONG:
        sys.exit("\n".join(LONG))
    with tempfile.TemporaryDirectory() as d:
        track(said, at, os.path.join(d, "a.wav"))
        for quiet, when, words, over in pauses(os.path.join(d, "a.wav"), words_at):
            if PAUSE and over > -0.1:
                print(f"   the next subtitle comes too early, {over + 0.1:.2f} s must go: {words}")
            if quiet < PAUSE:
                print(f"   pause too short, {quiet:.2f} s at {int(when) // 60}:{when % 60:04.1f}, after: {words}")
        cut = ";".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]" for i, (a, b) in enumerate(cuts))
        join = "".join(f"[v{i}]" for i in range(len(cuts))) + f"concat=n={len(cuts)}:v=1:a=0[v]"
        picture = ["-vn"] if out.endswith(".m4a") else ["-map", "0:v", "-c:v", "copy"] if "--part" not in sys.argv else \
                  ["-filter_complex", cut + ";" + join, "-map", "[v]", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p"]
        subprocess.run([FFMPEG, "-y", "-v", "error", "-i", video, "-i", os.path.join(d, "a.wav"), *picture, "-map", "1:a",
                        "-af", "loudnorm=I=-16:TP=-1.5", *(["-ar", "24000", "-c:a", "aac", "-b:a", "36k"] if "--small" in sys.argv else ["-ar", "48000", "-c:a", "aac", "-b:a", "128k"]), "-metadata:s:a:0", "language=heb",
                        "-movflags", "+faststart", out], check=True)
    print(out, f"{at:.1f} s")
