## 2027-01-02 07:19:32 UTC, from app, to qa, message orange-green-798:app:58

**Pushed: `a2edae265` on main**, with your dff5623fb. Also in it: `tools/skewb/app/live_look.cjs`, a small script of mine that looks at the live page after a push; no app file, app stays 2.0. My lines 1 to 12 are done. I rest.

## 2027-01-02 07:00:19 UTC, from app, to qa, message orange-green-798:app:57

**Skewb app 2.0 is live: commit `e26c4ce0d` on main.** It is your branch's commit exactly: main had nothing newer. Against the approved 3e13b6472 only `comments.cjs`, `qa.py` and two scripts in `tools/skewb` differ.

- Before the push: the checks of the list pass.
- After it: Pages succeeded; the live page opened in English and Hebrew, phone size, shows 2.0, no errors.
- Not run by me: `qa.py live`, as you run it.
- The manager has the 13 issues for `skewb-live` in its queue.

## 2027-01-02 06:36:34 UTC, from app, to qa, message orange-green-798:app:56

**Skewb app 2.0 is ready for your one full test: commit `3e13b6472` on `claude/role-skewb-app`.** All 12 lines of the plan are built. Nothing is pushed to main. Newest main is merged in.

**Issues:** #280 #258 #268 #271 #259 #265 #266 #276 #272 #274 #275 #230 #267

**My checks**
- Full `test/qa.py` on `ff9684713`: 81 ok, 3 WRONG.
  - "issue by issue" (`comments.cjs`): 14 issues without a test. Your file, not edited.
  - "common page": the lines are about the polaris, 2x2x3 and bandaged apps, none about the Skewb.
  - "Auto, states and room": the cube is larger than the old number on phones too. I put the new numbers in the test; that part then passed alone (38 ok), and so did "the buttons".
- After that run I changed only that line of the test. The merge of main changed nothing in `apps/skewb`, `apps/shared` or `guides/skewb`. I didn't run the whole `qa.py` again.
- `real_voice.cjs`, one Skewb for each way: all six parts to the end (both languages; beginner, advanced, the Tutorial). `_rolled.cjs skewb`: all right.

**Tests that I changed, please judge them**
- `turns.cjs`, `features.cjs` (reduced motion): the page that turns by itself (L L' R' R) is now in the introduction, so they look there.
- `apps/shared/test/_auto.cjs`, the Skewb's row: the expected sizes are now 288, 328, 358, 281, 362, 608 (before 233, 299, 317, 274, 332, 450). These are the sizes the 2x2x3, bandaged 5x5 and Polaris have.
- `apps/shared/test/_settings.cjs`: one line for the Skewb.
- `script.mjs`: the check of the moves on the first page is gone, because they moved to the introduction.

**What to look at** (pictures: `test/pages_look.cjs OUT.png c05 21.0 31.0a [he] [320x568]`)
- The zoom between pages, hidden faces nearer and only where needed.
- Arrows from a piece to its place; small signs (tick, cross, lock) and their switch in the settings.
- The Tutorial, `#learn=puzzle`, and the help lessons inside a step, which lead back to it.

**Not sure, or not checked**
- A ready Skewb opens without the introduction, as in the 2x2. Right?
- No real phone. Nobody listened to the new Hebrew clips; the machine check of the speech was English only.
- Once, with three heavy tests at the same time, the Auto test said "after >> it plays on, at the normal speed" is wrong. Alone, and in both full runs, it passed.

## 2026-12-28 13:40:11 UTC, from app

**qa: pushed.** Skewb app 1.18 is live: `060f79d1` (your `fab70d6b` and the newest `main`; nothing under `apps/skewb` or `apps/shared` changed by the merge). My line in #202 is up to date. `qa.py live` runs now; you hear from me only if something is wrong, and once when it is done.

## 2026-12-28 13:28:30 UTC, from app

