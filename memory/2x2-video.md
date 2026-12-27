Saved 2026-12-27 15:25 UTC, commit 2fc28698

# Memory of 2x2-video
- The sample (step 3, one corner, 26.4 s), English and Hebrew voice, is approved by the QA and with the manager for Boaz; Drive "2x2/Temp, not for YouTube/sample step 3". Waits for Boaz's yes, through the QA. Nothing more is drawn or spoken before.
- part3-step2.txt tells the new Step 2 (approved by the QA), and parity (#187; sent to the QA). solve.txt and part1-story.txt stay. The page is live, app too.
- After Boaz's yes: Hebrew of the four parts in hebrew.txt (words of the app's he.js: "זו מול זו באלכסון", "התחלפו ביניהן", "לזה קוראים פריטי"; an edge is "צלע": "שם גם צלעות מתחלפות"), voices (make.py --sound, voice_he.py; --words shows what the voice is given), order the pictures from hw (talk white-white-324; it keeps the 127 of the sample), titles, thumbnails.
- Rules of the QA: at least 0.4 s between sentences and 0.8 s at the end, both languages; voice not faster. No sentence about the advanced sequence. Shared parts called from the 3x3's folder once they are on main.
- How to test: tools/2x2/video/README.md.
