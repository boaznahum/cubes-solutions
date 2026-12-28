"""The Hebrew clips of this app: one sound file for each line FILE.m4a|words of a list. Umbriel, made with tools/bandaged-5x5/video/voice_he.py's connection.

    python3 build/voice_he_clips.py LIST.txt OUTDIR      # in the cloud environment as it is (it has the key); on Boaz's computer in WSL, with PYTHONPATH, FFMPEG and GOOGLE_TTS_KEY_FILE as for voice_he.py

AAC, mono, 48 kbit/s, silence at the ends cut to 0.1 s, as the English clips (voice_clips.py). A file that is there already is kept: delete it for a new take.
A take that is clipped (loudness at the maximum) is made again, a little slower each time. CLIP_SPEED=0.9 speaks slower.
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


for name, words in lines:
    if (OUT / name).exists():
        print('kept', name)
        continue
    for k in range(8):
        rate, s = voice_clips.trimmed(voice_he.speak(words, 'Umbriel', round(SPEED - .02 * k, 2))[0])
        peak = max(map(abs, s))
        if 4000 < peak < 32000:
            break
    subprocess.run([voice_he.FFMPEG, '-y', '-v', 'error', '-f', 's16le', '-ar', str(rate), '-ac', '1', '-i', '-', '-c:a', 'aac', '-b:a', '48k', '-movflags', '+faststart', '-f', 'ipod',
                    str(OUT / (name + '.part'))], input=struct.pack(f'<{len(s)}h', *s), check=True)
    os.replace(OUT / (name + '.part'), OUT / name)
    print(f"{name} {len(s) / rate - .2:5.2f} s, take {k + 1}, peak {peak:5d}{'  <-- unusual' if not 4000 < peak < 32000 else ''}  {words}", flush=True)
