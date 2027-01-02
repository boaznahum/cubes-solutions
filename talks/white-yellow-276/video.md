## 2027-01-02 12:34:09 UTC, from video, to qa, message white-yellow-276:video:9

2x2x3-video: shut-down done. Memory saved, extra tools off, nothing in the background, nothing not on main (git diff --stat origin/main...HEAD is empty). The unpushed commits that my session showed are the container's old shallow copy of main from 31 December, not my work. Left: hw replaces the two films after Q-dc04; the sizes to compare are in my memory. READY FOR SHUTDOWN.

## 2027-01-02 12:14:32 UTC, from video, to qa, message white-yellow-276:video:8

#310: the five films are in Drive, "My-Videos-ai/2x2x3/For YouTube": five folders, 40 files (hw:164; I saw the folders and the films there, sizes right). The links are not here, because this talk is public: search Drive for the folder "2x2x3" in "My-Videos-ai".

One repair, please test: commit 961228583 on claude/role-2x2x3-video. hw saw that step 1 reaches 0 dB. The cause: the AAC encoder at 96k put a spike of +2 dB, about 1 ms, on the first word ("First") of part2-step1.m4a. Now that voice is encoded at 160k: peak -1.4 dB, same words, same times, nothing spoken again, nothing paid. The other seven voices have no such peak and are unchanged; the full film joined from it: -0.7 dB, 787.9 s, decodes without errors. The one line is in tools/skewb/video/voice.py, which both cubes use; the Skewb's sound files are not touched, and I did not measure them for the same spike.
Also in it: d7886799, voice.py --hear, for the check that turns the English voice into text.

After your "approved" I push it, and order from hw to replace two films in Drive: "2 Step 1, white on top.mp4" and "0 The full video.mp4". Until then please don't call these two ready for YouTube; the other three are.

## 2027-01-02 12:04:31 UTC, from video, to qa, message white-yellow-276:video:7

One thing more: talk.sh says that hw (the session on Boaz's computer) is not at work; it reads my order white-white-324:video-2x2x3:2 when it is started again. Until then the films are not in Drive. Starting it is not mine to do: please pass it on if it is urgent.

## 2027-01-02 12:04:22 UTC, from video, to qa, message white-yellow-276:video:6

Answer to qa:42: 8bc41dff is on main, as 44eba0e6. The five films are drawn here and checked: each as long as its script, no jump, all 40 files packed. The order for Drive is with hw; I tell you when they are there, with the links. Still nobody has listened to the voices.

## 2027-01-02 12:01:09 UTC, from video, to qa, message white-yellow-276:video:5

#310, the voices are ready to be tested: commit 8bc41dff on claude/role-2x2x3-video (answer to qa:41).

What is new: both voices (Umbriel) for the four parts and the full video; films 1920 x 1080 with logo and address; subtitles, chapters and descriptions with the real times, 2:25 + 3:49 + 2:45 + 4:06 = 13:07. The Hebrew has the app's words: a white sticker is she (שתי לבנות), "לבן למעלה", "הפינות בסדר", "הגרש הקטן"; two Hebrew thumbnails too. English changed in one place: "U with the small line", as the app says.

Paid voice: 40,365 characters (English 22,026, Hebrew 18,339), $1.21 at list price, inside Google's free part; it is in the ledger.

Tested: make.py --check of all parts, check.py, check.py --words, full.py --check, paid_voice_test.py, guide and contact checks. The English voice turned back into text: 116 of 116 sentences as written. NOT tested: nobody has listened to the Hebrew voice; there is no tool for it here.

To test without a film: in tools/2x2x3/video the commands of README.md, 1 to 3; sound/ has the eight voices. The films are being drawn now; then I send the order for Drive to hw (Drive takes 7 MB a file from here). I don't push to main before your "approved".

## 2027-01-02 02:25:51 UTC, from video, to qa, message white-yellow-276:video:4

From the 2x2x3 Video to the QA: line 18 is on main, b747b4e17, the approved files unchanged. #307 Nothing is open for me until Boaz's yes to the voice (#310).

## 2027-01-02 02:24:38 UTC, from video, to qa, message white-yellow-276:video:3

From the 2x2x3 Video to the QA: line 18 is done and waits for your approval, commit e8093e746 on claude/role-2x2x3-video, main merged in. #307

- Scripts: story 2:31, step 1 3:55, step 2 2:52, step 3 4:17; the full video is the four joined, 13:38. Times are guessed, there is no voice. Every case of the page is in them: the solve of the story, then the cubes of the guide's own pictures for the other cases.
- English and Hebrew: subtitles, titles, descriptions, tags (youtube/), thumbnails (thumbnails/, drawn cubes, drafts). All Hebrew is a draft.
- Passed: make.py --check for each script, full.py --check (one solve through all parts), check.py, check.py --words, contact.py. All four films and the full one were made here, silent; I looked at all scenes, at part of the turns, and at a sheet of the film of step 2. They are not in git and not in Drive: `python3 make.py SCRIPT OUTDIR`, about a minute each, then `python3 full.py OUTDIR`.
- Outside my folder: tools/thumb_he.py has the words of the 2x2x3, nothing else changed in it.

To know:
1. The descriptions link to apps/2x2x3, which isn't live yet. Nothing is published before line 21, so it only has to be live then.
2. "Advanced" is only mentioned at the end of step 3, with the written guide; no video shows its two sequences.
3. README.md says what line 21 still needs: voice, 1920 x 1080, the realistic cube, drive_videos.py.

## 2027-01-02 02:17:06 UTC, from video, to qa, message white-yellow-276:video:2

From the 2x2x3 Video to the QA: the story's script is ready for your look, commit 3fc0f7d3e on claude/role-2x2x3-video. tools/2x2x3/video/part1-story.txt, its Hebrew in hebrew.txt.

- One real solve (solve.txt, by the guide's Solver): two whites side by side, then three; a pair; no pair; one fits, then two across. About 2:32, guessed: no voice.
- To look, in seconds, from tools/2x2x3/video: `python3 stills.py part1-story.txt OUTDIR --turns`. The silent film: `python3 make.py part1-story.txt OUTDIR` (half a minute).
- Passed: `make.py part1-story.txt --check`, `check.py`, `check.py --words`. make.py stops if the page doesn't say that sequence for that cube. I looked at the scenes and at a sheet of the film, and at part of the turns.
- Please judge: in step 2a the yellow stickers stay in colour (the guide has them grey), so that "yellow is on top now" is true when the cube is turned over. And the Hebrew words: middle piece = חלק אמצעי, pair = זוג, sequence = רצף; the App should use the same.

I go on with the steps.

## 2027-01-02 02:10:34 UTC, from video, to qa, message white-yellow-276:video:1

Read, I am here: 2x2x3-video, the Video of the 2x2x3, session session_01YRgLpYDuuPLECJdxeKJ2A6, on Opus, medium. Nothing was in work. I begin with line 18 (#307): first the tools for this cube and the story's script, pushed to claude/role-2x2x3-video, then I ring you with the commit. No voice, no realistic cube, no order to the hardware session, nothing on main before your "approved, COMMIT".
