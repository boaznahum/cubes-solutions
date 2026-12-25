"""The Hebrew clips of this app: one sound file for each line FILE.m4a|words of a list. Umbriel, made with tools/bandaged-5x5/video/voice_he.py's connection.

    python3 build/voice_he_clips.py LIST.txt OUTDIR      # on Boaz's computer in WSL, with PYTHONPATH, FFMPEG and GOOGLE_TTS_KEY_FILE as for voice_he.py

AAC, mono, 48 kbit/s, silence at the ends cut to 0.1 s, as the English clips (voice_clips.py). A file that is there already is kept: delete it for a new take.
CLIP_SPEED=0.9 speaks slower. Files named A-01, A-02 ... are a sample: they are also joined to OUTDIR/A.mp3 and so on, with a second between them.
"""
import os
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

LIST, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
SPEED = float(os.environ.get('CLIP_SPEED', '1'))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools/bandaged-5x5/video'))
import voice_clips  # noqa: E402
import voice_he  # noqa: E402

voice_he.CACHE = tempfile.mkdtemp()                         # always a new take, and the videos' own sounds stay as they are
OUT.mkdir(parents=True, exist_ok=True)
lines = [x.split('|') for x in LIST.read_text(encoding='utf-8').splitlines() if x.strip()]
assert all(len(x) == 2 and x[0].endswith('.m4a') for x in lines) and len({x[0] for x in lines}) == len(lines)
joined = {}


def ffmpeg(rate, s, out, *how):
    subprocess.run([voice_he.FFMPEG, '-y', '-v', 'error', '-f', 's16le', '-ar', str(rate), '-ac', '1', '-i', '-', *how, str(out)], input=struct.pack(f'<{len(s)}h', *s), check=True)


for name, words in lines:
    sample = name[1:2] == '-'
    if (OUT / name).exists() and not sample:
        print('kept', name)
        continue
    rate, s = voice_clips.trimmed(voice_he.speak(words, 'Umbriel', SPEED)[0])
    ffmpeg(rate, s, OUT / name, '-c:a', 'aac', '-b:a', '48k', '-movflags', '+faststart', '-f', 'ipod')
    if sample:
        joined.setdefault(name[0], []).extend([*s, *[0] * rate])
    peak = max(map(abs, s))
    print(f"{name} {len(s) / rate - .2:5.2f} s, peak {peak:5d}{'  <-- unusual' if not 5000 < peak < 32000 else ''}  {words}", flush=True)
for v, s in joined.items():
    ffmpeg(rate, s, OUT / f'{v}.mp3', '-b:a', '96k')
