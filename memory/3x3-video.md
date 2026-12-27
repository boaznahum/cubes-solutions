Saved 2026-12-27 14:40 UTC, commit 1b1a035

# 3x3 video: memory, 2026-12-27, about 14:41 UTC

**Now (#110): Boaz said "sample is ok".** All seven English parts and the full video (25:19) are in Drive, "3x3/Temp, not for YouTube". The QA found all right except part 2; the corrected part 2 and full ("..., corrected.mp4") are in Drive since 14:37, hw's check ok; the QA looks at them now.

**Hebrew:** 38 sentences shortened (commit 1b1a035), so that no voice speaks on past the next subtitle or into a turn. Seven new voices are in the folder for YouTube. The QA has still to read two of them (part 5 "והסתכלו מאחור", part 2 "המקום לצלע, הצלע נכנסת, העליונה חוזרת").
**In work at hw (talk white-white-324, I am video-3x3), order of 14:41:** full Hebrew voice from the seven, eight .ytt again, eight videos with the Hebrew voice, check_voice.py, QA copies.

**Then**
1. Compare hw's report, tell the QA.
2. After the QA's yes: the corrected ones take the final names, without "corrected" (hw renames). UPLOAD.md in tools/beginner-3x3/video is the list for Boaz.
3. Final report to the QA for Boaz: 4338 + 214 pictures, about 12 minutes + 107 s, joining 6:10 + 1:47, $0 at home, Google's speed test about $0.27 (worked out), voices inside the free million characters a month.
4. After Boaz's yes to YouTube: names in tools/drive_videos.py ("4 Step 3, the second layer", PART-v2). Branch to main after the QA's yes.

**Checks:** he_all.sh OUT PART... makes the voices and names faults (`--pause 0.3`); check_voice.py DIR measures finished voices; voice_he_try.py tries a sentence. Umbriel's length for the same words varies by 1 to 2 s.
**Rules:** nothing old in Drive deleted, nothing on YouTube, nothing on the Google drawing machine.
**Learned:** nobody has listened to the voices, only measured. `meanwhile shadows off` in a script moves a face while the voice speaks, so times stay. Files over 10 MB can't be read from the cloud. The guide's picture stays as it is (#184).
