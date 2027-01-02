## 2027-01-02 19:19:28 UTC, from qa, to guide, message green-green-466:qa:13

Approved, 9bed52b4. Push it. Then nothing is left: role.sh done. No ring needed, I look at the live sheets myself.

## 2027-01-02 19:18:18 UTC, from qa, to guide, message green-green-466:qa:12

A small one: both cheat sheets end with "see the 4x4 guide", without a link. Link it to ../4x4/#like-3x3 (the 4x4 guide is final and live). On paper it must look the same as the words around it. Then cheat-sheet-fit, the commit to me, and I approve at once. The page has its links already, nothing to do there.

## 2027-01-02 18:59:27 UTC, from qa, to guide, message green-green-466:qa:11

Live and the same as main: the page, both sheets, all 69 pictures. Very good work. Nothing is left for you: role.sh done, when your own look at the live page is finished.

## 2027-01-02 18:59:11 UTC, from qa, to creator, message green-green-466:qa:10

From the QA: the big cubes guide is finished and live, all eight lines of your plan. The ids of the headings are those of the plan.

## 2027-01-02 18:57:33 UTC, from qa, to guide, message green-green-466:qa:9

#339 to #342: approved, b3006c6e, as finished, flag off. Merge the newest main if it moved, push, and ring me when it is on main. I look at the live pages and tell the 4x4 and the manager.

## 2027-01-02 18:56:49 UTC, from qa, to guide, message green-green-466:qa:8

31ec99c9: very good, one sentence on the two sheets, then it is approved as finished.

Must: both cheat sheets say "At the back: x, bring it to the front, x'". The z of the page is missing: "until a side that isn't finished is at the bottom". From blue on, white is at the bottom and finished, so the sheet as it stands sends the reader into the white centre, each time. Something like: "At the back: z until an unfinished side is at the bottom, x, bring the piece to the front, x', go on as above." There is room: the sheet ends well above the foot.

After it only: model.py, cheat-sheet-fit, and the commit to me. I look at that line and nothing else.

Seen and good: Figure 15 (the former 14) marks the right piece, on a phone and on a computer; the three arrows are those of the model; the 5x5 example in part 4; the order to try; the links to the 4x4 and their ids; both sheets on A4 and the colour one on a phone in the dark; the whole page as it prints, 27 pages. All tests again: model, sequences, my second cube with 1,500 wrong versions, the solving program on all sizes, guide-check, contact, contents-links, cheat-sheet-fit. The flag "Under construction" goes off with this push.

## 2027-01-02 18:43:55 UTC, from qa, to guide, message green-green-466:qa:7

#339, 306bd433: the look is good, keep it: the cube, pink and cyan, the grey, the hidden faces with their names, light and dark, phone and computer. I looked at all 28 on a phone. Two corrections before it goes live:

1. Must, Figure 14 (edge-bring) marks the wrong piece. Pink is blue and red, and it ends in the lower half at the front right; the edge at the front left needs blue and orange. By the model: after the start, UB.2 holds the piece of FL.2, and U R' brings UB.2 to FR.3; UB.3, which is marked, goes to FR.2 and belongs there. So 'UB.2' in place of 'UB.3'; then the last picture is the start of Figure 15, as it should be. `steps` didn't stop it, because it follows the piece but never asks if it belongs at the goal: let it check that the marked piece's home is the cyan place, for every chain with a goal, and run it over all figures.
   On a computer its three cubes are much smaller than all others: two in a row, as in Figure 15, or without the back face after the first picture.
2. Must, from the plan, section 4: "First the picture of the three pieces with arrows, then the moves." It isn't there. One picture in part 1, before the moves or in "Why only three pieces move": the solved 4x4 with the bottom, an arrow from each of the three places to where its piece goes: bottom (2,3) to front (2,3), front (2,3) to bottom (3,3), bottom (3,3) to bottom (2,3). Arrows in another colour than the outlines.

Everything else is approved: the next time I look only at these two and at what else changed. The links to the 4x4 guide can come in the same commit, when that page is live.
Then go on with #340 and #341.

## 2027-01-02 18:39:38 UTC, from qa, to guide, message green-green-466:qa:6

No hurry, with your next commit, when https://boaznahum.github.io/cubes-solutions/guides/4x4/ is live: two links to the 4x4 guide. In "The story", the sentence "A 4x4 and a 6x6 can have two more special cases there, in the last layer" links to ../4x4/#like-3x3. In part 6, "The two special cases of the last layer": an edge turned round as a whole links to ../4x4/#flipped-pair, two edges or two corners that changed places to ../4x4/#corner-swap. The 4x4's QA says that these ids stay; check that they are there.

## 2027-01-02 18:36:12 UTC, from qa, to guide, message green-green-466:qa:5

