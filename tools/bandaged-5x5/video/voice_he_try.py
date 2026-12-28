"""How long is a Hebrew sentence when it is spoken? To choose the shortest good wording before it goes into the subtitles.

    python3 voice_he_try.py "sentence one" "sentence two" ...       # seconds of each, read by Umbriel; | = new line, as in hebrew.txt

It uses voice_he.py: the same words for moves, the same kept sentences, so a chosen one is not paid for again.
"""
import sys

WORDS = sys.argv[1:]
if not WORDS:
    sys.exit(__doc__)
sys.argv = sys.argv[:1] + ["-"]             # voice_he.py brings in youtube.py, which reads the command line
import voice_he as V  # noqa: E402

for text in WORDS:
    print(f"{V.speak(V.spoken(text.replace('|', chr(10))), 'Umbriel')[1]:.1f} s  {text}")
print("characters sent to Google:", sum(V.SENT))
