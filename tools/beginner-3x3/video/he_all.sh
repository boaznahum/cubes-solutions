#!/bin/bash
# The Hebrew voice of the parts, all at once, over the English sound (no video needed).
#     bash he_all.sh OUT part2-step1-v2 part3-step2-v2 ...     # OUT/PART.m4a, subtitles, .turns.txt and .log; then it names the sentences that are too long
OUT=$(realpath "$1"); shift; cd "$(dirname "$0")" || exit 1; HERE=$PWD
one() {
  python3 -c "
import youtube as Y
o, p = '$OUT', '$1'
n, t, s = Y.timed(p); Y.subtitles(o, p, s, n); Y.turns_file(o, p, Y.turns(p))" > /dev/null
  (cd ../../bandaged-5x5/video && timeout 600 python3 voice_he.py "$HERE/sound/$1.m4a" "$OUT/$1.he.srt" "$OUT/$1.m4a" --voice Umbriel --one-take --words "$HERE/spoken_he.py" --turns "$OUT/$1.turns.txt" --pause 0.3) > "$OUT/$1.log" 2>&1
}
for p in "$@"; do one "$p" & done; wait
for p in "$@"; do echo "== $p"; grep -E "into the turns|too short|too early|too long|Error|characters|m4a|speed 1\.[2-9]" "$OUT/$p.log"; done