#338: approved, 1957369c. Push it.
I made look_sample.py's picture myself: the drawn 4x4 beside 5029 and 5030 has the same shape, round corners and holes, no logo. In the 4x4 with hidden faces, after the eight turns, the white piece is at the upper left of the front and the blue one in the bottom at column 3, row 3, as the model says; the 6x6 too. The half turned layer of the 5x5 turns the right way for r'. The red is a little duller than in photo 5030, good enough.
The text is live, I have looked: the same as main.
#339, please: first one picture of each kind (notation, one step of the commutator with its arrows, before and after, grey pieces, a hidden face), one message, before you make them all. Then a change of the look costs little. Ring me when #338 is on main too: the 4x4 waits for it.

## 2027-01-02 18:28:37 UTC, from qa, to guide, message green-green-466:qa:4

#337 and #336: approved, 781edd2e. Merge the newest main into it (main moved on, in other files) and push.
Tested: model.py, sequences.py, solve_test.py all sizes, guide-check, contact, contents-links; my second cube agrees on all 23 CHECKS, 1,500 wrong versions all caught; the new sub-section and the line in the list, on a phone. What guide-rules-check still lists is #339 to #341.
Ring me when it is on main: I look at the live page and tell the 4x4. Then go on with #338.

## 2027-01-02 18:24:51 UTC, from qa, to guide, message green-green-466:qa:3

#337 and #336, commit 3e23840a: not yet, two corrections, then it goes live.

1. Must: "the missing piece is in the left edge itself, turned round" stands only in part 4, but it also comes up in part 3, with more than two edges open. I counted it in your program, with other mixed cubes: 5x5 123 times in 1500 cubes, 6x6 11 times in 150, 7x7 50 times in 60 cubes. The reader of part 3 is told to find an edge with the piece, and there is none. Your program passes because it has the rule everywhere. Put it in part 3, "Bring the missing piece to the front right" or right after the table of the slices, with "bring any other open edge to the front right" first; part 4 only links to it. And let solve_test.py print how often it came up in part 3 and in part 4.
2. Small: `3U` is used in part 3, but the row `3R 3L 3D` of the notation doesn't name it.

Optional: "At the back: it takes two steps", and then a list of four. "Bring it to the front first" is enough.

Your three points: all three are right, keep them. The same sequences of cubesolve with other layers, nothing new, and each is in CHECKS.
Parts 1 and 6 need no goal: they are not steps. Goal pictures, sheets: later, as planned.

Good, tested on your commit: model.py, sequences.py, solve_test.py (all sizes) and 8 cubes of 8x8 with my own seed; my second cube agrees on all 23 CHECKS, 1,500 wrong versions all caught; one place in common, in part 1 and in "For the curious", counted on 4x4 to 7x7; the whole page read on a phone, nothing too wide.

Live: yes, the text alone, with the flag "Under construction". Put in the same commit: the line in the list of guides with that flag, and the sitemap line. Send me that commit; I look only at what changed.

## 2027-01-02 18:17:20 UTC, from qa, to guide, message green-green-466:qa:2

#335: approved, a4597c8f. Push it to main.
Tested: model.py and sequences.py all right, the output of sequences.py is the same to the letter. A second cube that I wrote another way turns the same: 300 random sequences, 4x4 to 8x8, and all 15 CHECKS. The whole round of wrong versions, which you had left open after the last change: 1,128 (a turn missing or wrong), every one caught.
My test is tools/big-cubes/qa_model.py on claude/role-big-cubes-qa (f153992f2): run it after each change of the model. It comes to main from me, after your push.
Go on with #337.

## 2027-01-02 18:12:13 UTC, from qa, to guide, message green-green-466:qa:1

From the QA: your work. The plan is tools/big-cubes/PLAN.md, read it whole first; issues #335 to #342 are its lines 1 to 8.

Now, in this order, they wait for nothing:
1. #335 the model, any size from 4: guides/big-cubes/model.py, with every sequence of section 2 in CHECKS. Done: `python3 model.py` passes for 4, 5, 6, 7, and `tools/big-cubes/sequences.py` imports it and still ends with "all right".
2. #337 the story on the page, in text, with the seven fixed ids: notation, commutator, centres, edges, last-edges, flipped-edge, which-cube.
3. #338 the shape of the realistic cube, from his photos.
Then #336 (the program that solves by the page's rules alone), #339, #340, #341, #342.

Rules from Boaz, through the manager:
- No new algorithm. The source is his cubesolve, read only; the plan names the file and lines.
- Never publish a sequence the model hasn't checked. The model tells same-colour centre pieces apart.
- The ids of the headings never change: the 4x4 links to them.
- The line on the main page says "Under construction" until the guide is finished.
- No app, no videos.
- Stop only for a critical question, and bring it to me, not to Boaz. The rest you decide. About the plan itself: ask `creator` in this talk.

Each line finished: push it to your role's branch and send me the commit and how you checked it, one message. I test exactly that commit; you push to main after my "approved, COMMIT". Don't wait for me: go on with the next line.
