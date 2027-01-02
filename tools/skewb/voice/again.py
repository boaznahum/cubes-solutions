"""Makes some clips of the Skewb app again and keeps the take nearest to the usual voice:   python3 tools/skewb/voice/again.py [en=4.9] [he=5.4] FILE.m4a ...
en=, he=: the speed to aim for, in syllables a second. build/voice_check.py --again repairs every clip that it calls wrong; this one only those that are named: slow new clips move the usual speed, and then good old clips look too quick.
In the cloud, as build/voice_he_clips.py. Six takes of each, three clips at a time. Then build/voice_check.py."""
import subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
args, sys.argv = sys.argv[1:], sys.argv[:1]
APP = Path(__file__).resolve().parents[3] / 'apps/skewb'; sys.path.insert(0, str(APP / 'build'))
import voice_check as v  # noqa: E402
AIM = {'en': 4.9, 'he': 5.4, **{a.split('=')[0]: float(a.split('=')[1]) for a in args if '=' in a}}; HZ = {'en': 130, 'he': 122}


def one(job):
    lang, name, text = job; maker, folder = v.CLIPS[lang]; takes = []
    with tempfile.TemporaryDirectory() as d:
        for k in range(6):
            d1 = Path(d) / str(k); d1.mkdir(); (d1 / 'list').write_text(f'{name}|{text}\n' if lang == 'he' else f'{name}\t{text}\t{text}\n', encoding='utf-8')
            subprocess.run([sys.executable, maker, d1 / 'list', d1 / 'out'], capture_output=True, text=True); new = d1 / 'out' / name
            if new.exists(): takes.append((lang, name, text, new.read_bytes(), new.suffix))
    return takes


order = v.order(); jobs = [(lang, f, t) for lang, l in order.items() for f, t in l if f in args]
with ThreadPoolExecutor(3) as pool: all_takes = list(pool.map(one, jobs))
with tempfile.TemporaryDirectory() as d:
    for takes in all_takes:      # measured one after the other: voice_speed keeps its language in one place
        best = None
        for k, (lang, name, text, data, _) in enumerate(takes):
            p = Path(d) / str(k) / name; p.parent.mkdir(exist_ok=True); p.write_bytes(data); m = v.look(p, text, lang == 'he'); far = abs(m['speed'] / AIM[lang] - 1) * 2 + abs(m['pitch'] / HZ[lang] - 1)
            if max(m['start'], m['end']) < .05 and m['peak'] < .98 and (best is None or far < best[0]): best = (far, p.read_bytes(), m)
        if best: (v.CLIPS[lang][1] / name).write_bytes(best[1]); print(f"{lang} {name} {best[2]['speed']:.1f} syllables a second, {best[2]['pitch']:.0f} Hz  {text[:60]}", flush=True)
        else: print(f'WRONG: no good take: {takes[:1]}'[:200])
