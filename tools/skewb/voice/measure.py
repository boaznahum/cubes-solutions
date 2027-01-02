"""Speed, pitch and length of the Skewb app's clips that git does not have yet, or of the named ones:   python3 tools/skewb/voice/measure.py [FILE.m4a ...]
Which new clips are slow or high? Then again.py makes those again."""
import subprocess, sys
from pathlib import Path
names, sys.argv = set(sys.argv[1:]), sys.argv[:1]
APP = Path(__file__).resolve().parents[3] / 'apps/skewb'; sys.path.insert(0, str(APP / 'build'))
import voice_check as v  # noqa: E402
new = set(subprocess.run(['git', 'ls-files', '-o', 'voice'], cwd=APP, capture_output=True, text=True).stdout.split())
for lang, clips in v.order().items():
    for f, text in clips:
        if f in names or not names and f"voice/{'he/' if lang == 'he' else ''}{f}" in new:
            m = v.look(v.CLIPS[lang][1] / f, text, lang == 'he'); print(f"{lang} {f} {m['speed']:.1f} syllables a second, {m['pitch']:.0f} Hz, {m['length']:.1f} s  {text[:60]}")
