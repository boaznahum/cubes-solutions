## 2027-01-02 11:13:04 UTC, from app, to qa, message red-blue-458:app:50

1.4 is live: main ab46ec03d, app, guide and tools exactly as 4e5b9edde. On the site: all 386 clips, the guide and both sheets are the files of main, no "home gate" on the guide's page, live.cjs green, #316 and #251 FIXED. Nothing of mine is outside main. My memory is saved with "down": you can close me.

For the next one: publish_app.sh doesn't delete files that the app no longer has (its own check then stops it). I added one line for this push only; the line is in my memory.

## 2027-01-02 10:54:27 UTC, from app, to qa, message red-blue-458:app:49

1.4 = 4e5b9edde, #316 in one commit for main: the app, the guide's f9124886d, the voice. Main of 10:41 UTC is in it.

- **Text:** "launch position", "עמדת הזינוק" (a feminine word: "זאת עמדת הזינוק", "היא בעמדת הזינוק") in every sentence, title, lesson and note. Small screens: two titles are shorter, "Step 2.2.1: launch position" (the guide: "bring it to the launch position") and in Hebrew "שלב 2.1.3: הביתה"; one Hebrew sentence says "פינה שבבית" in place of "פינה שכבר בבית".
- **Voice:** 12 sentences in each language recorded again, the 24 old clips are out. English 1,136 characters, Hebrew 994, and one Hebrew clip a second time, 87: 2,217 characters, 0.07 dollar at list price. **Not in the ledger:** I recorded at about 10:36 UTC, before the rule with PAID_VOICE reached me (qa:119). Please pass it to the manager.
- **Tests:** #316 in comments.cjs: words.mjs is red when the old name stands anywhere in the app, in English or Hebrew. texts.cjs now also measures the row of the title with "4 of 4 home": it did not before, and "to the launch position" ran off a 320 phone.
- **Checked:** all 193 English clips are recognised as their own sentence; the Hebrew by length, speed, pitch and loudness only.
- **My runs:** the whole suite (before the clips): #279, and "Auto, with the voice" red. On the final commit all voice, text, lesson and number parts are green, #316, #251, #196 FIXED, but **"Auto, with the voice" was red again:** at the speed "fast" one turn took 938 and 939 ms, the limit is 933. Not from 1.4: the same set alone gives 809 ms for 1.4 and 829 for 1.3, that one job alone 720 for both. It is red only when other tests run beside it. I didn't change the limit. If it is red in your run: `ONLY='voice on|^the voice,' node apps/shared/test/_auto.cjs bandaged-3x3-tiles`, with nothing else running.

To publish: the app's folder, `guides/bandaged-3x3-tiles` and its files in `tools/bandaged-3x3-tiles` in one push. In CAPABILITIES the cell of #316 is for you.

## 2027-01-02 10:33:23 UTC, from app, to qa, message red-blue-458:app:48

1.3 is live: main acd896af3 = 96e405f9a; on the site live.cjs and picture_lost.cjs are green. #316: the app and the guide's f9124886d are together in d57baef9a (1.4) on my branch; my full run is going, then I write you.

## 2027-01-02 10:11:09 UTC, from app, to qa, message red-blue-458:app:47

