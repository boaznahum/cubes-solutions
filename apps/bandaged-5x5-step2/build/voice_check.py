"""Is every recorded clip good? python3 build/voice_check.py [--again]     Both languages; needs ffmpeg and numpy.
Wrong: no clip for a sentence, a clip without a sentence, silent, cut off at an end, clipped, too loud or too quiet beside the others, much too fast or slow, another pitch than the usual one.
--again: makes the wrong ones new, up to 8 times each, a little slower if they were fast, and keeps the best take. In the cloud, as build/voice_he_clips.py."""
import json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

APP = Path(__file__).resolve().parent.parent
AGAIN = '--again' in sys.argv
CLIPS = {'en': (APP.parents[1] / 'tools/bandaged-5x5/video/voice_clips.py', APP / 'voice'), 'he': (APP / 'build/voice_he_clips.py', APP / 'voice/he')}
sys.argv = sys.argv[:1]
import voice_speed  # noqa: E402   (its measure and syllables; it reads the clips' own list when it is imported)


def order():
    """{'en': [[file, spoken], ...], 'he': ...}, from build/voice_list.mjs"""
    lines = lambda *a: [x.split('\t') for x in subprocess.run(['node', 'build/voice_list.mjs', *a], cwd=APP, capture_output=True, check=True, text=True).stdout.splitlines() if x.strip()]
    return {lang: [[x[0], x[-1]] for x in lines(*a)] for lang, a in (('en', ()), ('he', ('he',)))}


def look(path, text, he):
    voice_speed.HE, voice_speed.VOICE = he, path.parent
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    length, speed, pitch = voice_speed.measure([path.name, text])
    n = len(x) // 320; loud = np.sqrt((x[:n * 320].reshape(n, 320) ** 2).mean(1)); voiced = loud[loud > .1 * loud.max()] if len(loud) else loud
    return {'length': length, 'speed': speed, 'pitch': pitch, 'peak': float(abs(x).max()), 'loud': float(20 * np.log10(np.sqrt((voiced ** 2).mean()) + 1e-9)), 'start': float(abs(x[:480]).max()), 'end': float(abs(x[-480:]).max()), 'long': voice_speed.syllables(text) > 5}


def faults(m, usual, text):
    """A cheer at the end (!) is slower and higher in every take, as it should be. English: a row of one-syllable words is slow by nature, so only much too slow counts."""
    speed, pitch, loud = usual; out = []; cheer = '!' in text
    if m['length'] < .35 or m['peak'] < .05: out.append('silent')
    if m['peak'] > .985: out.append('clipped')
    if max(m['start'], m['end']) > .06: out.append('cut off at an end')
    if m['long'] and not speed / (2 if cheer else 1.55) < m['speed'] < speed * 1.2: out.append(f"{m['speed']:.1f} syllables a second")
    if m['pitch'] and not cheer and not pitch / 1.32 < m['pitch'] < pitch * 1.32: out.append(f"{m['pitch']:.0f} Hz")
    if abs(m['loud'] - loud) > 5: out.append(f"{m['loud'] - loud:+.0f} dB")
    return out


def sound(clip): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)


def site():
    """The clips that are on the site already, and so heard: of these only a silent or a clipped one counts; the number of those that are unusual is printed. A new clip must be like the others in everything."""
    names = subprocess.run(['git', 'ls-tree', '-r', '--name-only', 'origin/main', 'voice/'], cwd=APP, capture_output=True, text=True).stdout.split(); return {APP / n for n in names}


SITE = site()


def known(clip, m): return ['silent or clipped'] if m['length'] < .12 or not .05 < m['peak'] <= .985 else []


if __name__ == '__main__':
    bad = 0
    for lang, rows in order().items():
        if not any(CLIPS[lang][1].glob('*.m4a')): print(f'{lang}: no clips yet'); continue
        tool, folder = CLIPS[lang]; he = lang == 'he'
        lost = {f.name for f in folder.glob('*.m4a')} - {f for f, _ in rows} - set(json.loads((folder / 'index.json').read_text()).values()); gone = [t for f, t in rows if not (folder / f).exists()]
        there = [(f, t) for f, t in rows if (folder / f).exists()]
        with ThreadPoolExecutor(4) as four: got = dict(zip([f for f, _ in there], four.map(lambda x: look(folder / x[0], x[1], he), there)))
        usual = [np.median([m[k] for m in got.values() if k != 'speed' or m['long']]) for k in ('speed', 'pitch', 'loud')]
        print(f"{lang}: {len(got)} clips; usual {usual[0]:.1f} syllables a second, {usual[1]:.0f} Hz, {usual[2]:.0f} dB; all together {sum(m['length'] for m in got.values()):.0f} s; no clip {gone}; no sentence {sorted(lost)}"); bad += len(gone) + len(lost)
        print(f"  on the site, unusual but heard already: {sum(bool(faults(got[f], usual, t)) for f, t in there if folder / f in SITE)}")
        for f, text in rows:
            if f not in got or not (why := known(folder / f, got[f]) if folder / f in SITE else faults(got[f], usual, text)): continue
            best, took = (len(why), 0), 0
            if AGAIN:
                for k in range(8):
                    with tempfile.TemporaryDirectory() as d:
                        d = Path(d); (d / 'list').write_text(f'{f}|{text}\n' if he else f'{f}\t{text}\t{text}\n', encoding='utf-8'); slow = got[f]['long'] and got[f]['speed'] > usual[0] * 1.15
                        subprocess.run(['python3', tool, d / 'list', d / 'out'], env={**os.environ, 'CLIP_SPEED': str(round(1 - .03 * k, 2) if slow else 1)}, check=True, capture_output=True)
                        new = d / 'out' / f; now = faults(look(new, text, he), usual, text); took = k + 1
                        if len(now) < best[0]: best = (len(now), k); why = now; (folder / f).write_bytes(new.read_bytes())
                        if not now: break
            print(f"  {'WRONG' if why else 'ok, new'} {f} {', '.join(why)} {f'({took} takes)' if took else ''} {text}", flush=True); bad += bool(why)
    print(f'{bad} wrong' if bad else 'all right'); sys.exit(bad > 0)
