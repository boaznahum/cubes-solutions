"""Another ear for the English clips: python3 build/voice_listen.py      Needs ffmpeg and `pip install pocketsphinx` (it brings its own English model, nothing else is loaded).
Which of all the app's sentences is it, for each clip? It must be its own one. This ear is a weak one: it says that the right sentence is there from beginning to end, not that it sounds good.
There is no Hebrew model in it: the Hebrew clips are heard by nobody but people."""
import re, subprocess, sys
from multiprocessing import Pool
from pathlib import Path
from pocketsphinx import Decoder, get_model_path
import voice_check

APP = Path(__file__).resolve().parent.parent
MORE = {'centre': 'S EH N T ER', 'centres': 'S EH N T ER Z', 'colour': 'K AH L ER', 'colours': 'K AH L ER Z', 'yahp': 'Y AA P', 'skairp': 'S K EH R P', 'grey': 'G R EY', 'anticlockwise': 'AE N T IY K L AA K W AY Z', "corners'": 'K AO R N ER Z'}
NUMBER = {'1': 'one', '2': 'two', '3': 'three', '4': 'four'}
words = lambda t: [NUMBER.get(w, w) for w in re.findall(r"[a-z']+|\d", t.lower())]
rows = voice_check.order()['en']
sentences = [' '.join(words(t)) for _, t in rows]
d = Decoder(lm=None, loglevel='FATAL')
for w, s in MORE.items():
    if d.lookup_word(w) is None: d.add_word(w, s, True)
unknown = {w for t in sentences for w in t.split() if d.lookup_word(w) is None}
if unknown: sys.exit(f'words without sounds: {unknown}')
d.add_jsgf_string('which', '#JSGF V1.0; grammar g; public <s> = ' + ' | '.join(sentences) + ' ;')


def hear(file, how):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', APP / 'voice' / file, '-af', 'adelay=300,apad=pad_dur=0.3', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    d.activate_search(how); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
    return re.sub(r'\(\d+\)', '', d.hyp().hypstr if d.hyp() else '')


def ear(f): return hear(f, 'which')


with Pool() as pool: heard = pool.map(ear, [f for f, _ in rows], 1)      # a copy of the ear on every processor
wrong = [(f, t, h) for (f, _), t, h in zip(rows, sentences, heard) if h != t]
for f, t, h in wrong: print(f'WRONG {f}: "{t}" is heard as "{h}"')
print(f'{len(rows) - len(wrong)} of {len(rows)} clips are heard as their own sentence'); sys.exit(bool(wrong))
