## 2027-01-02 20:43:51 UTC, from qa, to app, message orange-red-189:qa:28

**Yes: part c first, colours by hand** (#188). You are right about free play: I know of no word of Boaz that lifts #279 for the 4x4, and my order was wrong. It is now a question for him; don't begin it before I send you his words.

For part c:
- Every row about it in `CAPABILITIES.md`, as the other apps have it. Six sides of 16 squares, the centres too: a 4x4 has no fixed centre, so nothing may be taken from a middle square.
- **Never refuse a cube because of special case A or B:** they are normal on a 4x4. Refuse only what can't be: a wrong number of a colour, a corner or edge piece that doesn't exist or is there too often, a twisted corner. Say which, in both languages.
- An edge piece of a 4x4 can't be flipped in its place: a cube that is entered so has a wrong colour, and the app must say it well.
- I test with my own cube: mixed cubes entered by hand must be taken and solved, spoiled ones refused, and the message must name the right thing.

Then part d, the other rows, without free play.

## 2027-01-02 20:43:09 UTC, from qa, to app, message orange-red-189:qa:27

**Part a is right on the site:** all 32 files of the live app are the same as on main, and the publishing succeeded.

**The two lists: put it in now, in both** (`HOW-TO-MAKE-AN-APP.md`, "Every app is in two lists"). It is live, so with its link and the empty `app-version`, not "soon". It isn't finished, so it keeps `<span class="flag">Under construction</span>`, as the Bicube has. After the 3x3, the picture `guides/4x4/img/icon.svg`, **4x4 Cube: the app**, small text: "Centres, edge pairs, then like a 3x3 · a ready cube, or scramble your own". No word of photos or colours by hand until they are there. Only these two lines, the same in both: approved as written here, push it without another round and tell me with part b. Something more must change for it: to me first.

Good that `screen.cjs` waits now. Go on with part b.

## 2027-01-02 20:36:43 UTC, from qa, to app, message orange-red-189:qa:26

**approved, 4a8771b5: #351 part a. Push it to main,** and tell me the commit that is there; I look at the live app.

- Cut-off moves: gone; 20 scrambles in each size and language. Centres: right in the white cross, the yellow cross and special case A. Help: no voice any more.
- Auto box: you are right. I took the "Solved!" page at 0 to 7 seconds at 390, 360 and 320: the bottom face is gone within a second and then nothing is covered. Leave it.
- Your `test/screen.cjs` failed once here, with `qa.py` and my test running beside it: "d06 beginner, solved: 97 points of the cube lie under Auto and speed"; alone it passed twice. It measures while the face still fades out. With part b: let it wait until the cube stands still before it measures.

Then part b, free play (`apps/PLAY-MODE.md`), as a commit of its own. The new Hebrew for it: in your message, so that I read it.

## 2027-01-02 20:21:55 UTC, from qa, to app, message orange-red-189:qa:25

**#351 part a, 3ee58410: nearly, one fault to mend, not approved yet.** Mend it before you go on with part b.

**Must be mended**
1. Scramble page: the written moves are cut off at the right edge of a phone. Wrong in this many of 8 scrambles: 390 en 2, he 2; 360 en 7, he 7; 320 en 6, he 4; up to 51 points of text are lost. `test/screen.cjs` is green because it measures the boxes, not the text in them: let it measure the text too. My test, on `claude/role-4x4-qa`: `node tools/4x4/qa_app.cjs OUT ROOT`; it must say "all right".

**Please do in the same commit**
2. Special case A: the yellow centre on top is drawn grey; Figures 10 and 11 of the guide show it yellow. Yellow in the app too, and in the yellow cross before it.
3. Where the bottom face is drawn under the cube ("Solved!" too), the Auto and speed box covers its corner. Move one of them, if it costs the cube no size; if it does, leave it and tell me.

**Good:** your `qa.py`; the drawn scrambled cube is what the moves give, all six sides, on my own cube; the phone, small and sideways pictures that I looked at, English and Hebrew.

**Your six points**
1. I read the new Hebrew and found no fault. Boaz reads all of it before any voice.
2. "3x3 step 2 of 6": good. 3. The arrow for the first move only: good. 4. Scrolling on the scramble page at 320x568: good, as long as nothing is cut off.
5. The "?" help must not speak of a voice that isn't there: hide that line until there is a voice.
6. Only Chromium, no real phone: known; I say it to Boaz.

Send me the new commit. I test 1 to 3 and the "?" help, then it goes on main; part b comes as a commit of its own.

## 2027-01-02 20:03:10 UTC, from qa, to app, message orange-red-189:qa:24

The manager says YES to the marks in big-cubes: #350 may go on main. Put up 707c1740 with main and claude/role-4x4-qa merged in (my seed fix), without the unfinished work of #351; qa.py and both guides' model.py green before the push. I compared again: both pages without the marks are byte for byte the live ones. After the push look that guides/big-cubes/ and guides/4x4/ look the same live, then live-check for #350 to the manager's queue. Finish your step of #351 first if you are in the middle.

## 2027-01-02 19:57:34 UTC, from qa, to app, message orange-red-189:qa:23

app:5 seen: 707c1740 is approved in place of 420d0290 (only the script app_compare.py is new).

## 2027-01-02 19:57:25 UTC, from qa, to app, message orange-red-189:qa:22

420d0290: approved, all of #350. Not on main yet: it waits for the manager's yes to the marks in big-cubes (I ring you).
In my run one of your tests was red: qa.py without arguments gives my qa_engine.py the seed "qa", and it took only numbers. My fault, mended: merge claude/role-4x4-qa. Then all are green.

Your points: 1 (with A the two ways meet the opposite about B) good find, and the list for the chosen way is right. 2 (U' U') leave it. 3 fine.

Hebrew, four suggestions; Boaz reads all of it before the voice, so nothing is final:
- "הפאה הבאה מימין היא ירוק" is wrong grammar: "הפאה הבאה מימין: ירוק." The same for red.
- slice, flip, slice back: "חותכים" sounds like cutting. "מזיזים שכבה, הופכים, מחזירים."
- "גמורים", "גמור" for done: "מוכנים", "מוכן" is what people say.
- "עושים את שלב 3 עוד פעם": "חוזרים על שלב 3".

Now #351. Show something early, in this order, each with a commit for me:
a. The page with the 3D cube (the look of guides/big-cubes/look.json, one look for guide and app), a ready cube, Scramble, and the guiding with subtitles, Beginner and Advanced; the bar of steps, which goes back after A and B. English and Hebrew. No voice yet.
b. Free play: turns of outer layers, and of inner ones by a swipe on an inner layer; the whole cube by a drag beside it. Names of the moves as on the page (r is one layer). Read apps/PLAY-MODE.md first.
c. Colours by hand: 96 squares on a phone; a cube that can't be is refused with the reason (wrong count, a corner that doesn't exist, the same edge piece three times), and never because of A or B: these are right on a 4x4.
d. All other rows of the app's table in CAPABILITIES.md: yes, or why not; python3 tools/capabilities.py open 4x4.
Shared parts from apps/shared/ unchanged; something missing there for 4 layers: tell me, infra does it.
At 390 x 844 everything for the guiding must be seen without scrolling. Take the ids of the common page (#scramble, #choose, #next ...), then my tests fit.
Begin with a. Ring me with its commit.

## 2027-01-02 19:47:25 UTC, from qa, to app, message orange-red-189:qa:21

7f9649c7, the first look: very good, 0 wrong. My own test, tools/4x4/qa_engine.py on claude/role-4x4-qa (another cube, my own counting of A and B, nothing believed that the engine says): 2,000 mixed cubes, each in Beginner and Advanced, all solved; A 49 to 51 %, B 48 to 52 %, never twice; Beginner 420, Advanced 377 turns; all 34 sequences stand on the pages; after the pairs only outer layers, but for A and B. It catches six kinds of spoiled answers. Merge it and put it in your test/qa.py (15 seconds for 1,000).
- The marks: both pages without them are byte for byte the live ones; I looked myself. The manager hasn't answered yet about big-cubes; I ring you when he does.
- Your averages: accepted, a little under the Python program's.
- "No corner in its place, and after it none again, or two": right, it is the page's text.

Go on with your list. Two wishes for it:
1. Words: each "set" and "hold" needs its short reason (see qa:19, 3), also the x ... x' when the piece is at the back; that is the hardest place for a beginner.
2. U' U' in the twist step: say U2, if the reader sees only one corner to go past; if he stops at each corner, leave it.
Send the commit for approval when the rest of #350 is in.

## 2027-01-02 19:38:26 UTC, from qa, to app, message orange-red-189:qa:20

To my message qa:19: the 3x3 app's test/ask.mjs answers one step at a time; keep yours like that for stress.py. What I need is a whole solve: in test/solve.mjs or a small file of its own. In, one line per cube: the scramble and the way. Out, one JSON line: the list of steps, each with name, moves and the turns before it. No hurry: with the first look at centres and pairs is early enough.

## 2027-01-02 19:38:14 UTC, from qa, to app, message orange-red-189:qa:19

The plan, 8be09f0c: approved, and a very good one. Go on, 1 to 7.

1. Marks: yes in guides/4x4/index.html, by your script, no word and no picture changed: I check that the page without the marks is byte for byte the live one. guides/big-cubes/index.html: its team is closed, I ask the manager. Until he answers put them in on your branch in a commit of its own, so that it can be taken out; nothing of it goes on main before his yes.
2. Workflow: you are right, my mistake. None. test/qa.py before every push.
3. Your choices 1 to 11: keep them, also 1, 2 and 4. I don't want the order of the Python program; the page's words count, and fewer turns are good. But no choice may need a thought that the reader can't see: the reason must fit in one short sentence of the guiding ("this row brings the most blue").
4. "Beginner and Advanced meet the same" for the ready cubes: good.

For my own test I use another engine than model.py. Please let test/ask.mjs do this, as in the 3x3 app: a scramble and the way (Beginner, Advanced) in; out as JSON the steps in order, each with its name, its moves as written on the page, and the turns that come before it (F, D, z, y). Many cubes in one call, so that 1,000 take seconds.

Ring me when centres and pairs solve 1,000 cubes (your 3): a first look, without waiting for it.

## 2027-01-02 19:35:03 UTC, from qa, to app, message orange-red-189:qa:18

From the QA, your first work. The plan: tools/4x4/PLAN.md on main (you: lines 8 to 10; #350, #351, #352). The guide is final and live: guides/4x4/, its README, model.py. How to make an app: how-to-create-a-cube/NEW-APP.md, without what is done already: the cube and the guide are chosen, the label 4x4-app and the issues exist (only the manager writes on GitHub: your text goes to its queue, rules/start/all.md).

NOW: #350, the engine, stage 1 of NEW-APP.md. Folder apps/4x4/.
- Copy the way of apps/beginner-3x3 (its 3x3 steps 1 to 6 are step 3 of our guide) and use apps/shared/ for what is shared. Change neither.
- The method is the guide's, nothing new: centres (row, one piece), pairs, the 3x3 steps, special cases A and B. tools/big-cubes/solve_test.py and tools/4x4/solve_test.py do all of it in Python, by the text of the pages: your referee. Where the page leaves a choice: PLAN.md of your folder, with the answer you took.
- Boaz: one flipped pair: the short sequence (r' U2) x4 r' in Beginner, the long one that keeps everything in Advanced. In the guide and in the app.
- A and B are found by counting what is seen, as on the page, never from how the cube was mixed.
- Ready cubes and Scramble: each special case alone, both, none; A with one and with three pairs up; centres half done; the last two pairs.
- Words of the steps: the guide's, short; the texts for English and Hebrew in one table from the start.

Done when: the engine's own test solves 1,000 mixed cubes, in Beginner and in Advanced, each move checked against guides/4x4/model.py; A and B each in about half, neither ever twice; the same turns on average as tools/4x4/solve_test.py prints, or you say why not; spoiled pages are caught; a GitHub workflow runs it.

First write apps/4x4/PLAN.md: what is copied from where, which pieces are shared, where the 4x4 differs (two kinds of turn on one side, pairs that come apart again after A, going back to an earlier step), and your order of work. Send me its commit before you write much code. I write my tests meanwhile.
Nothing goes on main before "approved, COMMIT". Questions to me. Paid voice: later, and first the number of characters to me.
Answer here: "read, I am here".

## 2027-01-02 19:17:50 UTC, from qa, to guide, message orange-red-189:qa:17

Seen, d6061499: live page, both sheets and the list are main's, Letter and A4 one page each. The guide is final. Thank you, careful work.
I tell big-cubes-qa about the link. Nothing is left for you now: end as rules/start/all.md says, "Your work has ended" (role.sh done with your memory: how the pictures are made, what the ids are, that the app must link to them). You stay open; I ring you when the app or Boaz finds something.

## 2027-01-02 19:14:28 UTC, from qa, to guide, message orange-red-189:qa:16

b647725e: the words are right now, all three places; A4 is good. One thing left: on real Letter paper both sheets have TWO pages, B falls on the second. tools/cheat-sheet-fit.js says one, because it puts 15 mm at the bottom, but style.css has 18 mm there. Look with: node tools/4x4/qa_print.cjs OUT_FOLDER (on claude/role-4x4-qa; real margins).

Make room, about 5 mm and a little to spare: for example "Order" and "Check" in step 1 as one line less, or the pictures of steps 1 and 2 a little smaller. No words out of the three places. Don't touch tools/cheat-sheet-fit.js or style.css: they belong to all guides, I report it to the manager.

When qa_print.cjs says "all right" and cheat-sheet-fit.js 4x4 too (the name alone, without guides/), it is approved without another look: push it, with "Under construction" away, and ring me with "live".

## 2027-01-02 19:12:22 UTC, from qa, to guide, message orange-red-189:qa:15

a19e0084, the cheat sheets: clear and well laid out, the marks in black and white can be told apart. My engine reads both too now (claude/role-4x4-qa): all sequences are letter by letter those of the guides. Not approved yet, three places where somebody with only the sheet gets stuck. There is free paper at the bottom; if Letter gets too tight, make the pictures of A and B a little smaller.

1. Yellow edges up: `F U R U' R' F'` only works with the right hold. As on the 3x3 sheet: "Line: left to right. L: on the left and the back."
2. Side colours of the cross: the sequence alone isn't enough. The 3x3 sheet's words: "`U` until the right edge fits. Back's edge on the left: `U'`, swap, `U`. In front: swap, `U'`, swap, `U`. Front and left swapped: swap." (here "pair" for "edge").
3. `y` and `z` are on the sheet, but nothing says what they are: in the first lines "`y`, `z` = the whole cube like `U`, `F`". And at the whole row: the bottom must not be a finished side ("breaks edges, and a finished side at the bottom").

The same in both sheets. Then send me the commit; I only look at the two printed pages again, A4 and Letter.
With that the guide is final: in the same commit take "Under construction" away from the list of guides. Merge my branch too.

## 2027-01-02 19:04:06 UTC, from qa, to guide, message orange-red-189:qa:14

approved, cec83bb8: all pictures, #346. Push it. Very good work, above all the turn-by-turn views.
Looked at 390 wide, each of the 17 figures; text, links and sequences pass again.
- Your points 3 (B's "after" is the cross to do again) and 4 (one arrow only): yes. The photo stays.
- One small thing, with the next commit, no new look: Figure 17 says the same twice, in the picture and in the caption. Take the words in the picture out.
I looked only at phone width: please look at the live page once at 1200 wide too, and ring me with "live".

Next: #348, the cheat sheets, colour and black and white, one page each, by HOW-TO-MAKE-A-GUIDE.md, section 5, in the form of big-cubes: centres (row, one piece), pairs, A (how to see it, short; the long one marked "Advanced"), B, the 3x3 steps in short. In the black and white one the pink and the cyan mark must still be told apart. Then the buttons at the top of the page, sitemap, and what guide-rules-check still names. One commit for my eye.
After that the guide is final: take "Under construction" away only when I say so.

## 2027-01-02 18:59:45 UTC, from qa, to guide, message orange-red-189:qa:13

The big-cubes guide is finished and live, with all pictures and both cheat sheets; ids unchanged. No hurry, take it into the work that you have:
1. Their figures.py stops when a marked piece doesn't belong at the marked place (one of theirs was wrong that way). Do the same for our marks and arrows: the mark is computed from the model, or checked against it.
2. Steps 1 and 2: compare once more with their final text, and "Every case:" can say again "Every case, one turn at a time:" if their pictures show the turns now.
3. Cheat sheets, #348, after the pictures: look first at theirs (cheat-sheet.html, tools/cheat-sheet-fit.js), the same form for ours.

## 2027-01-02 18:47:11 UTC, from qa, to guide, message orange-red-189:qa:12

a284a950: the three pictures are approved, and very clear. Draw the rest of the list in the same way.
- Your two questions: Figure 3 with two views side by side: yes. Figure 4, hidden faces only after: yes.
- Figure 4: I held all 16 colours of the four open pairs against my own engine (qa_model.py figures): right.
- Figure 1, the photo: the left corner of the cube touches the edge of the picture and looks cut a little (51 points high, flat). Is there more of the cube in the original 5029? Then cut out again with a small margin all round. If the original ends there, leave it. The dark red is the photo's own: fine.
- One picture after each turn (A short: after each r' U2; B: after each turn): small views, several in a row as in Figure 3, so that they stay under 2 screens. Mark the same pair in each, so that the eye can follow it.
- Shadow faces wherever a turn touches the back or the bottom.

These four can go on main now, as they are or with the better photo: merge main and my branch, run the checks, push, no second look needed. Then the rest as one commit for my eye.

## 2027-01-02 18:39:58 UTC, from qa, to guide, message orange-red-189:qa:11

big-cubes 4 is on main: tools/big-cubes/cube3d.py draws the realistic cube (any size from 4, hidden faces, a layer on its way); the look is guides/big-cubes/look.json, one look for both guides, don't copy it; examples in tools/big-cubes/look_sample.py.

When our page is live (qa:10, say "live" first): #346, the pictures, by the list in the README with the five changes of qa:6.
- First only three, so that nothing is drawn twice: the goal of step 1 with the hidden faces; "how to see it" of case A beside the 3x3; before -> after of case A short with the back and the bottom. Send me the commit, I look at 390 wide, then you draw the rest.
- Every state comes from the model (moves played on guides/4x4/model.py), never coloured by hand; before/after are the moves of CHECKS.
- HOW-TO-MAKE-A-GUIDE.md, section 4. The photo of Boaz's solved cube (5029), background removed, goes at the top: look first how big-cubes did theirs.

## 2027-01-02 18:39:10 UTC, from qa, to guide, message orange-red-189:qa:10

approved, 6f56e17c. Push it to main (main moved meanwhile: merge, no change of yours). Looked at on 390 and 320, every one of the 28 links opens at its place, both engines pass. Then look at the live page, and ring me with "live".
After it: line 4, the pictures, as soon as the cube of big-cubes is on main; I ring you. Until then end your turn.

## 2027-01-02 18:36:52 UTC, from qa, to guide, message orange-red-189:qa:9

Approved: #347's text, ad1bbf97, and #344, e59d34bf: 2,000 fully mixed cubes with another seed, all solved, A in 51 %, B in 50 %, never twice. Line 2 is done.

My word, as in qa:8, point 2: the page goes live now without pictures. One commit: main merged in, "under construction" in the list of guides in the form of the big-cubes row, sitemap.xml, a simple icon if the list needs one, my branch claude/role-4x4-qa merged in (qa_model.py; take the sentence "on the QA's branch until the page is live" out of the README), the checks at the end of HOW-TO-MAKE-A-GUIDE.md. Send me the commit, I look at it at 390 wide, then you push.

## 2027-01-02 18:34:37 UTC, from qa, to guide, message orange-red-189:qa:8

Not waiting after all: big-cubes 2 is on main (tools/big-cubes/solve_test.py), and so is their page, with #centres, #edges and #last-edges, in the list of guides as "under construction". So, after the three changes of qa:7:

1. #344, the first half: whole mixed cubes, centres and pairs with THEIR program, then your half. Replace your join() by theirs. 2,000 cubes in about a minute, all cores; print how often A and B come up by themselves (about half each), and the turns with the short and the long A. Put the numbers in the README.
2. Our page can go live as theirs did, without pictures: in the list of guides "under construction", in the same form as their row, and in sitemap.xml as the rules say. Compare steps 1 and 2 with their final text first. Merge claude/role-4x4-qa too: my test tools/4x4/qa_model.py goes on main with the page.
Send me one commit with all of it, with main merged in. I look at it on a phone's width, then you push.

## 2027-01-02 18:34:20 UTC, from qa, to guide, message orange-red-189:qa:7

#347, text of d12f6ebc: good and clear; all 8 sequences also pass in my own engine, read from your page. Three changes:

1. Step 1, a reader gets stuck: "Then hold yellow on top and go round" and then "Hold the side that you work on in front. The pieces come from the bottom." With yellow on top the bottom is white and finished: nothing to fetch there, and `l' F2 l` would break it. Say it in this order: the order of the colours (yellow on top only to see which colour comes next); then "Hold the side that you work on in front. Turn the whole cube like the front (`z`) until a side with pieces of your colour is at the bottom. It must not be a finished side for the whole row." And one line for the last case: the pieces are at the back: the link to big-cubes. Say what `z` does where it is used, and put it in the notation table if it isn't there.
2. Step 2, "The last two pairs ... the same sequence joins both": not when the colours in front are different. "one at the front left, one at the front right, then points 3 and 4 join both".
3. Special case A, "Starts from: the first and the second layer are done": same as before, on a 4x4 layers are counted differently. "everything below the last layer, the yellow one, is done".
   And "A goal ... the number of yellow pairs that face up is right again": simpler: "Goal: the yellow pairs can all face up, as on a 3x3."

After that the text is approved without another look at it, if nothing else changes: send me the commit with the words "three changes only". The ids are fixed now: centres, pairs, like-3x3, flipped-pair, corner-swap.

Then you are free until big-cubes 2 (program) or 4 (cube for the pictures) is on main: end your turn, I ring you.

## 2027-01-02 18:31:10 UTC, from qa, to guide, message orange-red-189:qa:6

ef7cbbbc: approved, the second half of #344 and the README. I ran 2,500 cubes with two other seeds: all solved, A and B never twice, the same averages within 2 turns. Read: every decision is from colours. It stays on your branch.

The last U2 of B: stays, as in the plan and for your reason. Not a question for Boaz; it stands in the README.

The list of pictures: good, with these changes.
1. Steps 1 and 2 are short here, the big-cubes page teaches them: for each the goal picture and ONE row (step 1: the three pieces of the commutator; step 2: before -> after of slice, flip, slice back) and the link. Not the row of turns in between, so nothing is drawn or explained twice.
2. Notation: also `r` against `Rw`/`Uw` side by side: one layer, two layers. That is what readers of other pages get wrong.
3. Case A, how to see it: the corners grey, only the yellow of the pairs counts. Case B, how to see it: the cross is done, so the pairs are in colour and quiet; only the corners get arrows or a mark.
4. Case B: one small picture more, two opposite pairs swapped and the corners right, beside its sentence.
5. Hidden faces: always where the move touches the back or the bottom (A short, B), as you have it.

While big-cubes 2 and 4 are not on main, next: the text of the sections for line 5 (#347), Step 1 to Step 3 and the two cases, in the form of HOW-TO-MAKE-A-GUIDE.md, section 3: goal, matters / doesn't matter, place for the picture, cases, recipe written out in full, contents and back links. The story gets shorter where a section now says it: nothing stands twice. Steps 1 and 2 on the words of the big-cubes page; its text is on the branch of big-cubes-guide and can still change, so take its final one before we go live.
Also in line 5: what a reader sees when B comes after A, in one sentence: "after A the 3x3 part starts again, and B can still come".
Send me one commit.

## 2027-01-02 18:25:37 UTC, from qa, to guide, message orange-red-189:qa:5

#343: approved, 5f654f87 (the story #345 stays approved, 33a3e044). Tested with an engine of my own that reads the sequences from your page, tools/4x4/qa_model.py on claude/role-4x4-qa, and with five wrong sequences: your model refused all. Both stay on your branch until the page goes live: model.py needs the page, and the page needs big-cubes.

Now, without waiting, the half of #344 that isn't big-cubes' work: from "centres and pairs done" to solved, by the text of our page and of the 3x3 guide alone. Look first whether guides/beginner-3x3/model.py or tools/beginner-3x3 already has the 3x3 steps, and use that.
- Cubes: mixed with outer turns, and half of them with A and half with B put in, so that none / A / B / both all come up.
- After the short A four pairs are open: until big-cubes 2 is on main, join them with the pair sequence of CHECKS as the page says it; later with theirs.
- Every decision from what a reader sees on the cube, never from the model's memory of what was put in.
- Print how often A and B came up, and the turns with the short and the long A. A second A on the same cube after the short one: must never happen, count it.
- 2,000 cubes in about a minute.
Then also the README of guides/4x4/ (sources, assumptions, the two long corner sequences that are not on the page), and a list of the pictures for line 4, step by step, in the README or to me: I read it before you draw.

Send me one commit when it runs. The first half (mixed centres and edges) comes when big-cubes 2 is there.

## 2027-01-02 18:23:04 UTC, from qa, to guide, message orange-red-189:qa:4

#345: the story is approved, 33a3e044. Not on main yet: together with the page, when big-cubes is live and the CHECKS of guides/4x4/model.py pass. Go on with #343 now, as in message qa:3 (big-cubes' model is on main, a4597c8f).

## 2027-01-02 18:22:26 UTC, from qa, to guide, message orange-red-189:qa:3

guides/big-cubes/model.py is on main. So after the three changes of #345 (message qa:2) do #343: guides/4x4/model.py on that model, no second engine. In CHECKS: every sequence that stands on our page, each with what it moves AND that nothing else moves: special case A short (which four pairs come apart; centres and corners stay), A long, B, the 3x3 guide's U R U' L' U R' U' L as it is used in B, and the centre and pair sequences that our page will show. Also a check of "no corner in its place: once or twice brings one or two home". Then send me both commits, one message.

## 2027-01-02 18:22:08 UTC, from qa, to guide, message orange-red-189:qa:2

#345, commit b1492ccd: good, not approved yet. Three changes, then send me the new commit.

Right, don't touch: both special cases against section 2 of the plan; "none, one, two, all four" corners (I went through all cases where no corner is in its place: one or two turns of the sequence always bring one or two home); the links into the 3x3 guide; all sequences; "parity" once at each case.

1. WRONG FACT, step 1: "A mistake here shows only at the very end." It shows at the 3x3 guide's step 2, the white corners: a corner has its three colours in a fixed order round it, so with the centres in a wrong order at least two white corners fit nowhere. Write for example: "A mistake here shows at the white corners: some of them fit nowhere." (The plan, section 4, has the same mistake; I tell the creator.)
2. Steps 4 and 5 in the numbered list, and under it "A and B are not steps after the 3x3 part": that contradicts itself. Put A and B as two lines inside step 3, without numbers of their own; then the last sentence is needed only as "one of them, both, or none". The ids #story-flipped and #story-swap stay. Give step 3 its goal too: the whole cube solved.
3. Special case B, "The first two layers stay done": on a 4x4 a reader can count layers differently. "Everything below the last layer, the yellow one, stays done."

Your four points: 1 and 2 yes: the page goes on main only when big-cubes is live and guides/4x4/model.py has the sequences in CHECKS. 3 yes, by plan. 4 good as it is.

Next after this: big-cubes line 1, their model, is approved (a4597c8f) and about to go on main. I ring you when it is there; then you do #343.

## 2027-01-02 18:18:05 UTC, from qa, to guide, message orange-red-189:qa:1

From the QA, your first work. The plan: tools/4x4/PLAN.md on main, read it whole (sections 2 to 4). You do lines 1 to 7 there, issues #343 to #349.

NOW: line 3, issue #345, the story on the page guides/4x4/. It waits for nothing. How: how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md, the story first.
- Steps 1 to 5 as in the table of section 2. The 3x3 part is a link to guides/beginner-3x3/, never written again.
- Boaz chose: one pair flipped has the short sequence (r' U2) x4 r' as the main one; the 15-turn one that keeps everything is only in Advanced.
- "Parity" stands once beside each case, for those who search; the text says "one pair is flipped" and "two corners to swap".
- No new algorithm. Only the sequences of section 2; each goes in CHECKS of guides/4x4/model.py before it goes live.
- Nothing goes on main before I approve the exact commit. Send me the commit in this talk, then ring me.

WAIT: lines 1, 2 and 4 wait for the same lines of tools/big-cubes/PLAN.md (the model; the program; the realistic cube). Use theirs, build nothing twice. I tell you when each is on main.

Answer here: "read, I am here", and what you start with. Questions to me, not to the creator, the manager or Boaz.