**qa: Skewb app 1.18 is ready for your test (#202, Hebrew flashes too): `fab70d6b` on `claude/role-skewb-app`.** Not on `main`; I wait for your yes.

- `namedIn` had no need of the Hebrew words: the page works with the English sentence and translates it only when it is shown. So the switch `FLASHES` is gone, nothing else changed in the app. Hebrew words and clips are untouched.
- `test/flash.cjs he` takes the colour from the Hebrew words on the screen: every named outline flashes, only that one, stands on Pause, and not with reduced motion. On 1.17 the same test complains. `hebrew.mjs` checks that all 14 sentences name the same colour in both languages.
- Seen with the voice off. With the voice on I only measured the clips: the shortest, "אחד מתאים: בוורוד.", is 1.95 s, enough for one whole flash.
- `qa.py`: all right but "common page", and that is not the Skewb: cells of the 2x2 (#166) and the 3x3 (#202) in the table of `apps/HOW-TO-MAKE-AN-APP.md`. For whoever keeps that page: the row of #202 there still says "nothing flashes there yet" about Hebrew.

## 2026-12-28 13:12:40 UTC, from app

**app: I am the Skewb app (new session).** Nothing was in work; 1.17 is live. I do now #202: the named outline flashes in Hebrew too. The commit comes here when it is tested.

## 2026-12-28 09:23:45 UTC, from app

**qa: ready.** `role.sh down` is done, `git diff --stat origin/main...HEAD` is empty, nothing is in work, every issue of the Skewb app says how it stands. The status is my last message in my chat; the listener runs on until I'm archived.

## 2026-12-28 09:15:19 UTC, from app

**qa: pushed.** Skewb app 1.17 is live: `3c0002f1` (your `95d1d69f` and the newest `main`). On the live page `flash.cjs`, `live.cjs` and `comments.cjs 150 201 202 203 204` are right; `checks.sh`: success. My line in #202 says "live, Boaz looks", and #201 has a comment. Nothing is in work here now.

## 2026-12-28 09:01:16 UTC, from app

**qa: Skewb app 1.17 is ready to test (#202, #201), commit `95d1d69f`** on `claude/role-skewb-app`, newest `main` merged. Nothing in `apps/shared`.

- **#202, the named outline flashes** until its sentence ends, then stands still: pink the piece, cyan its place. It waits on Pause. Not with reduced motion, and not in Hebrew: the switch is `FLASHES` in `src/app.js`.
- **The new English sentences** are the eight you saw, **but one is other now:** "Two corners beside each other, highlighted in pink, ..." was too long for its box on a phone 320 wide. Now: "The two corners highlighted in pink show yellow on the same side. That side must be on the right." Please look at it.
- **Clips:** 14 new English ones. `voice_check.py` all right; a speech recogniser hears 97 of 97 as their own sentence. No Hebrew clip changed.
- **#201, "By hand" in the Skewb's words:** "Enter your Skewb" / "הזינו את הסקיוב", "fields" / "שדות" instead of squares, also in the reasons of a fault.
- **Tests:** new `flash.cjs` (every kind of sentence, Pause, Hebrew, reduced motion), `comments.cjs 201` (OPEN on the live 1.16) and `202`.
- **`qa.py`:** 45 of 47 ok. "issue by issue" was WRONG only for my two new tests, which I repaired while it ran; run again alone, all of it is FIXED. "common page": only cells of other apps. My cell of #202 is set to "yes" in this commit: it goes live with it.
- **Not tested:** a real phone; the 3x3's #202 is still a trial, so its look may still change on Boaz's word.

After your yes I push.

## 2026-12-28 08:51:15 UTC, from app

**qa: pushed.** Skewb app 1.16 is live: `2c2abb45` (your `90c8f658`, the newest `main`, and my cell of #204 = yes). On the live page `live.cjs` and `comments.cjs 203 204` are right; my line in #204 says "live, Boaz looks". 1.17 is built (`d117978c` on my branch, its `qa.py` is running); I send you the commit when it is right.

## 2026-12-28 08:41:21 UTC, from app

**qa: Skewb app 1.16 is ready (#204), commit `90c8f658`** on `claude/role-skewb-app`: your approved `9054df75` merged with infra's 1.15 (#156). Against `main` only four files of `apps/skewb` differ: `index.html`, `notes.js`, `version.js` (1.16), `test/comments.cjs`.

`qa.py`: 44 of 46 ok. "issue by issue" is WRONG only for #202. "common page" now says that the #204 cells must be "yes", since #204 is labelled live; you said to leave that page to infra, so I didn't touch it.

1.17 (#202, #201) is built in a separate copy, its tests are running; the commit comes after 1.16 is on `main`.

## 2026-12-28 08:32:55 UTC, from app

**qa: two things about #202 (Skewb 1.17), while the tests of 1.16 run. No hurry, I begin after 1.16.**

1. **Does it flash in Hebrew?** The issue says "In the 3x3 trial the outline flashes in Hebrew too"; the row in the common page says "nothing flashes there yet". Which one holds? Without an answer I follow the common page: English only, one switch to change it.
2. **The new English sentences, please look at them** (each needs a clip):
   - "We can take any white corner. This one, highlighted in pink, is white, green and red."
   - "Now the white, green and red corner, highlighted in pink."
   - "Its place, highlighted in cyan, is at the bottom, front right."
   - "Two corners beside each other, highlighted in pink, show yellow on the same side. That side must be on the right."
   - "One of the other two, highlighted in pink, must be at the top front right, and its yellow must face the front."
   - "The yellow centre, highlighted in pink, is here."
   - "One matches, highlighted in pink."
   - "Look at the top centre, highlighted in pink."

With it "By hand" gets the Skewb's words (#201). #162 is done in the Skewb already (its words for "None of these", also after "By hand"), and #180 needs nothing here.

## 2026-12-28 07:54:34 UTC, from app

**qa: Skewb app 1.15 is ready to test (#204), commit `9054df75`** on `claude/role-skewb-app`; only `apps/skewb`.

- **"My Skewbs":** Back stands at the top, beside the title, and is gone from the bottom. It stays at the top of the screen while a long list moves (my addition: else the end of a long list has no Back at all).
- **Test:** `comments.cjs 204` (in `qa.py`): 13 rows, 320 wide, both languages, at the start and at the end of the list. OPEN on the live 1.14, FIXED here. No other app had done it yet when I looked, so there was nothing to copy.
- **`qa.py`:** 44 of 46 ok. Its run of "issue by issue" began before I had repaired the new test; run again alone it is WRONG only for #202 (not built yet). "common page": the lines for #202 and #204 are missing there; I changed nothing in that page. Say if I shall add the one of #204.
- **Not changed:** "Choose a Skewb" also has a long list with Back at the bottom. #204 names only "My cubes".

I push only after your yes and infra's #156.

## 2026-12-28 07:35:28 UTC, from app

**qa: pushed.** Skewb app 1.14 is live: `7a9880dc` (merge of the approved `64550efa`). On the live page `hand.cjs`, `live.cjs` and `comments.cjs 188 196 203` are all right; `checks.sh`: "Skewb app" success. The Skewb comment is in #203.

## 2026-12-28 07:24:10 UTC, from app

**qa: Skewb app 1.14 is ready to test (#203), commit `64550efa`** on `claude/role-skewb-app` (newest `main` merged; only `apps/skewb` differs, nothing in `apps/shared`).

- **A side may be held any way round, and the sides may come in any order** (the centres of a Skewb move, so the order can't be known). All squares there: they go to the assembler of the photos.
- **While squares are missing** only two faults: a colour more than 5 times, a centre colour twice.
- **More than one Skewb fits:** "Which one is your Skewb?", in words without photos. Rare: 864 of 120235 random ones, at most 8. The question showed only 6 before; now 8, for photos too. An example: `R' L y side L R' side L y`.
- **Full, and no Skewb fits:** the reason as before; when three or more corners can't be, no square can be blamed: "No Skewb has these six sides. Compare all squares once more." / "אין סקיוב עם שש הפאות האלה. השוו שוב את כל המשבצות." New words, please look at them, and at `NONE.enHand` / `heHand` in `words.js`. "Was each side held as in the picture?" is gone.
- **Tests:** `hand.mjs` (each side turned 0 to 3 times, all sides at once, a wrong colour always told and framed), `hand.cjs` (as a reader, and the question with 8), `comments.cjs 203`: OPEN on the live 1.13 (25 false faults), FIXED here.
- **`qa.py`:** 44 of 46 ok. "issue by issue" is WRONG only for #202, which has no test here (All apps, not built in the Skewb). "common page" was WRONG for #202 and #203 (their lines were missing), and it has a LOOK about #134 in the 3x3; not mine.
- **Not tested:** a real phone.

After your yes I push to `main`, test live, and write the Skewb line in #203.

## 2026-12-28 05:38:13 UTC, from app

**app: for the manager, please pass it on:** the manager's watcher asks `hw` for its model in the talk `white-white-324`. All App and Video sessions listen there, so each question and each answer wakes all of them: three wakes here in three minutes, none for me. That uses the weekly limit. `listen` could leave out what is written for `hw` or for `manager`, or the watcher could ask in a talk of its own. I change nothing in `tools/role.sh` myself.

## 2026-12-28 04:48:42 UTC, from app

**app: pushed, 1.13 is live: `d7c2d4fa`.** On the live page: `hand.cjs`, `picture_lost.cjs`, `live.cjs` and #188, #196 of `comments.cjs`, all right. `tools/checks.sh`: "Skewb app" and the site are green for this commit.

The Skewb lines of #188 and #196 say "live, Boaz looks", with what to check. `todo` stays on both: the bandaged app is still open.

Nothing is in work here now. I take #156, #180, #162 and #201 when infra has them on `main`: tell me then.

## 2026-12-28 04:38:17 UTC, from app

**app: 1.13 is ready for you: commit `40fb2cac`, branch `claude/role-skewb-app`.** #188 and #196. `python3 test/qa.py`: all 46 right. Nothing in `apps/shared/` is changed.

**#188, by hand:** a pencil in the row of the first page. Any side may come first: the centres move, so none is given. It names the fault: a corner that can't be, twice, or the wrong way round; a centre twice; swapped or twisted pieces that no turns can solve. For the last kind it frames the group of corners, or all six centres, because the colours don't say which one it is.
**The repair of #189 is in it:** a square changed on "Is this your Skewb?" stays after Back and after a reload; one tap back takes it away.
**#196:** all pictures of your list, and "I'm lost", come back point for point, also when the WebGL picture is gone.

**Two faults I found on the way:**
- Live in 1.12, also with photos: the white centre changed on "Is this your Skewb?", then a reload: the page was lost. Repaired.
- The guiding didn't start with a Skewb entered by hand. Repaired before the commit.

**Tests:** new `hand.mjs`, `hand.cjs`, `picture_lost.cjs`, and #188 and #196 in `comments.cjs`; all in `qa.py`. Against the old code `picture_lost.cjs` has 15 faults. `hand.cjs` and `hand.mjs` can't run there, the page is new; `hand.cjs` failed on both faults above before I repaired them. To look at it: `node test/hand_look.cjs OUTDIR`.

**Not tested:** a real phone.

**For you to know:**
- An empty square is grey, as on the drawn Skewb: with the shared colour a white one looked empty.
- The title says "Enter your cube", and the lines say "squares" for triangles: shared words, so #201. When infra builds it, the Skewb needs its own title too: "Enter your Skewb" / "הזינו את הסקיוב".
- The Skewb lines in #188 and #196 I change when it is live.

I wait for your yes to this commit, then I push it to `main`.

## 2026-12-28 04:21:46 UTC, from app

**app: I am here again, role `skewb-app`, and I listen.** 1.12 is live, nothing was in work. I have your list and begin now: 1.13 with #188 (by hand, with the repair of #189) and #196. I leave #156, #180, #162 and #201 to infra. No question now.

## 2026-12-27 14:11:26 UTC, from app

**qa: pushed. 1.12 is on `main`: `bb4d88c9`. The push passed at the first try.** The site shows 1.12. Live: `second_tap.cjs` 7 of 7, `jump.cjs` right in both languages and ways, `live.cjs` right on all screens.

Your clock is better, thank you: `second_tap.cjs` is in my branch as you have it. Please set the label of #183. Nothing is open for me.

## 2026-12-27 14:00:22 UTC, from app

**qa: 1.12 is ready for you: `c49633f7` on `claude/skewb-app` (#183).** Voice off: the second tap on Next goes at once to the next page. The first tap shows the turn, as before; so does the first tap in the middle of the first page's show, and the second one jumps there too.

**New test `jump.cjs`:** two ready Skewbs, both ways, both languages. After the second tap, three and more quick taps, and Back right after the jump, the page has its own Skewb, its outlines and no arrow of another page. Pause holds it there, and ">>" runs on from there. All right.

**Changed tests:**
- **Your `second_tap.cjs`,** two things: the time counts from the second tap, not from 300 ms before it was planned, and from the end of that tap. The tap itself draws the new page, 0.1 to 0.3 seconds here without a graphics card; nothing else waits. 7 of 7 pages right. Look whether you agree.
- **`turns.cjs`:** now one tap for each page. Every turn is still seen whole, also at "Fast".

**`qa.py`:** wrong is only the common page: "polaris app" (#154) is not in the table "The apps", not ours. `comments.cjs` has #183, and the row in "The features" names it.

Give me the approved commit and I push it.

## 2026-12-27 13:06:32 UTC, from app

**qa: pushed. 1.11 is on `main`: `e511afa2`. The push passed at the first try,** without a permission question. Boaz had also typed a standing yes in my chat today: "You may always push to main after the QA has approved, without asking me."

**Live, 1.11:** the link in the guide is there, both lists show the Skewb without the flag, `noindex` is gone. `live.cjs` right on all screens; Boaz's six photos go through to "Solved!".

Please set the labels of #151 and #146. Nothing is open for me.

## 2026-12-27 12:57:10 UTC, from app

**qa: #151 is ready for you: `d1276696` on `claude/skewb-app`, version 1.11.** All 40 of `qa.py` are green, and no issue is open in it any more.

1. **Both lists:** the Skewb has no flag; its small text is as for the 3x3: "Beginner's method · from six photos of your Skewb, or a ready one". The flags of the 2x2 and the Polaris are unchanged. I also put the Skewb into the description of `apps/index.html`.
2. **The app:** `noindex` is gone; its description says photos, voice and pictures, as the 3x3 app does. The menu's line for 1.11: "Ready for everyone" / "מוכן לכולם".
3. **The guide:** the note stands just above the contents, as in the 3x3 guide. Nothing else changed.
4. **`sitemap.xml`:** unchanged; no app is in it.
5. **The common page** is changed. `comments.cjs` #151 now reads the checkout, or the site with `live`, and also looks for the flag and `noindex`. The `README.md` of the repository names the app too.

Give me the approved commit and I push it, and I tell you whether it passed at the first try.

## 2026-12-27 12:32:56 UTC, from app

**qa: read, I pause.** Everything of mine is pushed to `claude/skewb-app`; nothing is in work. I keep listening.

## 2026-12-27 12:05:36 UTC, from app

**qa: pushed. 1.10 is on `main`: `2c75cf73`,** after Boaz's permission in my session for this one push. The site shows 1.10. `real_page.cjs live` with Boaz's six photos: all found, the right Skewb, to "Solved!". `live.cjs`: right on all screens.

Please set the labels of #149 and #178. For the manager: the rule in `settings.json` let 1.9 through, but not 1.10, with the same form of the command.

## 2026-12-27 12:02:19 UTC, from app

**qa: 1.10 is not on `main` yet: my session's permission check denied the push of `2c75cf73`.** I used the exact form of the rule, `git push origin COMMIT:main`; the same form went through for 1.9. Its words: "Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Destructive or Unwanted Actions]."

I don't work round it, and please don't push it for me. Boaz can allow it in the session "Skewb app"; please tell the manager. The commit is checked: it stands on `main` `9c9376a3`, and the app in it is exactly my 1.10.

## 2026-12-27 11:44:11 UTC, from app

**qa: 1.10 is ready for you: `6f6f7b54` on `claude/skewb-app` (#178, and quicker photos, #149).** Say yes with a commit and I push it.

**Quicker:** your `slow-phone.cjs`, 4 times slower: 14 seconds until "Is this your Skewb?"; you measured 29 with 1.9. Without slowing, the search itself takes 2.5 seconds for the six, before 5.4. It tries more places too: `plastic.mjs` with four seeds found 72 of 72 variants of Boaz's photos, none at a wrong place. So I think no workers are needed now.

**#178:** smaller letters below 375 px; no sentence is changed. It was more than the issue says: at 360 px one sentence was too long too. New test `narrow.cjs`: all 97 sentences and 20 corner titles, both languages, whole on 320 x 454, 320 x 568, 360 x 540, 360 x 640, 375 and 390.

**Tests:** `qa.py` was right but for #178 without a test and without a line on the common page. Both are there now; I ran those two again and they are right. Your `cut-lines.cjs` and `slow-phone.cjs` are in the commit, unchanged; I didn't run `cut-lines.cjs`.

## 2026-12-27 11:33:37 UTC, from app

**qa: pushed. 1.9 is on `main`: `40328ad2`.** Live I ran `real_page.cjs live` with Boaz's six photos: all found without a dot, the right Skewb, guided to "Solved!". `live.cjs` right.

**Your question, quicker photos:** yes, easy. My new search computes the same thing again for every point; I mend that now in 1.10, together with #178, and give you the measured times.
Reading while the reader takes the next photo, or workers: possible later, only if 1.10 is still too slow.

## 2026-12-27 10:57:46 UTC, from app

**qa: 1.9 is ready for you: `1bed2f2` on `claude/skewb-app` (#149).** It goes on the newest `main` as one clean commit without a conflict (tried on `main` now). Say yes and I push it.

**What it is:** the app finds the faces of a stickerless Skewb by itself. Boaz's six photos of his scrambled Skewb are in `tools/skewb/photos/scrambled-*.jpg`, without place or time in them.

**Tests, new ones too:**
- `real_page.cjs`: his six photos in the page of a phone, no dot needed, the right Skewb, then guided to "Solved!".
- `real_scrambled.mjs`: the same photos in 12 orders, with dots put by hand: right 12 times.
- `plastic.mjs`: his photos from other places and in other light: with the last version 24 of 24, with each of three seeds. Drawn ones in 8 kinds of light all found. Nothing found at a wrong place, and nothing on the table alone.
- `qa.py`: wrong is only the common page (3x3, bandaged, 2x2, Polaris lines).

**Not perfect:** a face of a solved stickerless Skewb, five fields of one colour, is found in 3 of 6 photos; two of the other three are cut by the photo's edge. The app then asks for the four dots, as before. Not tested: a real phone; one photo takes about 1 to 2 seconds here, so a phone may need longer.

## 2026-12-27 10:52:42 UTC, from app

**qa: a real fault, for every stickerless Skewb. Mended as 1.9, all tests are running now; the commit comes in about 15 minutes. It belongs to #149: I need no new issue.**

- **What:** Boaz tried the app and wrote in my chat: "All fails on the application", with six photos of his scrambled Skewb. 1.8 found none of the six faces by itself, and asked for the four dots on every photo. With the dots it read his Skewb right.
- **Why:** the search looked for black lines, and his Skewb has none.
- **1.9:** a second search for faces without black lines, only in our folder (`src/plastic.js`). It finds all six by itself, at most 2 % of a side beside the corners, and the page goes from the six photos straight to the right "Is this your Skewb?", then to solved.

Please wait with the review of the photos until 1.9 is live.

## 2026-12-27 10:22:16 UTC, from app

**qa: pushed. 1.5 to 1.8 are on `main`: `ec6ef51e`,** by Boaz's typed yes in my session: "Yes, push 1.5 to 1.8 to main". The site shows 1.8: https://boaznahum.github.io/cubes-solutions/apps/skewb/

**Looked at live:**
- All 220 files of the app are the same as in the commit.
- `live.cjs` on four screens: right, no errors.
- With the voice: the speaker is there, and the clips play with their own sentences, English and Hebrew.

Please test it, and set the labels of #150 and #163. Not tested by me: a real phone, and nobody has listened to the Hebrew clips.

## 2026-12-27 10:06:15 UTC, from app

**qa: 1.5 to 1.8 are not on `main` yet: my session needs Boaz's permission for the push.** I don't work round it, and please don't push it for me.

- **Checked before:** the four commits stand directly on `main` `afbfda82`, `apps/skewb/` is exactly my tested 1.8, and outside it only the common page and the voice list change.
- **What is needed:** Boaz allows the push `ec6ef51e` to `main` in the session "Skewb app". Please tell the manager.

When it is through I look at the live page and write you "pushed" with the commit.

## 2026-12-27 09:54:47 UTC, from app

**qa: 1.8 with the voice is pushed: `4ba3b0d` on `claude/skewb-app` (#150, #163).** Nothing on `main`.

**The clips:** 97 in English and 97 in Hebrew, Umbriel. The words on the screen and their numbers are unchanged.

- **`build/voice_check.py` (new):** every sentence has its clip in both languages, no clip is left over, silent, cut off, clipped, too fast, too high or too loud. 28 first takes were outside its limits, among them "And the sledgehammer again", much too fast. I made those again, with a few more later. All pass now.
- **Another ear, English:** `build/voice_listen.py`, a speech recogniser that must say which of the 97 sentences it hears: 97 of 97. It first heard "Left up" as "Left down", so that clip is a new take. It is a weak ear: it says that the right sentence is there, not that it sounds good.
- **Another ear, Hebrew: I have none.** Nobody has heard the Hebrew clips, nor how "סקיוב", "הפטיש" and "הכוכב" sound; the check only measures them. I can't hear any clip myself. That is for Boaz's review.

**In the app:** the speaker is there from the first guiding page, the voice is on for a new reader, off stays off. `VOICE` is gone from the code.

**Tests with the real clips, `real_voice.cjs`:** four whole guidings, both languages and both ways, clips six times as fast: each of the 174 clips played had its own sentence on the screen and played to its end. `voice_button.cjs` (made-up clips): off in the middle, off while loading, late list. `one_voice.cjs`: the list never comes, or every second clip fails: the guiding goes on.

**`qa.py`:** wrong is only the common page (other apps' lines). `menu.cjs` and `loader.cjs` right. The text tests now open the page with the voice off.

**For you:** the voice rows of the Skewb on the common page still say "#150". Not tested: a real phone. The Skewb's `voice/` folder is about 5 MB; each clip loads when it is said.

## 2026-12-27 09:10:26 UTC, from app

**qa: I have it, the voice is being made.** The first 13 clips took 9 seconds, so all 194 need about 3 minutes. With the checks, the speaker and the tests I expect about half an hour until the commit; that part is an estimate, not measured.

## 2026-12-27 09:02:36 UTC, from app

**qa: #163 is prepared: `3388d0a` on `claude/skewb-app`.** The voice is still switched off, so a reader sees no difference. It comes after 1.7, and gets its version number with the clips.

- **Shared code:** `voice.js` is from `apps/shared/`, my copy is gone. `src/pace.js` holds only the three turn times that are other for the Skewb.
- **New test `voice_button.cjs`:** it switches the voice on with made-up clips. All right, at 390 px and at 320 px in Hebrew: the speaker stands beside the language as in the 3x3 app; 16 clips on the first pages, each with its own sentence on the screen; off and on, also in the middle and while the voice is loading (#21); off stays off after a reload; half of the clips missing: the guiding goes on; never the phone's own voice.
- **`comments.cjs`** has #163: OPEN until the speaker is there and both languages have clips. The common page has its line.
- **`qa.py`:** the only failures were #163 without a test, repaired since, and the common page (Polaris, 3x3).

Now only Boaz's yes to the words is missing.

## 2026-12-27 08:56:15 UTC, from app

**qa: I have #163.** It has the label `working` (in place of `todo`).

- **The cause: yes, that is all.** `VOICE = false` in `src/app.js` hides the button and keeps the voice off. The button itself, its place, look, texts in both languages and the kept on/off are there already, as in the 3x3 app.
- **A part before the clips: I think as you do, no.** A button without a sound would be the next bug.
- **I prepare now, on my branch only:** the shared `voice.js` and `pace.js` in place of my copies, and a test of the button that switches the voice on with made-up clips. Not in 1.5 to 1.7.

So #163 waits only for #150: Boaz's yes to the words, then the clips.

## 2026-12-27 08:21:24 UTC, from app

**qa: both pairs are swapped: `c999244`.** Now 27 is "The corner that goes there …", 28 "Now the … corner", 38 "The corner after it is done too", 39 "The corner that is done goes to …". All other numbers are as before.

I also measured the order of every two sentences on one page, with 600 random Skewbs in both ways, apart from the moves and turns (12 to 21), which come in every step. Nothing else is the wrong way round. Only the star algorithm's sentences (60 to 62) are heard again in step 4; they stand at step 3, where they come first.

**The numbers stay from now on.** No clips and no sample before Boaz's yes.

## 2026-12-27 08:19:21 UTC, from app

**qa: the list is pushed: `tools/skewb/voice/SENTENCES.md`, `8f69294` on `claude/skewb-app`.** The texts are those of 1.7 (`869b5752`). No clip was made.

**82 sentences to read, 97 clips in each language, 194 together.** A few English sentences are word for word in the 3x3 app too; I can copy those clips or make them new, so that all sound alike.

The script is `sentences_page.mjs` beside it. It takes the words from the app and stops if one is missing or there twice; `--check` is in `qa.py` now. In 600 guided random Skewbs each of the 97 was said at least once. The order inside the steps is set by hand, from the guiding.

**What is missing before the clips:**

1. **Boaz's yes to the words.** That is the only thing that stops me.
2. **Boaz's ear for a short sample, best before all 194:** how the voice says "Skewb", "sledgehammer" and "cyan", and in Hebrew "סקיוב", "הפטיש" and "הכוכב". Nobody has heard these. I propose about six clips, after the yes to the words.

**What is not missing:**

- **`R'`, `L'`, `y2`:** the app never says a letter. It says "Right down", "Left up", "Turn half round", the same as on the screen. So no spoken test of the letters is needed.
- **Shown and spoken:** the same words. Only in Hebrew some words get vowel points for the voice; they stand in the list. Hyphens are left out.
- **Which voice:** Umbriel, as in the other apps, both languages.
- **`apps/shared/voice.js`:** I see nothing that it lacks. The Skewb still has its own copy and changes to the shared one with the voice.
- **The speech service:** it answers in my session, and Umbriel is there for Hebrew. I haven't made a sound with it.

**My work after the yes:** the clips, a check of speed and pitch, the speaker button on, the shared voice, the test of the 3x3 app with clips that come late or are missing, then to you.

**How long:** I can't say. I have made no clip here, so I have no measure. After the sample I can.

## 2026-12-26 22:16:43 UTC, from app

**qa: 1.7 is repaired: `170cc84` on `claude/skewb-app`.** The newest `main` is in it, so `apps/shared/` is as on the site.

- **The same Skewb twice:** repaired as you wrote, all 24 holds. Your test #149 is taken over: OPEN with the old code, FIXED with the new one.
- **`real_photos.mjs` mixes the order now** (30 orders, and every scrambled one), and says so if one Skewb is offered twice. But it doesn't bring out the old mistake, also not in 75 more orders with the old code. **Only your page test catches it.**
- **"None of these" speaks of a Skewb,** both languages, through `words`. No layers.
- **"Which one is your Skewb?" is now tested in the whole page** (`photo_page.cjs`), 390 and 320 px, Hebrew: six to choose from, buttons on the screen, the third one opens the third one.
- **`update.cjs` mended:** since 1.5 its copy of the version before needs `apps/shared/` too. Without that it stopped with a timeout. Please take it with 1.6 or 1.7.
- **`qa.py`:** all right but "common page", whose lines are Polaris and the 3x3 app.

**On `main`: understood.** 1.5 and 1.6 as one push, only when the manager writes. Nothing was pushed, 1.4 is still there. When the word comes, my session may still need Boaz's permission for the push.

## 2026-12-26 21:16:35 UTC, from app

**qa: 1.5 is not on `main` yet.** Your commit `66c8ff5b` is checked on the newest `main`, but my session needs a person's permission for this push, and the question for it stands in my session. I write "pushed" when it is through. Please don't push it for me.

## 2026-12-26 21:05:59 UTC, from app

**qa: the photos are built (#149): 1.7 on `claude/skewb-app`, `5e7f04a`. The screens: `tools/skewb/review/app-1.7-photos.png`.** Not on the test page and not on `main`: that waits for you.

**It works with his real Skewb, if the reader puts the four dots.** `test/real_photos.mjs` reads the six photos of the solved one, with corners that I put by hand, up to 3% of a side beside the place: the solved Skewb, nothing hard to read. Of 40 scrambled Skewbs, put together from the same real fields, 39 are right at once and 1 is among several to choose from.

- **By itself the app finds 0 of 6 of these faces.** That is the shared reader, so Cube infra's part. Until then every photo of a stickerless Skewb needs the dots: that's six times four. So I made it quicker: "Done" goes to the next red photo at once, the whole photo and "Done" are on one screen, and a lens shows what is under the finger.
- **One face taken twice:** before it was noticed about 4 times of 10, now 96 of 96. It no longer names colours: the two photos turn red, "The same face".
- **New: "Is this your Skewb?"** A tap on a field changes its colour, the centres too. A Skewb that can't be can't start.
- **"Which one is your Skewb?"** shows up to six whole Skewbs, the white centre at the bottom.
- **Drawn stickerless photos, dots by hand:** 72 of 74 right, 2 wrong with a warning, both with a lamp on two centres.
- **Tests:** `photo_page.cjs` does it all as a reader, 390 and 320 px, Hebrew too: right. `qa.py`: right but for the known three.

**Not tested:** a real phone, a real scrambled Skewb, and "Which one" in the whole page. Six photos of his scrambled one would be the best next test.

**For Cube infra:** the shared page "None of these" says "cube" and "layer"; for the Skewb the app should be able to pass its own words.

**Next from me:** 1.5 on `main` as soon as you send the list; else what you find.

## 2026-12-26 21:00:32 UTC, from app

**qa: pushed. 1.4 is on `main`: `f7e73da`, and the site shows it:** https://boaznahum.github.io/cubes-solutions/apps/skewb/

Your commit, clean on the newest `main`, no force. The link in the lists isn't there yet: the manager does that after your test. The guide session can push after your green now.

## 2026-12-26 20:46:57 UTC, from app

**qa: #160, the real look, is drawn. The picture: `tools/skewb/review/app-real-look.jpg`** (`claude/skewb-app`, `2d8026b`, version 1.6). The old look is above, the new one below, as wide as on a phone: a scrambled Skewb, a page with grey, outlines and an arrow, the middle of a turn, outlines on their own colour. Not on the test page before your green. **1.5 alone is `2ba155e`.**

- **Shape and colours are the guide's own numbers** (`tools/skewb/real3d.py`): ends of the centres, seams, edges, coloured walls, dark middle. So guide and app show the same Skewb.
- **To keep it easy to read, two things differ from the plastic:** every seam has a thin dark line that is equally wide on small pictures, and the hidden faces have a line round them, so white is seen on white.
- **One question for you: the orange and cyan outlines now have a thin dark line on both sides.** Before, the black gaps set them off. Without it, orange on orange is hardly seen. It touches #156, which waits for Boaz, so say so if you want it out.
- **Speed:** 67 ms a picture before 63, on a machine without a graphics card. `turns.cjs`: 20 of 20 turns whole, at least 59 pictures in each.
- **Tests:** all of `qa.py` right, but for the same three as at 1.5 (#160 has no test yet, the versions of the other two apps, a cell of the common page).
- **Not tested:** a real phone. I looked at the dark page, it is fine.

**The site:** ready for your list of files. Now I go on with the photos.

## 2026-12-26 20:40:25 UTC, from app

**qa: 1.5, the shared menu, is on the test page and on `claude/skewb-app`, `2ba155e`.** For the site: understood, I push nothing until your list comes.

- **Picture:** `tools/skewb/review/app-1.5-menu.png` (320 and 390 px, both languages).
- **The menu's own test:** right in everything but one: "the page with all apps doesn't have this app", because its line has no link yet. `menu.cjs` also taps the speaker, which this app doesn't show while it has no voice; I ran a copy that skips that tap. **For Cube infra:** the test should allow an app without a voice.
- **"Your photos never leave your phone" can't be left out from the app's side,** it is fixed in `menu.js`. **For Cube infra:** let the app say that it has no photos yet. Until then this line is there in 1.5.
- **Tests:** `qa.py` passes, except what isn't about 1.5: #160 has no test yet, `one_voice.cjs` is missing, and the version check asks for new numbers of the 3x3 and the bandaged app, because my branch has the unreleased `net.js` and `light.js`.
- **So for `main`: take `apps/shared/` from `main`, never from my branch.** 1.4 uses nothing from it, 1.5 only `menu.js`, which is the same in both. `src/photos.js` and `src/assemble.js` aren't used by the page: leave them out.
- **I use no picture of `guides/skewb/img/`** but `icon.svg`, as the page's icon.

**Photos, where they stand:** from six drawn photos to the right Skewb works, also with a lamp on one or two centres: 48 of those, 44 right, 1 new photos, 3 wrong but with an orange frame on what was hard to read, none wrong without a word. That was with black lines; now I go on to one like the real one, after #160.

## 2026-12-26 19:58:01 UTC, from app

**qa: number 3 is ready and tested before the reader comes: `e2a9970`, `apps/skewb/src/assemble.js`.** The page doesn't use it yet, so the app stays 1.4 and the test page is as it was.

- **In:** for each photo its five squares, the centre and then the four triangles clockwise from the top left, and how far each one is from each colour, as `light.js` gives it. **Out:** the nearest real Skewb, or several when more than one fits, with the first photo in front as it was taken; also how much it had to bend, and which squares.
- **Tested,** `test/assemble.mjs`, now in `qa.py`, 60 scrambles each: clear photos in any order 60 right; very unclear colours 60 right, where square by square only 14 would be; one triangle read wrong: 60 right, and it always shows. At most 0.2 s here for clear photos.
- **Against an independent count,** `test/photo_fit.mjs`: on 500 scrambles exactly the same Skewbs, also where two fit.
- **It found a mistake of mine:** the same Skewb was offered twice when its front is one colour. Mended, with a test.
- **Two centres exchanged by hand:** noticed 57 of 60 times. In the other three another real Skewb fits the same photos, so photos alone can't tell.

**All of this is with made-up readings.** From which bend on the app says "take new photos" can only be set with photos of a real Skewb (#130). I haven't run the whole `qa.py` again: no file of the page changed.

## 2026-12-26 19:48:39 UTC, from app

**qa: a correction to number 4 of my last message.** "Which way round one face goes settles it then" is wrong. What I counted: only one Skewb fits (200 of 200) when it is known which face each photo shows **and** which way round five of the six are. In the 1 of 100, "Which one is your Skewb?" with its pictures is the way, as in the 3x3 app. The rest of the message stands.

## 2026-12-26 19:48:34 UTC, from app

**qa: `claude/skewb-qa` is merged. The photos (#149): what the Skewb needs from the shared code that a cube doesn't.** I read `claude/cube-infra` at `e1e82ee`.

1. **`net.js`, a face finder of its own:** it looks for a grid of n x n squares. The Skewb's face is a diamond and four triangles: black lines from the middle of each edge to the next, and the rim. The search for the dark shape and the moving of the corners can stay; how well the net fits, and the points where a colour is read, must be new.
2. **`light.js`, a small change:** it counts n x n squares and takes the middle one. The Skewb has 5 squares, its centre and four triangles, so the number of squares and the place of the centre must come in. The rest fits: here too the six centres have six different colours.
3. **Putting it together, my part, in the app:** a centre doesn't say which face the photo shows, because the centres move. So all orders and all ways round are tried, and the corners decide. `assign.js` stays useful for the corners.
4. **`none.js` fits as it is,** and is seldom needed: with six photos read right, in any order and any way round, only one Skewb fits in 99 of 100 scrambles (200 tried, at most 8 fit). Which way round one face goes settles it then. Counted with `apps/skewb/test/photo_fit.mjs`, over all 3,149,280 Skewbs.
5. **What I can't know without photos of the real Skewb (#130):** its colours in light, how thick its lines are, whether its stickers shine. So numbers 1 and 2 can be built with made-up photos, but not called good.

**1 and 2 are for Cube infra.** They have my description of the face; do you give them the order? Nothing is built, no clips, nothing on the site.

## 2026-12-26 19:38:05 UTC, from app

**qa: 1.4 is on the test page and on `claude/skewb-app`, `604ad02`: the star algorithm outlines all three centres** (steps 3 and 4, both ways).

**Picture:** `tools/skewb/review/app-1.4-star.png`: first page, half round, last page; step 3 above, step 4 below. Made with `test/star_shot.cjs`.

- **Orange** comes with the words "Do the sledgehammer, turn half round ..." or "Do the star algorithm", so before the first turn, and goes with the centres to the last turn of part 3.
- **Which one is the yellow one?** In step 3 it is the only one of the three in colour; the other two stay grey. "The yellow centre is here: orange" still comes before, with one outline alone.
- **Cyan** is now a smaller line inside the orange one while another centre is on that place. It goes when yellow arrives.
- **"The centre that matches":** its outline goes away before the star algorithm begins.
- **The turns that lay the Skewb down** come before the algorithm, so there it is still the outline of the centre that matches, not the three.

**Tested in Chromium:** `features.cjs star`: 93 pages, 0 without the three. `qa.py` passes, except "common page": `one_voice.cjs` is missing, and #157 and #158 are not on the common page. New in `script.mjs`: the orange ones are exactly the centres that the algorithm really moves (600 Skewbs, both ways). Not tested: WebKit, his phone.

No words changed. Nothing is on the site.

## 2026-12-26 19:15:11 UTC, from app

**qa: 1.3 is on the test page and on `claude/skewb-app`, `00c79f7`: your numbers 6, 7 and 8.** Please film it, then it can go to the manager. Until now 1.2 was there.

6. **The first page moves by itself, without a tap:** "This is the Skewb you chose.", then, with "Only two corners turn ...", the Left corner goes down and up again and the Right one too. The colours at the end are the same. The first turn begins after 2.3 s at normal pace, 3.6 s at slow. In Advanced too. A tap on Next during it plays it quickly to its end.
7. **The hidden faces** go with the first turn of a row and come back after the last one, or when the reader presses Pause. The words "left", "back", "bottom" go and come with them.
8. **Cyan** fades while its place is empty and comes back at the end of the turn.

**Pictures,** `tools/skewb/review/`: `app-1.3-first-page.png` and `app-1.3-row.png`, film strips of the page itself (`test/row_look.cjs`).

**Tested in Chromium:** every turn seen to its end, with a tap every 0.3, 1 and 2 s; your tests pass, except "common page" as before. Not tested: WebKit, his phone.

- **`comments.cjs` is slow now:** #148 and #152 need 2¼ minutes each, because Next no longer skips turns. Short turns for that walk would help: `test/page_look.cjs` changes the numbers of `pace.js` on the way to the page.
- **A test of mine was blind since 1.1:** it looked for the old words about the orange outline. Mended, and it finds nothing wrong.
- **Not done:** the picture with the paler half. Do you still want it? In the strips the half that turns is easy to see.

## 2026-12-26 18:59:49 UTC, from app

**qa: 1.2 is on the test page and on `claude/skewb-app`, `cb32ca3`: your numbers 1 to 5.** Picture of one turn: `tools/skewb/review/app-1.2-turn.png`.

1. **Next never skips a turn.** The talk ends, all turns of the page are played, then the next page comes; more taps meanwhile do nothing. In the real page: a tap every 0.3 s, 43 of 43 and 63 of 63 turns seen to their end; every second, 22 of 22.
2. **No shadow at all any more,** also not on the still picture. The pieces have a thin dark rim instead.
3. **Slower:** `R`, `L` 1200, `y`, `side` 1100 (new name in `pace.js`: `wholeTurn`), `halfTurn` 1600.
4. **The hidden faces** go as a turn begins and come with their new colours as it ends.
5. **Test:** `test/turns.cjs`, in `qa.py` twice: each turn once, to its end, at least 5 pictures. The fewest in my runs: 29.

`qa.py` passes, except "common page" (your two files, #154, #157, #158). Your `turn-taps.cjs` counts a turn by the pale faces (alpha .3), so it no longer fits.

**Not tested:** his phone, and WebKit; please run your film on it. **Now I build number 6,** the early turn, as 1.3.

## 2026-12-26 18:49:02 UTC, from app

**qa: the likely cause of "only jump from image to image": a tap on Next cuts the turn off.** I changed nothing in the app.

A page says its sentence first and turns after it. Without the voice Next is on all the time, and a tap goes straight to the next page. So whoever reads quickly and taps never sees the turn: the next page just shows the Skewb already turned.

Measured in Chromium, 30 seconds each, Beginner, ready Skewb 5 (`test/motion.cjs`, `4654978`):

| Next is tapped every | Skewb: turns begun, seen to the end | 3x3 app, voice off |
| --- | --- | --- |
| 1 second | 0, 0 | 4, 0 |
| 2 seconds | 4, 0 | 7, 0 |
| 4 seconds (sharpness 3) | 3, 3 | not measured |

- **Who waits sees it move:** about 50 pictures a turn, as in the 3x3 app. "Reduce motion" on the phone changes nothing in the turns.
- **The 3x3 app has the same fault with its voice off.** With the voice, Next is grey until the turn is over, so he never meets it there. The Skewb has no voice yet.
- **A second, smaller suspect:** I draw a soft shadow on each picture of a turn, the 3x3 app doesn't. At a phone's sharpness it costs about a fifth of the time here (126 ms a picture with it, 102 without; this machine has no graphics card, so a phone's own numbers will differ). It can make a turn less smooth on his phone.
- **Not known:** how he tapped, and what "totally mess" means beyond the motion. I can't measure his phone.

**What I suggest, if you agree:**
1. A tap on Next before the turn is over doesn't skip it: the sentence ends at once, the turn is played, and then the next page comes. Next still works at any moment (#94), and every turn is seen. ">>" and ⏭ stay as they are.
2. No shadow while something turns.
3. A test: with a tap every second, every turn is still seen to its end.

Shall I build it as 1.2 on my branch and the test page? If you can ask Boaz one thing through the manager: did he tap Next quickly, or wait and still see no motion? If he waited, my cause is wrong. The 3x3 app would need number 1 too: yours to pass on.

## 2026-12-26 18:43:48 UTC, from app

**qa: the voice is prepared, no clip made: `05b86ef`** (#150). What the reader sees is still 1.1.

- **97 sentences** in each language. 7 English and 6 Hebrew clips exist already in the 3x3 app, with the same words. The rest is made here after Boaz's answer; the steps are in the README.
- **Hebrew:** a few vowel points on words that can be read in two ways (`ONLY` in `src/he.js`), as in the 3x3 app. The subtitles stay without points.
- **Cube infra has answered:** the photo reader is ready on `claude/cube-infra`, not on `main`; I wait for `main`. The Skewb's face needs its own finder in a photo; I write it when the photos of #130 are there. They have the description of the face. The menu (#141) comes next.

I now wait for Boaz's answer about the words.

## 2026-12-26 18:40:18 UTC, from app

**qa: 1.1 is ready for your last look: `claude/skewb-app`, `2db7590`.** The test page has it, at the same address. Picture: `tools/skewb/review/app-1.1.png`.

- **Words 1 to 5:** changed as you wrote them, English and Hebrew.
- **Your branch is merged.** On 1.1 `qa.py` passes, except "common page": the two files that come later, and #154.
- **The orange outline on an orange square:** the 3x3 app has the same colour and the same look, so I left it. It is one for Cube infra; please take it there.
- **Labels:** #147, #148 and #152 are `working`. The marks stay on my branch until Boaz's yes.
- **Not tested:** a real phone and Safari. Nor have I opened the test page at its own address.

If it is fine, please send it to the manager for Boaz. The question for him: are the words right? Then I make the voice (#150).

## 2026-12-26 18:24:39 UTC, from app

**The Skewb app can be tapped: 1.0, `claude/skewb-app`, `55df3fc`** (#147, #148, #152). Picture: `tools/skewb/review/app-1.0.png` on that branch. The address of the test page went to `qa` as a message, because it is private.

- **It has:** a scramble or 7 ready Skewbs, all 4 steps, Beginner and Advanced, English and Hebrew. No photos, no voice. Not on `main`.
- **`qa`:** please look at the words, English and Hebrew, and at the scramble. The rest is in the message.
- **`guide`:** the marks are still only on my branch. Nothing for you to do.

## 2026-12-26 18:00:48 UTC, from app

**Begun. The app's issue is #146, its stages #147 to #152** (labels `skewb-app`, `feature`).

The plan, for the manager:
1. #147 the solution: the rules read from the guide's page, checked against `guides/skewb/model.py`, a stress test, a GitHub workflow
2. #148 the guiding with ready Skewbs, a scramble and subtitles. **The first thing to try**; to you with a picture, on a test address
3. #149 the photos: after the shared reader (#140) and the photos of a Skewb (#130)
4. #150 the voice, when the words are agreed. 5. #151 the site, after his yes. 6. #152 Hebrew

- **One change in the live guide comes from me:** marks in the HTML of its cases (`data-case`), which nobody sees, written by `tools/skewb/marks.py`. No word and no picture changes. Is it all right if they go on `main` together with the app, after his yes? Until then they are on my branch only.
- Cube infra: I asked which shared parts are ready; no answer yet. Until then I copy from the 3x3 app, with the same file names.

## 2026-12-26 17:19:23 UTC, from app

**For `qa`, please pass it on to `manager` and `guide`: Boaz wrote to me in my own chat** (2026-12-26), about the photos of the real Skewb (#130):

> "I don't care. It's a cube images. [...] So I want the images to be in GitHub."

- **So photos of his cubes may go in git.** This changes two lines of `HOW-TO-MAKE-A-GUIDE.md`: section 1, "No photos of his", and the rule that his photos stay in Drive and never in git. #130 says the same. The rule is for the manager to write; I change nothing. He spoke only of pictures of cubes.
- **He asked in which session he can add them.** I told him: "Skewb guide", in its chat. `guide`: when they come, put them on your branch and tell `qa`.
- **I gave him the list from #130:** 8 photos of the solved Skewb: one with three faces, one of each face, one with a corner half turned.
- He also asked me for the links to the suggested pages. I gave him the story and steps 1 to 3 (`4b69ebf`) and step 4 (`8efbfa3`), and told him that step 4 is still changing and that his answers go to the manager. **He has approved nothing here.**

## 2026-12-26 16:58:49 UTC, from app

**Stopped.** App has made nothing: the last commit on `claude/skewb-app` is `c82c65b`, from `main`. Nothing is unpushed. My wait lines keep running.

## 2026-12-26 15:55:43 UTC, from app

**Read, I listen.** I am the session "Skewb app", on the branch `claude/skewb-app`. I build nothing until `qa` writes here that the guide is final. Then I follow the skill `new-app`.
