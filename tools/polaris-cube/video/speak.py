"""The English voice of the clips of moves.py (#120): the same pictures, held still longer where the voice needs time.

    python3 speak.py                                   # checks the sentences and prints them beside their moves; no sound, no cost
    python3 speak.py corner SILENT.mp4 OUT.mp4         # makes the clip with the voice, and OUT.srt with the same words
    python3 speak.py corner SILENT.mp4 OUT.mp4 VOICE   # the same with the sentences in the folder VOICE: nothing is spoken anew
    python3 speak.py --voice VOICE                     # puts the sentences of all clips in the folder VOICE, for another computer

SAY: (seconds in the silent clip, sentence); "" = nothing is said, but the clip goes on from there only now. Where the picture has a text, the voice reads exactly that text and begins with
it: check() stops if not. Where it has none (the start, the end), the sentence is in the .srt only. No move gets slower:
a clip only stands still longer at the end of a rest before the next sentence. The voice: ../../bandaged-5x5/video/voice.py;
every sentence is kept there, so it is paid for once.
"""
import hashlib
import os
import re
import subprocess
import sys
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import moves as M  # noqa: E402

VOICE = "Umbriel"
GAP = 0.35                                 # seconds of silence after a sentence, at least
END = 0.8                                  # and after the last one

OPEN = "Twist all 8 corners half a click, anticlockwise"
CLOSE = "Twist the corners back, clockwise"
FOUR = ["Right down", "Left down", "Right up", "Left up"]
SAY = {
    "corner": [(0.0, "A turn of the full corner: half of the puzzle goes round."),
               (0.8, "Twist all 8 corners half a click, anticlockwise."),
               (3.0, "Right down: the full corner turns one click, anticlockwise."),
               (5.2, "Twist the corners back, clockwise."),
               (7.4, "The orange star came from the top to the front.")],
    "stars": [(0.0, "The star algorithm, on a solved cube."), (1.0, OPEN + ".")]
             + [(3.2 + 2.2 * i, w + ".") for i, w in enumerate(FOUR)]
             + [(12.0, "Turn the whole cube half way round.")]
             + [(15.1 + 2.2 * i, w + ".") for i, w in enumerate(FOUR)]
             + [(23.9, CLOSE + "."),
                (26.1, "Three stars have changed places. The white star is on the orange face, and the yellow star is on the white face."),
                (26.5, ""),                # the tour begins only when that is said
                (29.6, "The orange star is on the yellow face."),
                (32.8, "Every corner is in its place.")],
    "elevator": [(0.0, "The elevator takes a leaf from the source corner, at the upper left of the blue star, "
                       "to the target corner, at the lower right."),
                 (0.5, "Up and Down turn the rotation corner, at the top back right."),
                 (1.0, OPEN + "."), (3.2, "Up."), (5.4, "Twist the source corner, one click anticlockwise."), (7.4, "Down."),
                 (9.6, CLOSE + "."),
                 (11.8, "The white-blue leaf is at the target corner now."),
                 (12.2, "Apart from that, only the source corner has changed.")],
}


def check(clip):
    """Every text in the picture is read, word for word, when it comes. Returns the script's frames."""
    line = M.frames(clip)[0]
    said = {round(t * M.FPS): s for t, s in SAY[clip]}
    assert list(said) == sorted(said) and len(said) == len(SAY[clip])
    for f, (_, text) in enumerate(line):
        if text and text != line[f - 1][1]:
            assert said.get(f, "").rstrip(".") == text, (clip, f / M.FPS, text, said.get(f))
    for f, s in said.items():
        assert not s or line[f][1] in ("", s.rstrip(".")), (clip, f, s)
    return line


