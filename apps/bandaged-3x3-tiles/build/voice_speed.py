"""How fast and how high a recorded clip speaks: measure([file, text]) gives its length, syllables a second and pitch. For voice_check.py, which says what is wrong. Needs ffmpeg and numpy."""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

VOICE = Path(__file__).resolve().parent.parent / 'voice'
HE = sys.argv[1:2] == ['he']
if HE: sys.argv.pop(1); VOICE /= 'he'
WORDS = 'zero one two three four five six seven eight nine ten eleven'.split()


def syllables(text):
    if HE: return len(re.findall('[א-ת]', text)) / 2      # the texts have no vowel points: about two letters for a syllable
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
