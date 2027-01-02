#!/bin/bash
# More voice clips for the step 2 app, all in one go, on Boaz's computer in Git Bash:
#     bash voice_clips_job.sh NEW.txt "ZIP NAME.zip"
# NEW.txt has a line for each new clip: FILE.m4a|what is spoken. Makes the clips (voice_clips.py, in WSL), lets Windows listen to all clips so far
# (voice_clips_hear.ps1), and only if every new one is heard right: zips the new ones and copies the zip to Drive. It never writes over a zip.
# A new clip that isn't heard right gets a new, slightly slower take, up to five times. Calmer and slower: CLIP_SPEED=0.9 bash voice_clips_job.sh ...
# New takes of clips that exist: REPLACE=1 before bash. FILE.m4a|words|4.1 asks for about 4.1 seconds of speech.
# Another app has its own folder: APP_VOICE=beginner-3x3-app-voice before bash. A single move ("B prime.", "small U W 2.") that Windows still mishears after all
# rounds doesn't stop the job: its first take is used, and it is named at the end.
# NO_ZIP=1 before bash stops before the zip: look at the pace first (voice_pace.py), then run it again without NO_ZIP.
set -euo pipefail
NEW=$(realpath "$1"); ZIP=$2
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=$(cd "$HERE/../../../../not-worktrees/video-output" && pwd)/${APP_VOICE:-step2-app-voice}; mkdir -p "$OUT"
KEEP="/g/My Drive/Puzzles/Cubic-Solvig/My-Videos-ai/Bandaged Cube/Temp, not for YouTube/Needed by the tools, keep"
[ -d "$KEEP" ] || { echo "Drive isn't there: $KEEP"; exit 1; }
[ ! -e "$OUT/$ZIP" ] && [ ! -e "$KEEP/$ZIP" ] || { echo "is there already: $ZIP"; exit 1; }
A=$OUT/all; rm -rf "$A/first"; mkdir -p "$A/clips" "$A/wav" "$A/first"
tr -d '\r' < "$NEW" | awk -F'|' 'NF == 2 || NF == 3 {for (i = 1; i <= NF; i++) gsub(/^ +| +$/, "", $i); print $1 "\t" $2 "\t" $2 (NF == 3 ? "\t" $3 : "")}' > "$A/new.txt"
[ "$(wc -l < "$A/new.txt")" = "$(grep -c . "$NEW")" ] || { echo "a line of $1 isn't FILE.m4a|words or FILE.m4a|words|seconds"; exit 1; }
touch "$A/sentences.txt"
if [ "${REPLACE:-}" = 1 ]; then          # the old takes are kept, in all/old
  mkdir -p "$A/old"
  while IFS=$'\t' read -r name _; do if [ -e "$A/clips/$name" ]; then mv "$A/clips/$name" "$A/old/$(date +%Y%m%d-%H%M%S)-$name"; fi; done < "$A/new.txt"
fi
awk -F'\t' 'FILENAME == ARGV[1] {seen[$1] = 1; next} !($1 in seen) {print $1 "\t" $2 "\t" $3}' "$A/sentences.txt" "$A/new.txt" > "$A/add.txt"
cat "$A/add.txt" >> "$A/sentences.txt"; rm "$A/add.txt"
[ -s "$A/sentences.txt" ] || { echo "no sentences to listen to"; exit 1; }
for round in 1 2 3 4 5 6; do
speed=$(awk -v s="${CLIP_SPEED:-1}" -v r=$round 'BEGIN {print s - 0.03 * (r - 1)}')    # the same speed often gives the same take
wsl.exe -d Ubuntu-24.04 -- bash -s <<X
wslof() { echo "\$1" | sed -E 's#^/([a-z])/#/mnt/\1/#'; }
A=\$(wslof '$A'); V=\$(dirname "\$(dirname "\$A")"); L=\$V/bandaged-5x5/wsl-lib
cd "\$(wslof '$HERE')"
export PAID_VOICE=${PAID_VOICE:-} CLIP_SPEED=$speed PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=\$L:\$V/wsl-voice FFMPEG=\$(ls \$L/imageio_ffmpeg/binaries/ffmpeg-linux* | head -1)
export GOOGLE_TTS_KEY_FILE=/mnt/c/Users/boazn/.config/cube-solutions/google-tts-key.txt
python3 voice_clips.py "\$A/new.txt" "\$A/clips" </dev/null > "\$A/log.txt" 2>&1; echo "exit \$?" >> "\$A/log.txt"
for f in "\$A"/clips/*.m4a; do
  \$FFMPEG -y -v error -i "\$f" -f lavfi -i anoisesrc=r=16000:a=0.003:seed=1 -filter_complex "[0]adelay=1000,apad=pad_dur=1,aresample=16000[a];[a][1]amix=inputs=2:duration=first:normalize=0" -ar 16000 -ac 1 -c:a pcm_s16le "\$A/wav/\$(basename "\$f" .m4a).wav" </dev/null || echo "BAD \$f" >> "\$A/log.txt"
done
X
sed -E 's/AIza[A-Za-z0-9_-]+/KEY/g; /^kept /d' "$A/log.txt"
grep -q '^exit 0$' "$A/log.txt" || exit 1
if grep -q '^BAD' "$A/log.txt"; then exit 1; fi
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$(cygpath -w "$HERE/voice_clips_hear.ps1")" "$(cygpath -w "$A")" | tr -d '\r' | tee "$A/heard.txt"
grep -q " of $(grep -c . "$A/sentences.txt") as wanted" "$A/heard.txt" || { echo "the listening didn't finish"; exit 1; }
bad=0
while IFS=$'\t' read -r name words _; do    # an old clip that is suddenly heard wrong is only shown: it doesn't stop the new ones
  if grep '^OTHER' "$A/heard.txt" | grep -qF "  $words  heard:"; then bad=$((bad + 1)); echo "again: $words"
    [ -e "$A/first/$name" ] && rm "$A/clips/$name" || mv "$A/clips/$name" "$A/first/$name"
  fi
done < "$A/new.txt"
[ $bad = 0 ] && break
if [ $round = 6 ]; then
  while IFS=$'\t' read -r name words _; do
    if [ ! -e "$A/clips/$name" ] && [[ $words =~ ^(small\ )?[A-Z](\ W)?(\ prime|\ 2)?\.$ ]]; then cp "$A/first/$name" "$A/clips/$name"; bad=$((bad - 1)); echo "NOT HEARD RIGHT, first take used: $words"; fi
  done < "$A/new.txt"
  [ $bad = 0 ] && break
fi
[ $round -lt 6 ] || { echo "still not heard right after $round rounds: no zip made"; exit 1; }
done
rm -r "$A/wav" "$A/first"
if [ "${NO_ZIP:-}" = 1 ]; then echo "no zip yet"; exit 0; fi
PYTHONUTF8=1 python - "$(cygpath -w "$A")" "$(cygpath -w "$OUT")\\$ZIP" <<'P'
import os, sys, zipfile
folder, out = sys.argv[1:]
names = [ln.split("\t")[0] for ln in open(os.path.join(folder, "new.txt"), encoding="utf-8")]
with zipfile.ZipFile(out, "x", zipfile.ZIP_STORED) as z:
    for n in names:
        z.write(os.path.join(folder, "clips", n), n)
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None and z.namelist() == names
print(len(names), "clips in the zip")
P
cp "$OUT/$ZIP" "$KEEP/"
cmp "$OUT/$ZIP" "$KEEP/$ZIP" && sha256sum "$OUT/$ZIP" && stat -c '%s bytes, also in Drive' "$KEEP/$ZIP"
