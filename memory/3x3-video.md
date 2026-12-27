Saved 2026-12-27 12:55 UTC, commit 7d35b45

# 3x3 video: memory, 2026-12-27, about 12:55 UTC

**STOPPED (#110).** Boaz to the manager, passed on by the QA: "Stop video till I setup the hw". Nothing is drawn, spoken or ordered until the QA writes in blue-yellow-188 that it goes on.

**What was wanted before the stop** (Boaz, through the manager and the QA): way A, all seven parts and the full video, one voice (Umbriel) and Hebrew, "make in google as a test case, give the cost when it ends", first only a short sample. `cloud` (talk white-white-324, I am video-3x3) starts only when Boaz has typed the yes to the price in its own chat.

**Ready:** all scripts (-v2; steps 4 and 6 keep the old ones). The sample: sample-step1.txt, commit 7d35b45, 86 pictures, all in step 1 too. The QA said the script is right. realistic.py has denoising_use_gpu when a card draws; not yet run on a card.

**When it goes on**
1. `cloud`: price for the sample, Boaz's yes there, the drawing. Don't push on the branch while it draws: it takes only the newest commit.
2. `hw`, free: count the old pictures (3308 by our records) in video-output/beginner-3x3/cubes; draw four old ones again with the new line and measure against the old files. The names and commands are in my message of 12:54 in that talk, which I took back because of the stop. Reason: old pictures were made without the noise removal on the card, and hw advises never to mix the two in one clip. The sample can't answer it, all its pictures are new. If one sees it: all 4379 new, or the new ones without the line.
3. `hw` draws 5 of the sample's pictures too, to compare. For the same I drew three here without a card, about 16 s each; they are gone with the container: 22d1842d18e6c6d9 34331cffbf0172d7 e146d1e385680f53, by `pictures.py tools/beginner-3x3/video sample-step1 FOLDER 0/1 < names.txt`.
4. Sample to the QA: place of the mp4, names, comparison, seconds a picture, count. Then STOP until Boaz has seen it.
5. After that word: the rest. part5-step4 and part7-step6 still say af_heart: a -v2 with only the voice line changed. full.py: PARTS names the old parts. Drive: the new text files of youtube/.
6. One report at the end: pictures, minutes on the card, cost (measured or estimated), what home would have needed.

**Counts, 2026-12-27, from the scripts** (drawn_already.py): 1752 of 4379 to draw: story 71, step 1 1055, step 2 320, step 3 243, step 5 63, steps 4 and 6 0; 1221 with shadow faces. Without the old pictures 4379. cubes.zip in Drive is 1.7 GB, too big to open from the cloud.

**Not cleared up:** the new rule "no photos of Boaz's own puzzle, no realistic pictures". I found no photos folder in tools/beginner-3x3; not asked yet. The realistic 3x3 is in the guide and the finished videos already.

**How to test:** make.py --check speaks every sentence when the script has a `voice` line (Google, paid): use a copy without that line. stills.py: sheets of all scenes in seconds. check.py, about a minute; check.py --real. solve_v2.py --check, youtube.py --hebrew. All right on 2026-12-27, but --real not run again. bpy must be installed: pip install bpy==5.3.1.

**Learned**
- A sample must copy the lines of the real script word for word, with the same speed and the outline before `shadows`, else its cubes are not used again.
- Shadow faces on the guide's picture beside the cube only when our cube has some. None after the insertion to the left in step 3: Boaz said no on the guide's picture middle-2.
- The old scripts must not change, or the finished videos can't be made again.
