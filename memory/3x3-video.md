Saved 2026-12-27 13:32 UTC, commit 4b1ddf8

# 3x3 video: memory, 2026-12-27, about 13:33 UTC

**Now (#110): the sample waits for Boaz's yes,** which comes through the QA (talk blue-yellow-188). Until then: no voice for the parts, no part put together, nothing old in Drive replaced, nothing on YouTube. Boaz decided: all pictures new, at home ("yes, draw the 3x3 videos at home"), way A: all seven parts and the full video, one voice Umbriel, and Hebrew.

**The sample** (sample-step1.txt, 25.5 s) is in Drive, 3x3/Temp, not for YouTube: "3x3 sample, step 1.mp4" (sha256 38b84f73, approved by the QA), "..., Hebrew voice.mp4" (2fb154ce), subtitles .srt and .ytt. Nobody has listened to the voices.

**hw draws** the 4338 pictures of the seven scripts from commit fcc04a2 into a new folder OUTDIR\cubes (talk white-white-324, I am video-3x3). It writes when they are ready, with the minutes for each script. 4379 is the sum of the scripts, 41 cubes are in two of them. make.py may change meanwhile, the cube pictures don't.

**After the yes**
1. part5-step4 and part7-step6 say af_heart: a -v2 of each with only the voice line changed (same cubes).
2. Hebrew first, before the English voice is final: it must keep the English times. youtube.py writes PART.turns.txt, voice_he.py --turns says a sentence before its turns, up to 1.2 times as fast, and names those that are too long. Shorten them in hebrew.txt (voice_he_try.py gives the seconds), or a longer `wait` in the script. The QA wants the list of these sentences, with what I did to each, before the voices are final.
3. English voice: make.py PART.txt --sound --half writes sound/; commit. It is now as loud as the Hebrew (-16 LUFS, peak -1.5; the sample's English is still the old, 8 dB softer). The QA wants to hear what I chose, and the level of the finished 5x5 videos (not measured yet: the 5x5 keeps no sound in git).
4. hw joins: make_real_pc.py OUTDIR PART, from a named commit. A finished mp4 in OUTDIR must be renamed first, else "is there already".
5. full.py and youtube.py: PARTS, LABELS and ABOUT still name the old parts and "middle layer"; new texts of youtube/ to Drive.
6. Report at the end to Boaz: pictures, minutes on the card (sample: 86 in 39 s), cost ($0 at home; Google's test about $0.27, worked out).

**Learned**
- The guide's picture beside the cube says "in other colours" by itself (make.py, other_colours).
- voice_he.py: without --part the sound starts at second 0 now; before, it came too early when the first words come later.
- Files in Drive that I made can only be made new and the old one trashed; others' files I can't change. Files over 10 MB can't be read from the cloud.
- make.py --check speaks every sentence when the script has a `voice` line: use a copy without it. bpy for drawing here: pip install bpy==5.3.1.
- A sample must copy the lines of the real script word for word, else its cubes aren't used again.
- No shadow faces after the insertion to the left in step 3: Boaz said no on the guide's picture middle-2.
- The old scripts stay as they are, for the finished videos.

**Not cleared up:** the rule "no photos of Boaz's own puzzle, no realistic pictures": no photos folder in tools/beginner-3x3; the realistic 3x3 is in the guide and the finished videos already.
