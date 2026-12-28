"""The English clips as loud as the Hebrew ones, without making the voice anew.   python3 build/voice_level.py [FILE.m4a ...]

Without files: all English clips get the difference of the two medians (LUFS, EBU R128); less than half a unit: nothing is done, so a second run changes nothing.
With files: only these, for clips made later: each new one comes from voice_clips.py about 5 units too quiet. They get 4.8.
Peaks stay below -1 dB: the few clips that would go over are held lower, until the finished file is right (the format adds a little). AAC, mono, 48 kbit/s, as before."""
import os, re, statistics, subprocess, sys  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
VOICE = Path(__file__).resolve().parents[1] / 'voice'
USUAL, HIGHEST = 4.8, -1


def level(f):
    """-> (loudness, highest peak)"""
    t = subprocess.run(['ffmpeg', '-nostats', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    t = t[t.rindex('Summary:'):]
    return float(re.search(r'I:\s+(\S+)', t)[1]), float(re.search(r'Peak:\s+(\S+)', t)[1])


def raised(f, by, limit=-2):
    """Louder by that much. Where the sound would go over the limit, it is turned down smoothly for some milliseconds."""
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', '24000', '-'], capture_output=True, check=True).stdout, np.float32) * 10 ** (by / 20)
    near = 120; pad = np.pad(np.minimum(1, 10 ** (limit / 20) / np.maximum(abs(x), 1e-9)), near, mode='edge')      # 5 ms on each side
    low = np.lib.stride_tricks.sliding_window_view(pad, 2 * near + 1).min(1)
    down = np.convolve(np.pad(low, near, mode='edge'), np.hanning(2 * near + 3)[1:-1] / np.hanning(2 * near + 3).sum(), 'valid')
    new = f.with_suffix('.new.m4a')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '24000', '-ac', '1', '-i', '-', '-c:a', 'aac', '-b:a', '48k', '-movflags', '+faststart', new], input=(x * down).astype(np.float32).tobytes(), check=True)
    if level(new)[1] > HIGHEST:
        return raised(f, by, limit - .5)
    os.replace(new, f)


def show(what, l):
    print(f'{what}: {len(l)} clips, median {statistics.median(x for x, _ in l):.1f} LUFS, highest peak {max(p for _, p in l):.1f} dB')


with ThreadPoolExecutor(4) as pool:
    english, hebrew = sorted(VOICE.glob('*.m4a')), sorted(VOICE.glob('he/*.m4a'))
    en, he = list(pool.map(level, english)), list(pool.map(level, hebrew)); show('English', en); show('Hebrew', he)
    by, todo = USUAL, [VOICE / a for a in sys.argv[1:]]
    if not todo:
        by, todo = round(statistics.median(x for x, _ in he) - statistics.median(x for x, _ in en), 1), english
        if by < .5:
            sys.exit('nothing to do')
    list(pool.map(lambda f: raised(f, by), todo)); print(f'{len(todo)} clips louder by {by} dB'); show('English now', list(pool.map(level, english)))