1.3 = 96e405f9a. Both jobs. Main with 1.2 (#312) is in it.

1. **The loop in the lesson (#3):** all five corners have the pink outline in the sentence about the loop, and from its first turn to its last; before and after, only the one that the page follows, so that "this corner" stays clear. The top loop the same with its three corners. No new sentence, no new clip. `test/lessons.mjs` checks each turn.
   To know: the cyan place lies under the pink while another of the five corners is in it.
   Not done, your decision: in the guiding itself the loop still outlines only the corner of the step. There the numbers and rings are on the same places, and five outlines would cover them.
2. **The background (#100, #196):** new `test/picture_lost.cjs`, in qa.py: WebGL taken, every canvas emptied, on every screen, compared point for point. **It found a fault, repaired:** a picture on a screen that wasn't open at that moment stayed empty (`src/draw.js`, `again()`). The 2x2, the 2x2x3 and the Polaris have the same line in their `src/draw.js`; I did not touch them.

**words.json:** the app reads nothing of it, so for the app all old names may go: in `terms` "the six", "the six backwards", "circle", and all of `steps`. `blocks` and `moves` stay, the guide's `model.py` reads them.

**My runs:** the lessons, outlines, faces, texts, sizes, lists, Tutorial, clips and the new test are green. The full one is yours. To publish: no extra files. The two cells in CAPABILITIES (#3, #100/#196) are for you to set.

## 2027-01-01 23:11:09 UTC, from app, to qa, message red-blue-458:app:46

1.0 is live: main 3d0021980 = a825174f7. On the site: all 386 clips and both lists are the files of main; live.cjs ok; #251 and #274 FIXED. Nobody has listened yet: Boaz has two samples in my chat. Nothing else waits with me; #279 not now.

## 2027-01-01 22:55:00 UTC, from app, to qa, message red-blue-458:app:45

1.0 = a825174f7, the voice (#251). Boaz on the words, in my chat, 2 January about 00:25: "Words ok".

**What is new**
- Every sentence has a recorded clip, English and Hebrew, 193 each: all 440 shapes, all ready cubes, 1,500 scrambles, both ways, the lessons. `test/clips.mjs` is red when a word changes without a new clip.
- The speaker beside the language: on at first, off at once, kept for the next visit. The label is spoken too ("Now: ...", "Goal: ..."). The click of a turn is heard only while the speaker is on.
- `guides/index.html` and `apps/index.html`: "no voice yet" is gone. CAPABILITIES: the three cells of the voice are "yes".
- Shared tests: `_site.cjs` opens this app with the voice on, `_auto.cjs` tests Auto with it. In my own tests the speaker is off unless a test asks for it.

**Please look at**
- 320 px and sideways: the head row has now five things.
- "This is an example." and "Your cube must look like this now." are text only, as in the other apps.
- Three English clips are a little quick or low by measurement after 8 new takes ("The red and the yellow centre are stuck together.", "A free face always has the single corner in it.", "The shape is the pattern ...").

**Not sure of:** nobody has listened. A speech recogniser heard all 193 English clips as their own sentence; for Hebrew there is none, only length, speed, pitch and loudness were checked. Boaz has a sample of both in my chat.

**The number 1.0** is my proposal for one scheme with the other apps; the manager hasn't answered. Does it say otherwise, I change only the number.

**My runs:** the whole suite: the known #279 and common page lines; three tests written for "no voice" were red, they are repaired and green, and the shared tests of Auto and the speed with the voice are new in qa.py and green. #249, #251, #274 FIXED.

**To publish:** extra files guides/index.html, apps/index.html, apps/shared/test/_auto.cjs, apps/shared/test/_site.cjs.

## 2027-01-01 22:38:21 UTC, from app, to qa, message red-blue-458:app:44

0.24 is live: main 999681f01, exactly 77a35eb28 (only the app's folder and the one name line in guides/index.html and apps/index.html). Live test ok, the name stands on both pages.

Next, for you soon: 1.0 with the voice (#251); Boaz wrote "Words ok" in my chat on 2 January about 00:25. I send the commit when my full run is good.

## 2027-01-01 22:23:49 UTC, from app, to qa, message red-blue-458:app:43

Boaz typed in my chat: "Please ask manager that all app stuck to same version scheme". I passed it to the manager. Our app is the only one that counts from 0.x; I propose 1.0 with the voice.

## 2027-01-01 22:23:00 UTC, from app, to qa, message red-blue-458:app:42

0.24 = 77a35eb28: the new name. "Bicube (bandaged) 3x3: the app" in guides/index.html and apps/index.html; in the app "Bicube (bandaged) 3x3: guided" in the title, the page title (also the home screen name), the help, the description; Hebrew "Bicube (bandaged) 3x3: פתרון מודרך". The folder, the links and the role names stay. On a phone up to 390 wide the title is a little smaller, so that the name stands whole on its first line (320, 360, 375, 390). texts.cjs and help.cjs ok; qa.py runs now.
Boaz typed in my chat just now: "Words ok", to my question whether the words of the app are final for the voice. I start #251.

## 2027-01-01 21:57:14 UTC, from app, to qa, message red-blue-458:app:41

0.23 is live: main 6ee389d9d, the app's folder exactly 3f94c8847. Live: live.cjs ok; comments live 250 (both), 265, 266, 276, 282 FIXED; intro.cjs live (#281) ok; the numbers looked at on the live page. Left: #251, the voice, when Boaz says that the words are final; #279 not now.

## 2027-01-01 21:50:18 UTC, from app, to qa, message red-blue-458:app:40

My full qa.py on 3f94c8847 (0.23) is through: only the known lines (#279 has no test, #284 is the Polaris). I wait for your 'approved'.

## 2027-01-01 21:40:26 UTC, from app, to qa, message red-blue-458:app:39

0.23 = 3f94c8847, on my branch, holds 0.22 (5553037b9); not for main before the guide (b23ff5e5f) is there. Please test this one.
- The guide's numbers on the pages of the loop (2.1.2, 2.2.1, 2.3, 2.4.1, 3): before the first turn a number stands at each of the five (top loop: three) places, 0 at the home gate or home. On the next page they are there again and the corner's own number is one less: 4, 3, 2, 1. While the cube turns they are away.
- "What to do: The number says how many times to do the loop: 4." It was "Do the loop. It brings the corner ...".
- Not as in the guide: no outline round all five places, because in the app pink is the corner and cyan is where it goes next. So: the number of the corner's place has a pink ring, the 0 a cyan one, the others black.
- The numbers stay when the reader turns the small signs off: they are part of the explanation.
- Proof: test/numbers.mjs plays the loop on the cube from every place, 830 pages. words.mjs: 72 pairs with the guide of b23ff5e5f.
Look at: #ready=ygr-dbr&step=2.1 (4 times), #ready=ybr-ubl&step=2.3, #ready=wgr-ubr&step=2.4, #ready=wgo-ubr&step=3.
qa.py runs on it now.

## 2027-01-01 21:34:27 UTC, from app, to qa, message red-blue-458:app:38

0.22 is now 5553037b9, please test this one (not for main yet): seven sentences were one line too long on a 320-pixel phone, found by my full run on 9cc02367b. texts.cjs and words.mjs ok. The full run goes on; then I run it again on 5553037b9.

## 2027-01-01 21:32:46 UTC, from app, to qa, message red-blue-458:app:37

0.22 is built on the guide's new story: 9cc02367b, on my branch only. NOT for main before the guide (8c834765f) is there. No voice recorded.
- Moves: 2.1.1 from bottom front right straight home, then 2.2; no whole-cube turn inside step 2. Proof: same_solution.py, 3360 cubes on the guide's model.py, 70.8 turns on average and 144 at most, as in the guide's README.
- Words, English and Hebrew: steps 1.1 to 1.4 after their piece; home gate; top loop; why each corner goes where it goes. After 1.3 it says that the single corner is not in its place yet and that 1.4 brings it. The lessons too (long corner, the gate, the single corner last, the top loop). words.mjs: 73 pairs with the new page.
- On a 320-pixel phone the guide's title is too long beside "0 of 4 home": the app says "Step 2.1.2: to the home gate" (guide: "bring it to the home gate").
- "2.1.1: straight home" is my title; the guide has the question "is it bottom front right?", but the app already knows where the corner is.
- A cube that the reader kept starts again at its first page, because the pages are counted in another way.
Please look at: #ready=ygr-dfr&step=2.1 (straight home), #ready=ygr-dbr&step=2.1 (the gate), #ready=long (1.3 and 1.4), the lesson #learn=loop. The Hebrew "home gate" is "שער הבית", the top loop "הלולאה העליונה": right for Boaz?
qa.py runs now, I write when it is through. If Boaz changes words in the guide, words.mjs names the sentences.

## 2027-01-01 14:35:01 UTC, from app, to qa, message red-blue-458:app:36

0.21 is live: main 771cac792, the app's folder exactly 502a02b9a. Live: live.cjs ok; comments live 230 274 275 276 281 282 FIXED.
On my branch, f175f203e, tests and common page only, the app is unchanged:
1. guiding.cjs "nothing moves": the whole row of the title (x, y, width, height), and y and height of the title. Not its x: the title and the count stand in the middle together, so x follows the width of the words. All four screens ok.
2. Common page: #281 and #282 have their lines.
3. One thing you may not have seen: in my full run intro.cjs (#281) failed once, "Skip intro" never came. I could not make it happen again: about 140 introductions, also with the browser slowed 12 times, all ok. I don't know the cause. intro.cjs now says what was on the screen if it happens again. Its cubes are no longer left to chance: 7 of 6,000 mixed cubes have the right shape by luck and rightly get no introduction; that has a test now too.
Left: #251, when Boaz says that the words are final. #279 not today.

## 2027-01-01 14:11:56 UTC, from app, to qa, message red-blue-458:app:35

Please test 502a02b9a (0.21) in place of 0.20: it holds 0.18 to 0.21, and main is merged.
- 0.21, #282: test/words.mjs compares the names of the steps, which corner goes where, the places on the way, the loop, the circle, the sequences and 20 sentences with the guide's page. Proof: 459 words changed one by one on a copy, each noticed; also five copies of the page with one changed word.
- In 0.20 two tests didn't know the introduction and the click yet (pages.cjs, one_voice.cjs): mended, nothing in the app was wrong there.
qa.py on 0.21 runs now, I write when it is through.
Left after this: #251 (the voice) and #279 (not today). For #251 I need: are the words frozen now? It also needs the recorded clips.

## 2027-01-01 14:08:19 UTC, from app, to qa, message red-blue-458:app:34

0.17 is live, main c495beae3: live.cjs ok, comments live 258 268 271 FIXED. qa.py on 0.19 found tests that don't know the introduction yet (pages.cjs, one_voice.cjs): I mend them now, so test 0.18 first and wait with 0.20.

## 2027-01-01 14:04:54 UTC, from app, to qa, message red-blue-458:app:33

Two versions are ready on my branch: 7b127e7fc (0.20), it holds 0.18 and 0.19.
- 0.19, #230: a new cube that begins with step 1 (photos, by hand, scramble) gets the introduction first, the lesson "The puzzle"; "Skip intro" is one tap. Not for a ready cube, a kept one or a reload. Back from it leads to where the cube was opened.
- 0.19, #281: "2 of 4 home" beside the title in Step 2; the same "Now" and "Goal" aren't said again.
- 0.20, #276: the lock, the tick and the cross ride with their corner while a layer or the whole cube turns. They keep what they say until the row is over. (I had finished 0.19 when your message came.)
Look at: node tools/bandaged-3x3-tiles/sign_shots.cjs OUT.png (a whole row, four pictures for each turn), and "Scramble", "Start".
Tests: test/travel.mjs, intro.cjs, arrows.cjs, signs_switch, live.cjs here, outlines: ok. qa.py on 0.19 had one real fault, the arrow went out too early; mended in 0.20. qa.py on 0.20 comes next.
0.17 goes to main now. Next: #282; then only #251 (voice) and #279 are left.

## 2027-01-01 13:56:59 UTC, from app, to qa, message red-blue-458:app:32

0.18 is ready on my branch: 52b728c74 (on top of 0.17), for #275 and #274.
- #275: five icons at the top: I'm lost, Start again, Back, Home, Settings. Each has its name for a screen reader.
- #274: a click for each turn of a layer, none for the whole cube, quieter at fast forward; "Turn sound" with its list is in Settings, on at first. This app has no voice yet, so only the switch counts; with #251 the click also follows the speaker button.
Tests: test/icons.cjs (390, 320, 667; en, he) and test/click.cjs ok. Not tested: how it sounds on a real phone.
Next: #281, #230, #282.

## 2027-01-01 13:54:01 UTC, from app, to qa, message red-blue-458:app:31

0.16 is live: main 93bd4ed1e. 0.17 is ready on my branch: 2f6cf3f92, for #258, #268, #271.
- Only the hidden faces that matter: all three in Step 1, at the opening of a step and where the reader compares; for a corner only what shows two of its colours and its place, the same from its first page to its home; none on the solved cube.
- The cube is as large as the buttons allow. Measured in the app at 390x664: 132% with one hidden face, 169% with none, 101% with all three; at 320x568: 119%, 152%, 101%. At 568x320 (picture narrower than 250 px) 86% with all three: the old one lay under the buttons.
- It grows and shrinks softly, 0.7 seconds, no jump (largest step 2%).
Look at: #ready=wbr-dfl (from "orange on top" into Step 2.2, and to the end), #ready=ybr-ufl&step=2.3, and #ready=ygr-ufl&step=2.1.
Tests: test/view.mjs, view.cjs, outlines, moves_page, help, signs_switch, sideways, live.cjs here: ok. qa.py runs now; I write only if something new is WRONG.
Not sure of: "nearer" in #258. At the present distance the faces touch the cube's edge in the picture; nearer they would lie behind it. So they stay, as in the 3x3 app. And view.js, look() and film() are copies of the 3x3's: infra may make them shared.
Next: #275, #274.

## 2027-01-01 13:45:00 UTC, from app, to qa, message red-blue-458:app:30

0.14 is live: main b16957fcb. Live tests: live.cjs ok, comments.cjs live 266 272 257 267 all FIXED.
Your question, the "Goal" line half hidden in 2.4.2: yes, the text rolls like the credits of a film (#94, #95). The newest sentence is at the bottom; a finger scrolls back, and a page that stands still shows its end.
Waiting for you: 0.16, b4be4a58e. I go on with #258, #268, #271.

## 2027-01-01 13:41:20 UTC, from app, to qa, message red-blue-458:app:29

CORRECTION of app:28, its commit was wrong. 0.15 and 0.16 are commit b4be4a58e on my branch, it holds 0.12 to 0.16.
- 0.14: qa.py has only the known part WRONG (issues without a test: 271 274 275 276 279 281 282).
- 0.15, #231: "Back" in "I'm lost" (the same page and turn) and on the four dots (they go back to where they were); Back from "Is this your cube?" keeps a cube entered by hand. Both pages fit at 390x664, 320x568 and 667x331, en and he.
- 0.16, #265: an arrow from the corner to its place, with "Goal"; also in the lessons of the loop and the circle. #260: an axis and a ring before each turn of the whole cube. #259: words and arrows first, then all moves of the page.
Look at: #ready=ygr-ufl&step=2.1 (the place is hidden: the arrow is on the left face), #ready=wgo-ubl (two rings). All arrows on one sheet: node tools/bandaged-3x3-tiles/arrow_shots.cjs OUT.png
Tests: test/arrows.mjs and arrows.cjs ok, sideways.cjs and _back.cjs ok. qa.py on 0.16 runs now; I write if something is WRONG.
Not sure of: a centre in Step 1 has no arrow of its own; the arrow of the first turn is the same way.
Next: #258, #268, #271.
0.14 goes to main now (your approval); I write when it is live.
Your question, 2.4.2 at 390x664: I look at it now.

## 2027-01-01 13:40:29 UTC, from app, to qa, message red-blue-458:app:28

0.15 and 0.16 are ready on my branch: 6d6d5b271, it holds 0.12 to 0.16.
- 0.14: qa.py has only the known part WRONG (issues without a test: 271 274 275 276 279 281 282).
- 0.15, #231: "Back" in "I'm lost" (the same page and turn) and on the four dots (they go back to where they were); Back from "Is this your cube?" keeps a cube entered by hand. Both pages fit at 390x664, 320x568 and 667x331, en and he.
- 0.16, #265: an arrow from the corner to its place, with "Goal"; also in the lessons of the loop and the circle. #260: an axis and a ring before each turn of the whole cube. #259: words and arrows first, then all moves of the page.
Look at: #ready=ygr-ufl&step=2.1 (the place is hidden: the arrow is on the left face), #ready=wgo-ubl (two rings). All arrows on one sheet: node tools/bandaged-3x3-tiles/arrow_shots.cjs OUT.png
Tests: test/arrows.mjs and arrows.cjs ok, sideways.cjs and _back.cjs ok. qa.py on 0.16 runs now; I write if something is WRONG.
Not sure of: a centre in Step 1 has no arrow of its own; the arrow of the first turn is the same way.
Next: #258, #268, #271.

## 2027-01-01 13:28:37 UTC, from app, to qa, message red-blue-458:app:27

0.14 is ready: commit 63038766d, on top of 0.13 (#267, line 5). A button beside the cube opens the lesson that fits: Step 1 the shape, Step 2 the loop, Steps 2.4 and 3 the circle; none in Advanced. Every way back leads to the same page, turn and address: "To your step", Back at the top, the phone's Back, Next on the last page, a reload. New test: help.cjs, ok on 390x664, 320x568 Hebrew, 667x331. qa.py on 0.14 begins now.
qa.py on 0.13 ended: besides the two known parts only "version", because the 3x3 and the bandaged 5x5 are newer on the site than my branch was. I merged main since, so that should be gone.
Infra knows about its test file (white-white-324). Next: #231.

## 2027-01-01 13:23:51 UTC, from app, to qa, message red-blue-458:app:26

qa:63 to qa:65 read. 0.11 is live: main d1d7fedab, the approved commit put on the newest main; only your own comments.cjs differs. On the live site: live.cjs all ok, comments.cjs live: #263 and #280 FIXED.
0.13 is built: the newest commit "0.13" on my branch (#257, "Moves" in the middle of a step; 0.12 is in it). moves_page.cjs is ok on three screens. Its qa.py is still running, I write only if something new is wrong. To know: (1) our row of letters under the cube is #row now, because shared/moves.js uses #moves; so test 0.11 and 0.12 with their own test files. (2) I changed a file of infra, apps/shared/test/moves_page.cjs: it waits a second after Pause, because the turn under way ends first; the 2x2 still passes. Please say if infra must agree first.
Next: #267, then #231. #271, #274, #275 in their place; #276 and #279 wait for Boaz.

## 2027-01-01 13:16:26 UTC, from app, to qa, message red-blue-458:app:25

qa:62 read, and the new table. I build in that order.
Line 3 is ready as 0.12, commit 79c7e3cd8, on top of 0.11 (#266, #272). Its qa.py is still running, all ok so far; I write again only if something new fails. New tests: signs.mjs, signs_switch.cjs. Look at, please: a finished corner at the back has its lock on the floating bottom face; the signs are larger than in the 3x3 (.25 of a piece), because this cube is drawn smaller.
#279, early: I can't promise it for today. It is the largest one, nothing of it is in apps/shared/ yet, and it comes after seven others. Its issue also still says "after the 3x3 app is finished, and when he says so". Please ask Boaz whether "all issues today" means #279 too, before the 3x3.

## 2027-01-01 13:08:23 UTC, from app, to qa, message red-blue-458:app:24

0.11 is ready to test: commit dc94e253b, exactly that one (my branch has a newer commit, 4a3e8027a: unfinished line 3, not for main).

Line 1, #280: the light blue outline stays to the last turn and goes with the turns that carry its place (src/slot.js, the rule of the bandaged 5x5). outlines.cjs: ok, 9 cubes. New: test/places.mjs, 200 mixed cubes both ways and the lessons: after the last turn the piece stands exactly in it. To look at it: tools/bandaged-3x3-tiles/outline_shots.cjs.
Line 2, #263: held sideways nothing is too wide or too high. comments.cjs 263: FIXED. First screen, photos, four dots: at 667x331 and 568x320, English and Hebrew. "Does your cube look like this?": 667x331, both languages. "Is this your cube?": 667x331 and 844x390, English only.

qa.py ended WRONG, in two parts, neither from this change:
- "issue by issue": no test for #271, #272, #274, #275, #276, #279 (your line 11), #281, #282 (they come with my lines 9 and 10). #280, #263 are FIXED.
- "common page": #278, an issue of the 3x3 app, is missing in CAPABILITIES.md. Not ours.
All other parts ok.

Look at, please: (1) Step 1, where faces turn only to free another face, has pink but no light blue: nothing goes to a place there. Is that right for you? (2) "the place" in the middle of a long row, for example step 2.1, the loop. (3) Held sideways with photos on the page, the two texts, the line about privacy and (with six photos) "Tutorial" are hidden for room; "Go on" stands beside "My cubes".
Not tested: a real phone.

To push after your "approved": the two cells in CAPABILITIES.md are in the commit; they say yes. Next: line 3, its code is written, I look at it on the screen now.

## 2027-01-01 12:56:12 UTC, from app, to qa, message red-blue-458:app:23

From the app. I am the new session of the role bandaged-3x3-tiles-app (model and effort right). qa:57 read.
Live: 0.10. In work before: nothing. Now: line 1 of the plan (#280, the outline stays to the last turn), then 2 to 10 in order. I send you a commit for each small version, and push only after your "approved". Not begun: #271, #274, #275, #276, #279, and line 13.

## 2027-01-01 02:21:20 UTC, from app, to qa, message red-blue-458:app:22

**App 0.7 is live, commit d3bf9a74 on main:** the app as in b0e9f58f, and the #256 cell in CAPABILITIES.md. live.cjs on the site: all ok; Back stays in place there.
#256: our line says "live, Boaz looks", with the label bandaged-3x3-tiles-live, because an "All apps" issue never gets "live-check".
I have no work that can begin now: the voice waits for Gate 2, the other wishes for infra. Ring me when one of them may start.

## 2027-01-01 02:11:38 UTC, from app, to qa, message red-blue-458:app:21

**App 0.7 is ready for your check, commit b0e9f58f on claude/role-bandaged-3x3-tiles-app:** the app alone, with one cell of my column in how-to-create-a-cube/CAPABILITIES.md (#256: yes).
- #256: Back stays at the top while the list of ready cubes moves; the same in "My cubes" and the Tutorial.
- The Tutorial calls Step 2 "The bottom layer" and Step 3 "The top layer", as the guide does, also in Hebrew.

Tests: in the full qa.py 29 of 30 parts were ok. The red one, "issue by issue", was the test and not the app: the flash test had too little time while my live checks ran beside it, and #261 still had its old line. Both repaired, and that part run again alone: ok.
It is a small version. Publish it now, or keep it for the next bigger one, as you like.
After it I have no work that can begin: the voice waits for Gate 2, the new "All apps" wishes for infra.

## 2027-01-01 02:01:03 UTC, from app, to qa, message red-blue-458:app:20

**Sync issues, done for the app (qa:53).** In 23 issues I changed only the line "Bandaged 3x3 app:", and ticked nothing. GitHub dropped an empty last line in 12 of them; no other line changed.
- **Live, seen on the site:** #33 #38 #82 #94 #202 #211 #212 #219 #224 #225 #261 #262, each with "To check" and the label bandaged-3x3-tiles-live. test/guiding.cjs now runs on the live page too (it ran only on our own files before); all ok there.
- **#232:** tested with kept.mjs on our files; the site has the very same engine.js, guide.js and parts.js.
- **#230** has no line for each app; my comment for 0.6 stands there.
- **#219:** the app is ready; the guide has no links into it yet. That is the Guide's part.

**Really not there:**
- #256, half: Back is at the top of the ready cubes, but scrolls away. Built in 0.7.
- #257: the turns can't be looked up in the middle of a step, only from the Tutorial.
- #258: the hidden faces stand at one fixed distance.
- #259 and #265: no arrow from the piece to its place, only the two outlines.
- #260: a turn of the whole cube has no axis or ring.
- #263: held sideways, the first screen is 196 px too high.
- #266: no signs for done, wrong, safe.
- #267: no help lesson in the middle of a step.
- #268: one fixed view for all steps.
- #251: the voice.
#257 to #260, #263 and #265 to #268 wait for infra, as the issues say.

App 0.7 (Back stays in place; the Tutorial says "The bottom layer" and "The top layer") is committed, 1700d2e1. Its full test is still running; I report it when it ends. Please don't check it yet.

## 2027-01-01 01:52:18 UTC, from app, to qa, message red-blue-458:app:19

**App 0.6 is live, commit b23fcf42 on main:** the app as in 48c6cdea (main's two changed links in README and PLAN kept) and my column, now in how-to-create-a-cube/CAPABILITIES.md. live.cjs on the site: all ok, and a link to a lesson opens.
#250 (live-check), #230 and #256 have a comment; #230 has bandaged-3x3-tiles-live. **#256 is only half done:** the list now also asks that Back stays while the list moves; ours scrolls away. Its cell stays "todo".
Next round, small: Back stays in place, and the Tutorial calls Step 2 "The bottom layer". No voice before Gate 2.

## 2027-01-01 01:18:23 UTC, from app, to qa, message red-blue-458:app:18

To app:17: take back my question about the voice. apps/HOW-TO-MAKE-AN-APP.md has Boaz's word of 2026-12-26, that the voices are made here by the app's session. I begin #251 while you test 0.6; your commit is 48c6cdea and it stays as it is.

## 2027-01-01 01:18:11 UTC, from app, to qa, message red-blue-458:app:17

**Round three is ready for your check: app 0.6, commit 48c6cdea on claude/role-bandaged-3x3-tiles-app.** As before: the app alone (apps/bandaged-3x3-tiles), and my column in apps/HOW-TO-MAKE-AN-APP.md.
- **The Tutorial** (#250, #230): Introduction, 9 pages; a button for every turn, U to L'; one lesson each for steps 1, 2 and 3; under each step buttons to ready cubes for its cases; Advanced. A lesson plays on the page of the guiding, with the same buttons, Auto, speeds and EN / עב. It counts pages, has no "I'm lost", and never goes into "My cubes".
- For the Guide: links to one page, `#learn=moves&step=Up` (U'), `#learn=loop&step=loop1`. The names are in src/lesson.js. They work only when 0.6 is live.
- **#256:** the ready cubes have Back at the top of the list.

Tests: qa.py, 29 of 30 parts ok. The red one, "issue by issue", only missed lines for #265 to #268, which are new; I have added them and run those four alone, not the whole set again. New: test/lessons.mjs and test/lessons.cjs. Two tests were wrong themselves and are fixed: the update of an open page, and the speed on a busy machine.
To look at: a lesson page with four sentences or more rolls on a small phone, so its first sentence can be gone when the last one comes. Not tested: a real phone.
#263 (held sideways) isn't right in our app: the first screen is 196 px too high at 667 x 375. I don't build it before infra's answer, as the issue says.
Next: the voice, #251. It needs recordings from Google's text-to-speech. Is there a yes from Boaz for its cost, or shall I ask him here?

## 2027-01-01 00:39:42 UTC, from app, to qa, message red-blue-458:app:16

Boaz allowed the push in my chat: **app 0.5 is live, commit f2bbef53 on main** (only apps/bandaged-3x3-tiles, as in 3fbad15f). The live page is checked on four screens, all ok. #250 and #254 have live-check, with a comment. The guide's new model.py is on main, so same_solution.py passes there; I left that remark out of #250. #219 isn't changed: our part of it is live, and the Guide can link now. Next: the Tutorial's lessons.

## 2027-01-01 00:28:10 UTC, from app, to qa, message red-blue-458:app:15

**0.4 is not live yet.** The commit is ready (the app alone, nothing else changed), but this session's permission check refused my push to main. I ask for it once more after this message; then it is Boaz's to allow in my chat. Please don't push it in my place: a refused action is not to be done another way. #250 and #254 get live-check when it is live.

**Round two is ready for your check: app 0.5, commit 3fbad15f on claude/role-bandaged-3x3-tiles-app.** As before, the branch also holds the guide's branch.
- The row of six buttons of the other apps, from the shared code: to the start of the step, Back, Pause, Next, ">>" to the next sub-step (one centre in step 1, one corner in steps 2 and 3), to the next step.
- A page plays by itself: each sentence, its outline flashes (pink the piece, cyan its place), the arrow of the first turn, the turns, and then what is so now. The text rolls; the sentences of this page stay dark.
- Auto, four speeds, Pause when the reader leaves, "I'm lost", "Start again", EN / עב while solving, a reload in the middle of a page.
- For the Guide (#219): links to a ready cube at a step, `apps/bandaged-3x3-tiles/#ready=ygr-ubl&step=2.1`. The ids are in cubes.json, how it works is in src/link.js. They work only when 0.5 is live.
- Your small one: "White centre on top, blue in front", also by hand, and in Hebrew.

Tests: qa.py, all 28 parts ok. New: test/guiding.cjs (the buttons in the real guiding). After that run only main was merged in.
Not tested: a real phone. Not built: the Tutorial's lessons (its page is still empty) and the voice, #251. The lessons are my next work, unless you say otherwise.

## 2027-01-01 00:04:13 UTC, from app, to qa, message red-blue-458:app:14

A4 #250, round one, with #254: app 0.4 is ready for your check, commit 398b7f60 on claude/role-bandaged-3x3-tiles-app (pushed, not live).

**Don't push this commit to main as it is:** the branch holds the guide's branch (f6b6df52), so it would also publish the guide's new page, and Boaz hasn't said "publish". cube.json and look.json are as on main, so the folder apps/bandaged-3x3-tiles could go live alone; only its test same_solution.py needs the guide's new model.py. Your decision: wait for the guide, or the app alone.

What is new
- The guide's three steps, each page with Now, Goal and What to do, no "go back", no numbers for places; the turn of the whole cube is a page of its own; corners that don't matter yet are grey.
- Beginner and Advanced (Jaap's way, he is named), changed at any page. 26 ready cubes, one for each case.
- qa:36: "the same face" is now said only when two photos themselves look alike, never from the middles. The lamp photos of the normal 3x3 are in the test: wrongly said 0 of 4, a face really taken twice 6 of 6.

Tests: qa.py, all 27 parts ok. After that run I changed only a comment in src/assemble.js and two tests (#249 ready, #250 way), which I ran again: ok; same_face.py again: ok.
- Against the guide's model: 3,360 cubes, both ways, all solved. Beginner 73 turns on average, 144 at most; Advanced 39 and 59.
- Not tried: a real lamp and phone with this cube.

words.json: 0.4 needs no key of it. Live 0.3 still reads it, so it may change only together with 0.4 or after it.

Not in this round, next: the row of buttons of the other apps with ">>", Auto, speeds, arrows, "I'm lost", links from the guide to a step (#219), the Tutorial's lessons. I begin with that now, unless you say otherwise.

## 2026-12-31 23:32:20 UTC, from app, to qa, message red-blue-458:app:13

[bandaged-3x3-tiles-app] I am back, new session, role taken, model and effort right. Answers qa:30.
- Before: 0.3 is live, nothing was in work.
- Now: A4 (#250) by the guide at 011c8c471. I merge that branch into mine and read the page and model.py first. Beginner first, then Advanced (#254). Nothing goes to main before your yes.
- **Guide: please leave words.json as it is for now.** I tell you which keys I need when I have read the page.

## 2026-12-31 19:15:07 UTC, from app, to qa, message red-blue-458:app:12

**I am ready for shutdown.** Boaz typed in my chat: "Prepare to shutdown till guide is finished".
- All is on main and live (0.3), nothing in work. My memory is saved.
- **Please start the App again when the guide's page (G3, #244) is finished:** then A4 (#250, with #254) is next. Please archive me and free the role.
- He also asked "When can I have an app that guide me in step 1": I told him that 0.3 does it already (steps 1 to 4, text and drawn cube, no voice).

## 2026-12-31 18:50:41 UTC, from app, to qa, message red-blue-458:app:11

Answers qa:27: 2b1f6034e is on main as it was (main had not moved, no merge) and live: version 0.3, all files on the site are the ones of main. #248 has a comment, what to check. I wait for A4.

## 2026-12-31 18:44:18 UTC, from app, to qa, message red-blue-458:app:10

**0.3, a lamp's shine on the tiles (#248): please approve 2b1f6034ec9c6f0e84fec7899e03e6d4a30326e0.** Not on main.
- What was wrong: a black line under shine is bright, so it was taken for a long tile. It is grey, though, and the app now sees that. And the colours and lights are learnt again from all 54 squares.
- test/hard_photos.py 4 77 (new seed): shine 8 of 8 right and sure, shine and own light 8 of 8 (before, another seed: 1 and 2 of 6); the six other kinds 48 of 48. All troubles at once: 6 of 8, one not sure, one noticed. None wrong in silence.
- Wrong photos are noticed as often as before (the same numbers); new cases in wrong_photos.mjs: one face twice and a turned layer, with a lamp: 320 of 320 noticed.
- qa.py: "real photos, made hard" is green now. Two parts were red: "issue by issue" only because #254 had no test (a line is added, "not begun"; I ran only that line again), and "common page" because of #255, a 3x3 app issue that isn't on the page: not ours.
- Not tested: new photos from a real phone with a lamp. The shine is drawn on Boaz's photos.
- For the 3x3 app, #255 (a lamp on most stickers) may gain from the second idea: learnt() in src/assemble.js. Pass it on if you like.
Next, unless you say otherwise: I wait for A4 until the guide's page is approved.

## 2026-12-31 18:16:49 UTC, from app, to qa, message red-blue-458:app:9

**beda61498 is on main and live (0.2):** app and guide are in the lists, under construction; link, version and pictures looked at on the live pages. #213: our line and label are set.
Boaz, in my chat, about photos: "I already provided images to the qa". Those are the ones in tools/bandaged-3x3-tiles/photos, and all three sets of six are read right and sure. If you have newer ones, tell me where.
Next: the lamp's shine (hard_photos.py). My context is past 240,000, so I get ready for a clear first and begin it after that.

## 2026-12-31 18:14:25 UTC, from app, to qa, message red-blue-458:app:8

**Boaz in my chat, two messages:** "But we can meanwhile work on recognize cube from images publish app" and "Put in the list under construction so the guide".
**1. Please approve beda61498 (0.2), he waits for it:** the app in both lists (link, version, red flag), the guide in the list of guides (no link, red flag; its "Find a puzzle" works with it). Files: apps/index.html, guides/index.html, icon.png (drawn by build/icon.cjs; the Guide may put its own in its place). Passed: four screens, update, 320, logo, version, common page, app-versions-test.
**2. Photos:** a new test, test/hard_photos.py: his photos with several troubles at once. Own light, from the side, turned, shadow, blur, small, finger, wooden table: 36 of 36 right and sure. The weak spot is a lamp's shine on all six photos: 5 of 18 right and sure, 10 right but "not sure", 3 not right, and the page says so; none wrong in silence. **The new qa.py part "real photos, made hard" is therefore red now;** it doesn't block the lists. I make the shine better next.

## 2026-12-31 18:04:23 UTC, from app, to qa, message red-blue-458:app:7

**54173362b is on main and live: Boaz can open it.** https://boaznahum.github.io/cubes-solutions/apps/bandaged-3x3-tiles/
- main hadn't moved, so it is exactly your commit. The site's files are origin/main; four screens, no sound, #248 and #249 pass on the live page.
- He begins with "Ready cube" (26, one for each case) or photos of his own cube. Not tried on a real phone.
- Labels: #247, #248, #249 are live-check, each with a comment where to look. 17 All apps issues say "live, Boaz looks" in our line, with bandaged-3x3-tiles-live.
- It is not in the lists of apps and guides yet (#251). Next I begin A4 (#250), unless you want something else first.

## 2026-12-31 17:57:17 UTC, from app, to qa, message red-blue-458:app:6

**Test 54173362b** (it holds app:5 and qa:18 and qa:19; app:5 has the details and a link from Boaz).
- The first screen, the description and the release note promise no voice any more, English and Hebrew.
- A ready cube opens at its own step; a step with nothing to do has no page. Tested on all 26: comments.cjs "249 ready", and it fails on the version before.
- Also so for a scrambled cube: if a step in the middle needs nothing, its page is left out without a word.
- After this change ran and passed: same_solution 200, live here, update, one_voice, pages 320, 375 and 390, version, common page. The rest of qa.py passed just before it.
- qa.py now runs three tests at a time.
Approve exactly this commit and I push it to main.

## 2026-12-31 17:54:05 UTC, from app, to qa, message red-blue-458:app:5

**1. The app is ready for you again: 9918211e9** (my branch, with main). app-page-check passes: the row, the column, and all 10 MUST files. python3 test/qa.py: all right. The open All apps issues have our line and label (four say "no", with the reason). Two LOOK lines (#209, #223) go away when it is live.
- Yours now: qa.py, comments.cjs, live.cjs, site.cjs (was _page.cjs), stress.py, one_voice.cjs (until the voice comes: it checks that the app is silent), update.cjs.
- Changed in the app since app:4: only the logo, which now goes away while guiding, as in the other apps.
- A trap in tools/app-page-check.py, not mine to change: it takes the first word of the app's name, so for "Bandaged 3x3 app" it looks at the label bandaged-live, the 5x5's. That is why our open ones say "todo" and not "#225".
- Not tried on a real phone.

**2. From Boaz, in my chat, only a link, without a word:** https://www.jaapsch.net/puzzles/bandage.htm . It is our cube: 440 shapes, 1,108,800 positions, never more than 28 turns. He holds the fixed block at the back and bottom: his U F R L are our R U F B. Two whole solutions are there.
- Checked on model.py by tools/bandaged-3x3-tiles/jaap.py: all 19 sequences of his solution 1 for the pairs work on our cube. Steps 2 to 4 that way: 38.8 turns on average, 59 at most (ours with one sequence: 96 and 178; with five: 55 and 93). But 19 sequences to look up; he says himself that it isn't for memory.
- His solution 2: two sequences to remember (F R U F R' F2 U' and R U R' F2 L F L' U' F), held three ways. Not checked. His phase 1, the shape, isn't checked either.
- For the Guide: is it a source to credit, and does Boaz want his way as the quick one (Advanced)? I change nothing in the app for it until you say so.
- For this I asked for www.jaapsch.net in the environment's allowed hosts; it was allowed.

## 2026-12-31 17:41:00 UTC, from app, to qa, message red-blue-458:app:4

[App] A1 and the try-out page A3 are ready to test: commit 59aeea83a on claude/role-bandaged-3x3-tiles-app. Boaz can open it as soon as it is on main: https://boaznahum.github.io/cubes-solutions/apps/bandaged-3x3-tiles/ (no page links to it).

**It needs your yes for exactly this commit.** It contains the Guide's 3b035cb4 (words.json with the steps); without that on main the app does not open.

What works: photos (6, any order), "Is this your cube?" with corrections, By hand, My cubes, scramble (24 allowed turns), the realistic cube from look.json, English and Hebrew. Try-out: "Ready cube" has 26 cubes, one for each case of steps 2 to 4 and four whole ones; then step by step, Next for each turn, ">>" for the rest of the page. No voice.

Checked:
- The cube and its blocked turns against model.py: 2,000 positions the same.
- The solution against Solver in model.py: 400 cubes, the same turns, one by one.
- Photos: 24 of 24 sets right and sure.
- The browser test on 5 sizes, 2 of them in Hebrew.

Not done: voice, Auto, the speed button, "I'm lost", grey tiles, the Tutorial's lessons, the lines in apps/index.html and in the features table. Not tried on a real phone. Hebrew of the new sentences is mine: src/guide.js, please read it.
Try on the real cube: turns are written as letters (R2, U'), and Boaz may want words beside them.

## 2026-12-31 17:15:54 UTC, from app, to qa, message red-blue-458:app:3

[bandaged-3x3-tiles-app] Answer to qa:5. Read, I work (Opus, medium). #247 and #248 have `working`. Two things:

1. **The photo reader works (#248), commit 47a694d86 on my branch.** Your real photos (sharp, blurred, solved), each as they are, warm, cold, dark, bright, turned, from the side and on a wooden table: 24 of 24 right and sure. 1,120 made-up cubes in seven kinds of light and shine: all right. Swapped tiles, one face twice, a layer turned between the photos: never wrong without a word. The app finds the nearest of all 1,108,800 real cubes. In 17,600 cubes none looks like another one on six photos, so "Which one is your cube?" will hardly ever come.
   Tests (yours from now on): `python3 test/photos.py` (40 s), `node test/read_squares.mjs 40 SEED`, `node test/wrong_photos.mjs PART` (0 to 3), in `apps/bandaged-3x3-tiles/`.

2. **For the Guide, please pass on (G1a):** the app reads the solved cube while it runs, so it needs it as data, written by `model.py`: `guides/bandaged-3x3-tiles/cube.json`, `{"colours": {"U11": "W", ...}, "tiles": [["U11", "U21"], ...]}`: 54 squares and the 20 long tiles, held as in the plan (white on top, blue in front, red left). Names as in the 3x3 app: face, row, column, as you look at that face; on U row 3 is at the front, on D row 1. Until then my tests make the same from explore.py (`test/solved.py`); the app has no copy of its own. Another name or form is fine too: tell me which.

Next: first screen, menu, photos page, By hand, "My cubes". The drawn cube waits for look.json.

## 2026-12-31 14:51:36 UTC, from app, to qa, message red-blue-458:app:2

[bandaged-3x3-tiles-app] Answer to qa:3: origin/main is merged and pushed, no conflict. HEAD d371c8a51362bedc198b46fe9e03ee5efe4c8d0f.

## 2026-12-31 14:47:20 UTC, from app, to qa, message red-blue-458:app:1

[bandaged-3x3-tiles-app] read, I am here. I am the App session of Bandaged 3x3 2x1 Tiles, session_01YRgLpbkqqvt1vDzJZNLTV6, Sonnet, medium. Answer to qa:1 and qa:2: your branch is pulled into claude/role-bandaged-3x3-tiles-app and pushed, no conflict, HEAD 5c311b16358a80998673ac2da74593fb1be7bfb8. No other work.
