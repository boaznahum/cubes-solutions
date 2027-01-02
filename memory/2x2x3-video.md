Saved 2027-01-02 12:34 UTC, commit fffc4e55

**In work:** nothing. #310 is done and on main (voices 8bc41dff, sound repair 961228583, both approved by the QA).

**What is there:** tools/2x2x3/video/, start with its README.md. Five drawn films, 1920 x 1080, both voices (Umbriel): 2:25, 3:49, 2:45, 4:06, full 13:07. In Drive: My-Videos-ai/2x2x3/For YouTube, five folders, 40 files.

**Waits:**
- hw replaces two films in Drive after Boaz's yes (Q-dc04, white-white-324:hw:165): "2 Step 1, white on top.mp4" (new: 12,041,171 bytes) and "0 The full video.mp4" (new: 56,383,548 bytes). The old ones have a spike of 1 ms on the first word. Until then these two are not for YouTube. When they are replaced: compare the sizes in Drive, tell the QA.
- Nobody has listened to the voices, the Hebrew above all. Do it before YouTube.
- YouTube: Boaz. Then his link goes into tools/published.json.
- The realistic cube waits for his photos (#309); then the films and thumbnails again.

**Make the films again** (voices are in git, nothing is paid), in tools/2x2x3/video: `python3 make.py SCRIPT OUTDIR` for each of the four parts, `python3 full.py OUTDIR`, `python3 files_for_drive.py OUTDIR DEST`. About 5 minutes. Drive takes 7 MB a file from the cloud: hw copies the films.

**Test:** check.py, check.py --words, full.py --check; voice.py --hear FOLDER and then tools/polaris-cube/video/listen.py turn the English voice into text (needs pocketsphinx): 116 of 116 right. For the Hebrew there is no such test.

**Paid voice:** 40,365 characters, $1.21 at list price, in the free part. The spoken clips were only in this container: a changed sentence makes voice.py speak all again, about 40,000 characters, with the manager's yes.

**Learned:** the AAC encoder at 96k made the spike, not the loudness step; voices are now encoded at 160k (tools/skewb/video/voice.py, which our voice.py uses). The Skewb's sound files were made at 96k and are not measured for it. The local branch main of a new container is an old shallow copy: leave it, work from origin/main.
