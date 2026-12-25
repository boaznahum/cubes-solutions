"""The clips that are still missing, as an order for tools/bandaged-5x5/video/voice_clips_job.sh: FILE.m4a|words|seconds of speech.
    python3 build/voice_order.py > voice/order.txt       (after node build/voice_list.mjs > voice/sentences.txt)
The seconds are the calm pace of the bandaged 5x5 app's clips, measured on its 141 clips: 0.32 + 0.191 a syllable + 0.40 a pause. Short sentences have none."""
import re
from pathlib import Path
VOICE = Path(__file__).resolve().parent.parent / 'voice'
speed = Path(__file__).with_name('voice_speed.py').read_text(encoding='utf-8')
ns = {'re': re, 'HE': False}
exec(re.search(r'^WORDS.*?(?=^def measure)', speed, re.S | re.M)[0], ns)      # the same count of syllables as there
for line in (VOICE / 'sentences.txt').read_text(encoding='utf-8').splitlines():
    name, _, words = line.split('\t')
    if not (VOICE / name).exists():
        n = ns['syllables'](words)
        print(f'{name}|{words}' + (f'|{.32 + .191 * n + .40 * len(re.findall(r"[.,:?!](?=\s)", words)):.1f}' if n > 5 else ''))
