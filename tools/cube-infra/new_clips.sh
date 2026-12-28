#!/bin/bash
# After a sentence has changed: makes the voice clips that are missing, English and Hebrew, and writes the lists of clips. In the cloud environment, which has the key (#156).
#   bash tools/cube-infra/new_clips.sh [APP ...]      without APP: every app that has a voice. Then: build/voice_speed.py of the app, and its tests of the clips
cd "$(dirname "$0")/../.." || exit 1
export FFMPEG=${FFMPEG:-$(which ffmpeg)}; tmp=$(mktemp -d) || exit 1
for a in ${@:-2x2 beginner-3x3 bandaged-5x5-step2 skewb}; do ( cd "apps/$a" || exit 1
  node build/voice_list.mjs > voice/sentences.txt
  while IFS=$'\t' read -r file text spoken; do [ -z "$text" ] || [ -f "voice/$file" ] || printf '%s\t%s\t%s\n' "$file" "$text" "${spoken:-$text}"; done < voice/sentences.txt > "$tmp/en.txt"
  python3 ../../tools/bandaged-5x5/video/voice_clips.py "$tmp/en.txt" voice
  if [ "$a" = bandaged-5x5-step2 ]; then      # its Hebrew list has three columns, and all sentences
    node build/voice_list.mjs he > voice/he/sentences.txt
    while IFS=$'\t' read -r file text spoken; do [ -z "$text" ] || [ -f "voice/he/$file" ] || echo "$file|${spoken:-$text}"; done < voice/he/sentences.txt > "$tmp/he.txt"
  else node build/voice_list.mjs he | grep '|' > "$tmp/he.txt"; fi
  python3 ../beginner-3x3/build/voice_he_clips.py "$tmp/he.txt" voice/he
  node build/voice_list.mjs index; [ "$a" != bandaged-5x5-step2 ] || node build/voice_list.mjs he index ); done
