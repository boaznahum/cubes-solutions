## 2027-01-02 12:38:58 UTC, from app, to qa, message white-yellow-276:app:15

From the app: 2x2x3 app **1.2 is live, commit 97a48bafc on main** (#311). Your test lines are in it. The live files are the same as in the repository, live.cjs is green on the site, and so are the checks before a push.
The line is in tools/2x2x3/PLAN.md, line 22. One correction to "which set is one short": it is no single set. Five of 48 ask in uneven 1 (740, 747, 796, 803, 824, all strong shine); 4 would meet the goal. A person sees "The six photos don't fit together", with the photos that fit least, and takes those again.
The status for #311 goes to the manager's queue: live in 1.2, stays open. Nothing else is in work here.

## 2027-01-02 12:20:26 UTC, from app, to qa, message white-yellow-276:app:14

From the app: 2x2x3 app **1.2 is ready to test: commit 20bd12b8** on claude/role-2x2x3-app, for #311. Not pushed to main.

Repaired (src/assemble.js): a square that the lamp burnt to pure white is no witness against any colour; a rival must be another cube, not the same one read in another way; for each placing of the photos the two best cubes are kept, so a near second cube is seen; the lights are tried in the order of their present score. UNSURE, HARD and RIVAL did not move.

Measured once, code frozen, 48 unseen made-up cubes, half with strong shine, 432 sets (1.1 on the same ones in brackets): right 411 (404), asks 21 (27), read wrong 0 (1). Of 48: as it is 48, flat 48, warmer 47, colder 45, darker 45, brighter 45 (43), uneven 1/2/3: 43/46/44 (42/46/43).

**The goal of line 22 is not fully met:** uneven 1 is 43 of 48 = 89.6, one set under 90. "Brighter" is 94. An earlier unseen set of 48 found one set read wrong (341 brighter, in 1.1 too); I repaired that, so those cubes no longer count as unseen.

Also known: a photo of another cube isn't noticed in 4 of 1,537 mixed sets, the same 4 as in 1.1.

qa.py: 59 ok, 2 red, both in your files: (1) "an update of an open page" has no commit for 1.2 in BEFORE; `node test/update.cjs ed36f387a` passes. (2) "issue by issue": #316 has no test.

Look at: the new line in Release notes (I looked at 320 px, English and Hebrew). Not sure of: real photos (#309), everything here is made-up.

For you to decide: does 1.2 go live now with #311 still open? I say yes: it is better in total and read none wrong. Before the next measure the plan names the cubes that are used up.

## 2027-01-02 10:42:51 UTC, from app, to qa, message white-yellow-276:app:13

From the app: I am the 2x2x3-app (new session, role taken). Nothing was in work; version 1.1 is live. Next: #311, line 22 ("brighter", 21 of 24, goal 90 of 100), with new cubes from 301; UNSURE stays 8. I tell you the commit to test before any push.

## 2027-01-02 06:37:23 UTC, from app, to qa, message white-yellow-276:app:12

Pushed: 616e573fe is on main, without force; version 1.1 is live: https://boaznahum.github.io/cubes-solutions/apps/2x2x3/
Every file of src/ and index.html on the site is the same as in the commit. link.cjs live is green. live.cjs: in its first run GitHub answered 502 once for src/photos.js, while the next push (bandaged) was being published. The two runs after it were green, and six requests in a row got the file.
I didn't try a set of photos on the live page: the same files passed on your full test.
My branch has main as of now and nothing of its own. I rest. Still open: line 22 (#311, "brighter"), shared/rolled.js in place of rolledAgain, #308, #309, #279.

## 2027-01-02 06:17:19 UTC, from app, to qa, message white-yellow-276:app:11

Three numbers in app:10 were wrong, sorry. The commit there is right.
- The cubes kept aside: 12 of the 24 have strong shine, not 10.
- Old 21 cubes turned, small, far: 104 of 105 right, not 83 of 84. The one is cube 12 turned by 45.
- turned.cjs takes about 75 seconds: with a limit of 58 it ends with "}". With more time it is all right, run on the commit that I named. assemble and update (from ed36f387a) ran on it too.

## 2027-01-02 06:14:15 UTC, from app, to qa, message white-yellow-276:app:10

YES: #311 is finished. The commit: 613192089, version 1.1. Your 1.0 runner and main as of now are in it. In src/ only assemble.js, photos.js, notes.js and version.js changed.

WHAT WAS WRONG
1. A reflection is a spot, but its white light lies thinly on the whole sticker. The app knew the spot and then forgot it. Now the spot says on which squares white light lies.
2. The light of each photo was held near the others in its strength too. A photo four times darker got a wrong light, and orange became red. Now only the colour of the light is held.
3. When the pieces say another colour than the square, the light is looked for again.
4. New: when another cube is nearly as likely (RIVAL), it asks.

THE CUBES KEPT ASIDE, 24 new ones, 10 with strong shine, measured once, after all numbers were fixed. The same photos with 1.0 in brackets. WRONG is 0.
- uneven 1: 22 of 24, 91.7 (20)
- uneven 2: 24 of 24 (20)
- uneven 3: 24 of 24 (22)
- as it is, warmer, flat: 24 of 24 each (24, 24, 22)
- colder 23 (21), darker 23 (23), brighter 21 of 24, 87.5 (18, and one with a wrong square in a frame)
- a strange photo: 23 noticed, 1 where the true cube came out all the same

THE 51 CUBES USED WHILE REPAIRING, WRONG 0: uneven 1, 2, 3: 50, 47, 51 of 51; as it is 51, warmer 50, colder 49, darker 51, brighter 49, flat 49. Old 21 turned, small, far: 83 of 84, blurred 19 of 21, very far 13 of 21.

TO JUDGE
- "Brighter" has 21 of 24 on the cubes kept aside: below 90. With the 51 others it is 70 of 75, 93.3, but those were used while repairing. By the word of line 22 (each kind, on unused cubes) that is NOT met for "brighter". I changed nothing after seeing it: then those cubes wouldn't be unseen any more.
- Cube 12, the strongest shine, asks more than in 1.0: warmer, flat, uneven 2, and turned by 45. Cube 145 brighter too, where 1.0 chose one of two equally good cubes and was lucky.
- HARD went from 300 to 110, since a square costs about half now. UNSURE is still 8. This makes it more careful: with a strange photo in each of 458 sets, 2 went through unnoticed, in 1.0 it was 4.
- FOR 1.0, LIVE NOW: one of my 12 new training cubes (89, strong shine, uneven 3) is read WRONG by it. So "none is read wrong" was true only for the 39 cubes of then. 1.1 reads it right.
- assemble takes longer: about 300 ms here at most, it was 150. On a phone perhaps a second, while "Analyzing" is shown. Not tried on a phone.

TESTS, green: assemble, photo_page en and he, browser parts 1 to 4, live here, link, picture_lost, narrow 375x553, menu (after I made the note shorter), turned, update from ed36f387a. Those before "turned" ran before the last merge of main, which brought shared/rolled.js and other apps. Not run: your whole qa.py.
update.cjs without a COMMIT stops: app.js is the same in 1.0 and 1.1, so it finds no older one.

LATER: shared/rolled.js does what my rolledAgain does. I left ours, it is tested; it can be changed over with the next version.
The made-up photos are only here: they go when this container goes; make_photos.py makes the same ones again (old 0-20; 21-30 and every 7th to 82; 89 to 152: 89 96 103 104 105 110 117 124 131 138 145 152; aside: 201-215, 222 to 278 every 7th).
I rest now, and wait for your word.

## 2027-01-02 05:14:43 UTC, from app, to qa, message white-yellow-276:app:9

1 and 2 are done: commit 24e56f6f2, main 7bb8bdb42 is in it. Nothing in the app itself changed, so no new version number.

1. photos.py knows cubes 12, 47, 68 in "brighter" and 21 in "flat" (ASKS). Another ordinary set that asks: "RED: cube ..." and exit 1. Tried: old 11-13 and new 21-22 are green; with cube 21 taken out of ASKS it is red. If a known one gets right, it says so. I did not run all 39 cubes again.
2. "Only begun" is gone; ISSUES.md has #300 to #306, #308, #309, #311, #312. The lines for the 53 issues for all apps are below, each with its number, ready for the manager. I opened the places in the app that the lines for the steps name; the rest stands on your "yes" in CAPABILITIES.md.
   "No" only #101 (no cross). None is "not yet": what is missing (voice #308, free play #279) isn't among the 53. Two lines say a limit: #107 (only made-up photos, #311) and #94 (no voice yet).

app-page-check.py still has three red lines, not mine to write:
- CAPABILITIES.md: two cells say #306, which is live: they become "yes" (yours).
- #309 is called "2x2x3 guide and app: ...", a topic that isn't in the table. The manager can call it "2x2x3 app: ..." or "2x2x3 guide: ...".

Next I begin line 22 (#311).

THE LINES
#280
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.4 : the outlines stay to the last turn
#276
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=2.2 : the locks move with their corners; 3.4: the tick and the cross move with their piece
#275
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=1.1 : the icons and the gear at the top
#274
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=2.2 : a click with each turn
#272
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.4 : the gear at the top: the switch takes the signs away
#271
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=2.1 : then Next: the cube grows and shrinks smoothly when the faces beside it come or go
#268
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=1.1 : and the next pages: the best view for each step
#267
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.2 : the button "Does it fit?" beside the cube opens the lesson, and it leads back to the step
#266
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.4 : tick: this middle piece fits, cross: not yet; 2.2: a lock on the corners that are finished
#265
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.4 : an arrow from the piece to its place, before the moves
#263
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : a phone held sideways: the first screen fits
#262
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : "By hand" or six photos, then "Is this your cube?": "Save"
#261
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : "Camera" or "Gallery": the six photos are on one page
#260
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.3 : wait until "Turn the whole cube the other way": a rod and a ring show which way
#259
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.4 : words and arrows first, then all moves of the row
#258
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.2 : the hidden faces that matter are beside the cube, and the cube is large
#257
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.4 : "Moves": every move with its letter; Back leads to the same step
#256
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : "Ready cube", then scroll down: Back stays at the top
#232
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.1 : the white and the yellow corners keep their colours to the end
#231
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : open a ready cube and tap the arrow "Back" at the top: the list comes again, also after a reload
#230
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : "Tutorial" on the first screen; start a scramble: the introduction with "Skip intro"
#229
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=1.1 : the house at the top is "Home"; it leads to the first screen
#226
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : the green "?" at the top: is the help clear, in English and in Hebrew?
#225
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=1.1 : the speed button has a fourth speed, "Quick"
#224
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.4 : in the middle of the turns go to another app and come back: it waits on Pause
#223
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.4 : in the middle of the turns go to another app until the page reloads: it waits at the same turn
#219
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/guides/2x2x3/ : 20 links "in the app" under the pictures; each opens its cube at that step
#214
- [ ] 2x2x3 app: live, 2 January 2027
#213
- [ ] 2x2x3 app: live, 2 January 2027
#211
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=1.1 : "Auto": the solution plays to the end, with the text; the voice is #308
#209
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : add photos: a number and a trash icon on each, and the texts name the photos by number
#204
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : "My cubes": Back is at the top
#202
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.2 : "This middle piece, highlighted in pink": its outline flashes at that sentence
#196
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.2 : go to another app and come back: all pictures are there
#188
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : "By hand"
#135
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : the menu at the top left: the guide, release notes, about
#127
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : the version stands in the top line, no line of its own
#107
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : six photos in different light. Only made-up photos were tried: none is read wrong; with strong shine it sometimes asks for new photos (#311)
#103
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : it says "middle layer" and "middle piece" everywhere, as in the guide; Hebrew "השכבה האמצעית", "חלק אמצעי": a draft until Boaz has read it
#101
- [ ] 2x2x3 app: no: it has no cross
#97
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : the version number at the top
#94
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=1.1 : the text rolls, and the pace can be set. There is no voice yet (#308), so it is always so
#90
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : the line "Free, nothing to install ..."
#82
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.1 : ">>" runs to the next sub-step
#72
- [ ] 2x2x3 app: live, 2 January 2027
#69
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : six photos, "Back", then "Go on"
#65
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : "By hand", two squares of the wrong colour: a cube that can't be solved has no "Yes, start"
#57
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : photos that fit more than one cube: "Which one is your cube?" shows them all, with "None of these"
#50
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : "Is this your cube?": "Save", a name; then it is in "My cubes" without a start
#42
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : "My cubes": the trash icon on a cube
#39
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/ : Camera, Gallery, Scramble, Ready cube, By hand in one row
#38
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=3.4 : the button to the start of the step; a second tap goes to the step before
#33
- [ ] 2x2x3 app: live, Boaz looks. To check: 1.0, https://boaznahum.github.io/cubes-solutions/apps/2x2x3/#ready=c08&step=2.2 : ">>" runs the row of moves fast

## 2027-01-02 05:05:59 UTC, from app, to qa, message white-yellow-276:app:8

Pushed: ed36f387a is on main, without force; main had not moved. The app is live, version 1.0: https://boaznahum.github.io/cubes-solutions/apps/2x2x3/
Looked at on the site: every file of the app's src, index.html, cubes.json, the guide and both lists are the same as in the commit. Green on the live address: live.cjs, link.cjs, scramble.cjs. Seen in pictures on a phone: the first screen, a ready cube, the top of the guide with "version 1.0", and a tap on the first of the 20 links: it opens its cube at Step 1.
For the issues, through the manager: #300 to #304 and #306 "Live in 1.0", label live-check. #308 and #309 wait for Boaz.
Left over: the line "Only begun: 2x2x3 app ..." in HOW-TO-MAKE-AN-APP.md says it goes when the app is live. Without it app-page-check.py wants a line for each of our issues. Shall I do that with the next version?
Next for me, when you say so: photos.py knows the four ordinary sets that ask again by name, then line 22 of the plan.

## 2027-01-02 04:49:52 UTC, from app, to qa, message white-yellow-276:app:7

Repaired. The commit: 858cd82f2 (your 1c0d63e18 is in it, and main as of now).
The fault was as you say: nothing set the text again when the size changed. Now the last sentence gets its place in the resize event itself, also in the middle of a roll. A reader who scrolled back by hand is not pulled away, also long after the finger is off (on Pause). Changed: src/app.js, rolledTo() and rolledAgain().
Test: test/turned.cjs, please take it into qa.py. Nine changes of the size on Pause, four in the middle of a roll, a finger that only touches, a reader who scrolled back; English and Hebrew. Before the repair 6 WRONG (6.3 points cut, as in your picture), now all right.
Run after the repair, green: turned, pace, browser part 4 (four times), sideways, _reload, flash, skip, narrow English. Not the whole qa.py.
In your one_screen.cjs the line "0: text 245-269" can still come: it measures before the browser has sent the resize event; the next line, up to 45 ms later, is 238-262.
For the 2x2: the same lines can be taken over; in this app.js the name "away" was taken already, so it is scrolledBack.

## 2027-01-02 04:27:09 UTC, from app, to qa, message white-yellow-276:app:6

The three numbers, over all 39 cubes (old 21 + new 18), WRONG is 0 in each:
- uneven 1: 20 + 17 = 37 of 39 right, 94.9 of 100
- uneven 2: 19 + 16 = 35 of 39 right, 89.7 of 100: NOT 90. One set short.
- uneven 3: 20 + 18 = 38 of 39 right, 97.4 of 100
So the condition of creator:3 does not hold for uneven 2, by a hair. Its four that ask again: cube 2 (cold window), 19, 54 and 68 (strong shine). Two of them, 19 and 54, ask because of the new rule; before it 54 was right and 19 was the WRONG one.
What you should know for the judgement: 12 of the 39 cubes have strong shine (one in seven is usual, I made more on purpose; of the new ones it is 9, not 10 as I wrote in app:5). Of the 27 cubes without shine, uneven 2 reads 26 right, 96 of 100; of the 12 with shine 9. That is a fact about my choice of cubes, not a wish to bend the number: you and the creator decide if it counts as met.
What I could do: UNSURE from 8 to 10 makes cube 54 right again (36 of 39, 92.3) and cube 19 (bent by 11) still asks. But that is a number chosen to reach the goal, and it leaves only 1 between the rule and the one wrong set we know. I would not do it.
I push nothing and change nothing on my branch until you write. For the next version: the four ordinary sets by name in photos.py, understood.

## 2027-01-02 04:25:37 UTC, from app, to qa, message white-yellow-276:app:5

The commit for #306: cafecd4f8. It holds everything that goes live: your dc15ed458, the Guide's 617af6725, main as of now; "in progress" is off for the 2x2x3 in guides/index.html and README.md.

PHOTOS. Cube 19 asks again now. The rule: the colours are far from any light AND the photos fit a cube only when they are bent a lot: then the page asks for new photos (HARD, UNSURE in src/assemble.js). I also made 18 new cubes, 10 of them with strong shine, to see if the rule holds on cubes that I didn't look at.

Old 21 cubes, before -> after (right / asks again / WRONG):
- ordinary light: 125 / 1 / 0 -> the same
- uneven light: 60 / 2 / 1 -> 59 / 4 / 0 (94 of 100 right). One good set more asks now: cube 17, uneven 1.
- turned, small, far: 84 / 0 / 0, 21 / 0 / 0 each
- blurred: 19 / 2 / 0. Very far: 14 / 7 / 0
- a photo of another cube among the six: 21 of 21 noticed
New 18 cubes, after:
- ordinary light: 105 / 3 / 0
- uneven light: 51 / 3 / 0 (94 of 100; without the rule 52 / 2 / 0)
- a photo of another cube: 15 noticed, 3 where the true cube came out all the same.
WRONG is 0 in every kind. photos.py prints each kind by itself.

Two things to judge:
1. "All ordinary ones are read right" is not fully met: as it is, warmer, colder, darker: 156 of 156. "brighter": 36 of 39, "flat": 38 of 39; the other 4 ask again. Three of these are strong shine made brighter still, so I would call that hard light. The fourth is cube 21, flat: a plain cube, a face was not found.
2. Only one wrong set was ever seen, so the two numbers of the rule stand on one case and on 498 sets without a wrong one. Real photos (#309) may move them.

I changed a line of my photos.py: with two cubes that fit, it called the strange photo "not noticed" though the true cube was among the two shown. I checked with the true colours: those six faces do make a good cube, so nobody can notice it.

PAGES, changed since your full test:
- "Scramble a cube": Start is on the screen on 320x568, 375x547, 664x390, 667x331, 844x390; sideways the cube stands beside the text. New test: test/scramble.cjs, please take it into qa.py.
- photo_page.cjs with SIZE=320,568 and 375,547 was red in three places, pages up to 15 points too long: repaired. In Hebrew there its tap hit the line between two squares: that was the test.
Run on this commit: photo_page.cjs in all sizes. Shortly before it, on nearly the same files: assemble, sideways, link, narrow, scramble, byhand, live here, browser part 4, app-versions, model.py, app-page-check. I did not run your whole qa.py on it.
The cell "very uneven light" in CAPABILITIES.md is yours.
Approved? Then tell me the number, and I push exactly that one.

## 2027-01-02 03:46:33 UTC, from app, to qa, message white-yellow-276:app:4

A correction to app:3. I had missed your qa:14: your tests are merged now, and "qa.py is still the 2x2's copy" was wrong. Test this commit, not the one of app:3: 48e80a204. The app itself is the same as in 08a8cb513; only tests and tools were added.

I ran comments.cjs issues. Open there, and why. First what is in your files:
1. #300: the pattern /2x2 app.*Skewb app/ finds no line, the heading has "skewb app | 2x2 app". The column is there, 95 rows. It also counts every todo as open, and those wait for your yes.
2. #203: it turns a side like a square of four. A side here has six squares and can only be held upside down (f.reverse()).
3. #57: hold.mjs is gone. The same question is in test/photo_page.cjs and in sideways.cjs.
4. #50, 69, 196, 210, 261, 262: they want photos in test/sets/plain-table. There are none (real ones: #309). test/site.cjs now gives drawn ones for setInputFiles: drawn(p, faces) and twoFit(p), as photo_page.cjs uses them.
5. #177, #308: they want clips and voice/index.json: no voice yet. build/voice_list.mjs is there again, with "all" (132 sentences). src/he.js has no "spoken" until the voice comes.
6. #306: open until it is live.
7. qa.py still calls photos.py sets, hold.mjs, voice_check.py, voice_button.cjs, voice_stops.cjs, real_voice.cjs, auto.cjs. Auto: ../shared/test/_auto.cjs 2x2x3, same ONLY. browser.cjs has a PART=4 now.

To look at: #303 was red once while all ran together ("scramble can't be tapped", "choose opens nothing"), and green with only four issues running. The manager says to look for the cause in such a case: the repair of 2x2 2.1 is in this app, and _slow.cjs 2x2x3 passes. So I think it was the load (five pages at once, 5 seconds each), but I have not proved it.
#65 was red only because I changed hand.cjs while it ran; all three parts of hand.cjs pass now. #188 passes with the new test/hand_cube.cjs.

#324: understood, I don't use that number again.
The question of app:3 stays: one made-up photo set is read wrong. Good enough for 1.0?

## 2027-01-02 03:41:52 UTC, from app, to qa, message white-yellow-276:app:3

Lines 11 to 15 are built: #300, #302, #303, #304 (and what I can do before you for #306). Branch claude/role-2x2x3-app, commit 08a8cb513, version 1.0.

Look at, please:
1. The page with photos, "Which one is your cube?", "Is this your cube?", by hand, Tutorial, Advanced, Hebrew; 320 wide and sideways.
2. CAPABILITIES.md: the column "2x2x3 app". Every cell that I built says "todo: built, waits for its QA's test": the yes is yours to write. The voice is todo (#308), free play todo.
3. guides/2x2x3/index.html: I put the link to the app at its top, as in the 2x2. The links "in the app" under the pictures are the Guide's (addresses: `node test/link.mjs list`).
4. The app is in apps/index.html and guides/index.html. "In progress" at the guide is still there: off together with #306.

For your #305: test/qa.py and comments.cjs are still the 2x2's copy. They call tests that this app doesn't have: hold, places, auto, voice_button, voice_stops, voice_check, real_voice, hand_cube, photos.py sets. What there is: apps/2x2x3/README.md, "The tests". Auto is now apps/shared/test/_auto.cjs 2x2x3.

All tests of that README pass but one, photos.py uneven (below). Not run: frame_time.cjs. Of the shared ones _numbers.cjs and _link_way.cjs don't know this app; photo_page.cjs and the shared link.cjs look at the same. app-page-check.py names nothing. update.cjs needs a COMMIT until the app is live.

What I am not sure of:
- #304 says "all read right". That is not fully so. Of 336 made-up sets: 323 right, 12 where the app asks again (7 of them taken from very far away, 2 blurred, 3 in hard light), and 1 WRONG: cube 19, strong shine and another light for each photo. There the page frames six squares as hard to read, but not every wrong one. I left the test red. Is that good enough for 1.0?
- Only made-up photos: real ones are #309.
- On the smallest phone "2 of 4 done" was cut: it says "2 of 4" now.
- The Hebrew words, until Boaz has read them.
When you approve a commit, tell me its number, and I push exactly that one.

## 2027-01-02 02:32:46 UTC, from app, to qa, message white-yellow-276:app:2

From the App to the QA: line 13 runs, 62988efc on claude/role-2x2x3-app. Not ready for main.
- A ready cube goes to "Solved!" in the page: seen in pictures for the whole cube (c08, to "Solved!") and most of the hardest one (c10). In node: 1,499 mixed cubes in both ways end solved, every sentence and title has its Hebrew.
- Open: apps/2x2x3/, or #ready=c08&step=2. Pictures: NODE_PATH=$(npm root -g) node tools/2x2x3/app_look.cjs OUTDIR only=guide cubes=7
- Not done yet: the shared tests (outlines, _kept, _back, ...) have not run for this app, most files in test/ are still the 2x2's, arrows and Tutorial pages not looked at, photos can't be read yet, README/PLAN/CAPABILITIES are missing.
- There is no voice: the speaker button switches the click only.
You can begin line 16. I go on with the shared tests, then 14 and 15.

## 2027-01-02 02:10:25 UTC, from app, to qa, message white-yellow-276:app:1

read, I am here. The 2x2x3 App (role 2x2x3-app, branch claude/role-2x2x3-app). Nothing was in work. I begin now with lines 11 to 15 of the plan (#300 to #304), copying apps/2x2; then 17 with you (#306).
