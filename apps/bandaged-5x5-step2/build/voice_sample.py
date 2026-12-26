"""Some recorded sentences one after the other, in one file to listen to: python3 build/voice_sample.py OUT.m4a "sentence" "sentence" ...      Needs ffmpeg."""
import json, subprocess, sys, tempfile
from pathlib import Path

VOICE = Path(__file__).resolve().parent.parent / 'voice'
index, out, say = json.loads((VOICE / 'index.json').read_text(encoding='utf-8')), sys.argv[1], sys.argv[2:]
missing = [t for t in say if t not in index]
if missing or not say:
    sys.exit(f'no clip: {missing}')
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.6', f'{d}/gap.wav'], check=True)
    names = []
    for n, t in enumerate(say):
        subprocess.run(['ffmpeg', '-v', 'error', '-i', VOICE / index[t], '-ar', '24000', '-ac', '1', f'{d}/{n}.wav'], check=True)
        names += [f"file '{d}/{n}.wav'", f"file '{d}/gap.wav'"]
    Path(d, 'l').write_text('\n'.join(names))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{d}/l', '-c:a', 'aac', '-b:a', '96k', out], check=True)
