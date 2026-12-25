"""The speed and the pitch of the recorded clips: python3 build/voice_speed.py [he] [part of a sentence or file name ...]
One voice at one speed (Boaz, 2026-12-24): a sentence much faster than the others needs a new take. Needs ffmpeg and numpy.
he: the Hebrew clips, which nobody can check by listening on Windows: also those much slower than the others."""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

VOICE = Path(__file__).resolve().parent.parent / 'voice'
HE = sys.argv[1:2] == ['he']
if HE: sys.argv.pop(1); VOICE /= 'he'
WORDS = 'zero one two three four five six seven eight nine ten eleven'.split()


def syllables(text):
    if HE: return len(re.findall('[\u05b1-\u05bb]|\u05d5\u05bc', text)) + len(re.findall('[A-Za-z]', text)) + 2 * len(re.findall("['2]", text))      # the text with all its points: a sign for each vowel (not the sheva)
    text = re.sub(r'\b\d+\b', lambda m: WORDS[int(m[0])] if int(m[0]) < 12 else m[0], text)
    return sum(max(1, len(re.findall('[aeiouy]+', re.sub(r'(?<![aeiouyl])e$|(?<=[^td])ed$|(?<=[^sxz])es$', '', w.lower())))) for w in re.findall("[A-Za-z']+", text))


def measure(row):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', VOICE / row[0], '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    n = len(x) // 320
    loud = np.sqrt((x[:n * 320].reshape(n, 320) ** 2).mean(1))
    on = np.flatnonzero(loud > .03 * np.percentile(loud, 95))
    gaps = np.diff(on)
    length = (on[-1] - on[0] + 1) * .02
    speech = length - gaps[gaps > 8].sum() * .02          # without the pauses
    pitch = []
    for i in range(0, len(x) - 1024, 512):
        w = x[i:i + 1024] * np.hanning(1024)
        if (w ** 2).mean() < 1e-4: continue
        a = np.fft.irfft(np.abs(np.fft.rfft(w, 4096)) ** 2)[:400]
        k = 40 + a[40:250].argmax()
        if a[k] > .45 * a[0]: pitch.append(16000 / k)
    return length, syllables(row[1]) / speech, np.median(pitch) if pitch else 0


if HE:
    points = json.loads(subprocess.run(['node', '--input-type=module', '-e', "import { he } from './src/he.js'; import fs from 'node:fs'; console.log(JSON.stringify(Object.fromEntries(Object.keys(JSON.parse(fs.readFileSync('voice/he/index.json'))).map(t => [t, he(t)]))))"], cwd=VOICE.parents[1], capture_output=True, check=True).stdout)
    rows = [[f, points[t]] for t, f in json.loads((VOICE / 'index.json').read_text(encoding='utf-8')).items()]
else:
    rows = [line.split('\t')[:2] for line in (VOICE / 'sentences.txt').read_text(encoding='utf-8').splitlines()]
with ThreadPoolExecutor(8) as pool: got = list(pool.map(measure, rows))
usual = np.median([g[1] for g, r in zip(got, rows) if syllables(r[1]) > 5])
print(f'usual speed: {usual:.1f} syllables a second')
for (length, speed, pitch), (name, text) in sorted(zip(got, rows), key=lambda t: -t[0][1]):
    if any(a in text or a in name for a in sys.argv[1:]) if len(sys.argv) > 1 else syllables(text) > 5 and (speed > 1.2 * usual or HE and speed < usual / 1.25):
        print(f'{speed:.1f} a second  {length:.2f} s  {pitch:.0f} Hz  {name}  {text}')