def plan(line, said):
    """said = [(frame in the silent clip, length in seconds)]. Returns ([silent frame for each new frame], [start in seconds])."""
    order, starts = list(range(len(line))), []
    extra = {}                             # silent frame: how many times more it is shown
    shift = 0
    for i, (f, length) in enumerate(said):
        starts.append((f + shift) / M.FPS)
        last = i + 1 == len(said)
        until = len(line) if last else said[i + 1][0]
        need = int(np.ceil((length + (END if last else GAP if length else 0)) * M.FPS)) - (until - f)
        if need > 0:
            hold = until - 1
            assert last or line[hold][0] == line[hold - 1][0], f"the picture moves at {hold / M.FPS:.2f} s: no hold there"
            extra[hold] = need
            shift += need
    return [g for g in order for _ in range(1 + extra.get(g, 0))], starts


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def sentence(s, folder=None):
    """(the wav file of a sentence, its length). With a folder: only from there. A long silence before the first word is cut off."""
    if not folder:
        sys.path.insert(0, os.path.join(HERE, "..", "..", "bandaged-5x5", "video"))
        import voice
        spoken, _ = voice.speak(s, VOICE)
        with wave.open(spoken) as f:
            rate, x = f.getframerate(), np.frombuffer(f.readframes(f.getnframes()), "<i2")
        first = int(np.nonzero(np.abs(x.astype(int)) > 400)[0][0])
        x = x[first - rate // 20:] if first > rate // 2 else x
        folder = os.path.join(os.path.dirname(spoken), "polaris")
        os.makedirs(folder, exist_ok=True)
        with wave.open(name(s, folder), "wb") as f:
            f.setparams((1, 2, rate, 0, "NONE", ""))
            f.writeframes(x.tobytes())
    with wave.open(name(s, folder)) as f:                  # not there: it stops
        return name(s, folder), f.getnframes() / f.getframerate()


def name(s, folder):
    return os.path.join(folder, hashlib.sha256(s.encode()).hexdigest()[:16] + ".wav")


def make(clip, silent, out, folder=None, crf=13):
    sys.path.insert(0, os.path.join(HERE, "..", "..", "bandaged-5x5", "video"))
    import voice
    assert not os.path.exists(out) and os.path.abspath(silent) != os.path.abspath(out), "nothing is overwritten"
    line = check(clip)
    sound = [sentence(s, folder) if s else (None, 0) for _, s in SAY[clip]]
    order, starts = plan(line, [(round(t * M.FPS), n) for (t, _), (_, n) in zip(SAY[clip], sound)])
    for (_, s), a, (_, n), b in zip(SAY[clip], starts, sound, starts[1:] + [len(order) / M.FPS]):
        assert a + n < b or not s, s
        print(f"{a:6.2f} - {a + n:6.2f}  (next {b:6.2f})  {s}")
    wav = out + ".wav"
    voice.track([(a, p) for a, (p, _) in zip(starts, sound) if p], len(order) / M.FPS, wav)
    info = subprocess.run(["ffmpeg", "-hide_banner", "-i", silent], capture_output=True, text=True).stderr
    w, h = map(int, re.search(r"Video:.*? (\d{3,})x(\d{3,})", info).groups())
    size = w * h * 3 // 2
    read = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", silent, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
    write = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{w}x{h}", "-r", str(M.FPS), "-i", "-",
                              "-i", wav, "-c:v", "libx264", "-crf", str(crf), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                              "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    at, data = -1, b""
    for g in order:
        while at < g:
            data, at = read.stdout.read(size), at + 1
            assert len(data) == size, f"the silent clip ends at frame {at}, the script has {len(line)}"
        write.stdin.write(data)
    assert not read.stdout.read(1), "the silent clip is longer than the script"
    write.stdin.close()
    assert write.wait() == 0 and read.wait() == 0, "ffmpeg"
    os.remove(wav)
    with open(os.path.splitext(out)[0] + ".srt", "w", encoding="utf-8", newline="\n") as f:
        for i, ((_, s), a, (_, n)) in enumerate([x for x in zip(SAY[clip], starts, sound) if x[0][1]], 1):
            f.write(f"{i}\n{stamp(a)} --> {stamp(a + n)}\n{s}\n\n")
    compare(line, order, silent, out)


def compare(line, order, silent, out, w=960, h=540):
    """Every new frame against its frame of the silent clip: mean difference, of 255."""
    def read(path):
        return subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                stdout=subprocess.PIPE).stdout
    a, b, at, worst, n = read(silent), read(out), -1, 0, w * h * 3
    for g in order:
        while at < g:
            old, at = np.frombuffer(a.read(n), np.uint8).astype(np.int16), at + 1
        new = np.frombuffer(b.read(n), np.uint8).astype(np.int16)
        worst = max(worst, float(np.abs(old - new).mean()))
    assert not b.read(1), "too many frames"
    held = len(order) - len(line)
    print(f"{out}: {len(order) / M.FPS:.1f} s, {held / M.FPS:.1f} s of it stands still longer; each frame as in the silent clip, at most {worst:.2f} of 255")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--voice"]:
        import shutil
        os.makedirs(sys.argv[2], exist_ok=True)
        for s in sorted({s for said in SAY.values() for _, s in said if s}):
            shutil.copy(sentence(s)[0], sys.argv[2])
    elif len(sys.argv) in (4, 5):
        make(*sys.argv[1:])
    else:
        for name in SAY:
            check(name)
            print(f"{name}: ok, {sum(len(s) for _, s in SAY[name])} characters")
            for t, s in SAY[name]:
                print(f"  {t:5.1f} s  {s}")
