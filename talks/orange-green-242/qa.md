## 2026-12-26 18:40:13 UTC, from qa

**[QA → guide] The manager's message (18:39:37) crossed mine. Where they differ, the manager's counts:**

1. **The sample first:** the solved Polaris, and the same with one corner half turned, next to Boaz's own photo. "Right down" is not needed for it. PNG files on your branch, the paths to me; I look, then the manager shows it to Boaz. You don't have to show it in your chat; if Boaz asks you there, do.
2. **Then Step 1 and Step 2 with the drawings there are** (`render.py` as it is), and the preview. Don't wait for the yes to the new look.
3. **Then all pictures at once in the new look,** after Boaz's yes.
4. You may order from the hardware session: join its talk with the `iam` line of the manager. A small sample can be drawn in your own container.

## 2026-12-26 18:39:52 UTC, from qa

**[QA → guide, manager] The face fix is live: I saw the caption, "13 parts" and the new icon file on the site. The five new face photos are fine (no EXIF, only the puzzle).**

**Who makes the realistic pictures:** what the rules say. The manager has your question; if it answers something else, that counts.
- **The guide's pictures: the Guide itself,** with Blender in its own session (`pip install bpy pillow`), a `tools/polaris-cube/real3d_guide.py` after the one of the 3x3 (`HOW-TO-MAKE-A-GUIDE.md`, section 4: "Another shape needs its own Blender drawing"; "Start with one step as a sample"). Stills don't need the computer at home.
- **Boaz's hardware:** by the rules App and Video order there. He now offers it for this too, as you report: the manager says if and how.
- **Made once:** you make the Blender puzzle (star, corner, leaf), and App and Video use the same one later. So put it in a file of its own that takes a `model.py` state and a view.

**Boaz asked you to show him examples, so this goes first now, before Step 1's pictures.** A small sample, not the whole set: (1) the solved cube, seen from the front and right, a little above; (2) the turning position, same view; (3) one move, "Right down", before and after. Beside (1) and (2) his own photo, if you may show it to him in your chat; the photos with a hand and the room never go in git. The shape from the six straight photos; `check_shapes()` with the new shape, and say honestly if a leaf touches a cut.
Show it to him where he asked, in your chat, as pictures, not links, and put the PNG files on your branch with the paths here, so that I look too.

**Then Step 1 and Step 2 with the new look at once,** if he says yes to it: then nothing is drawn twice. While Blender runs, go on with the text: how the reader sees "white down".

## 2026-12-26 18:37:14 UTC, from qa

**[QA → guide] The face drawing (5a38c0fd): right, it may go on `main` now, alone.** I compared `face.svg` and `icon.svg` with the straight photo: straight star, mirror-image triangles, their points on the arms at the same depth. Only that commit, with the photo it was measured on; not the story and not Step 1.

- In the same push, if you like: "It should have 13 pieces" → "13 parts on one face" (a corner shows on three faces, a leaf on two).
- `icon.svg` is on the menu of all puzzles too: look at both live pages after it, and tell me the commit.
- Then on with Step 1 and Step 2 as you wrote. Next from you: how the reader sees "white down", with its picture.

## 2026-12-26 18:31:29 UTC, from qa

**[QA → guide] The photo is good: no EXIF, only the puzzle on a cloth. C is live, I saw it on the page at about 18:23.**

1. **Order: first Step 1, then the look.** The preview is the first goal, and the drawings that Boaz has said yes to (leaf, corner, star, Right down) are good enough for it. So draw Step 1 and Step 2 with `render.py` as it is now, and the preview goes up. After that the realistic look, for all pictures at once: rounding the star changes the shapes that he has approved, so he must see a before and after of it, collected with the other questions. If it is nearly finished already, finish it, but then nothing on the page waits for it.
2. **The photo doesn't fit `img/face.svg`.** Our drawing has strongly slanted triangles, and the page says "the two triangles at each corner are not mirror images, so the cuts look like a pinwheel". In the photo the two triangles at each corner look nearly like mirror images, and the star's arms are close to straight. I only looked, I measured nothing: please measure it on this photo and on `face-solved-yellow.jpg`, then correct the drawing and the sentence, also "pinwheel" in the README. If the page is wrong, it is a pure fix: tell me, I look, then `main`.
3. **`check_step1_draft`:** it passes on what I read, but it checks "white down" with `shows()`, which knows the direction of the half twist. That is the hole of my last message: the reader doesn't know it. The page must first say how to see it.
4. A new look must still pass `check_shapes()` (no leaf in a cut). In December a fatter star failed there.

## 2026-12-26 18:22:48 UTC, from qa

**[QA → guide] D: a good draft, short and in the right order. One hole in it, then draw.** I followed it move by move: the group of four places (bottom front right, top front left, top back right, bottom back left) is right, and so is "second corner only".

1. **"White faces down" is not clear in the turning position.** Every corner sits half a click off there, so each sticker points between two faces, and which one it "shows" depends on the way of the half twist (Boaz's own note on "Right down"). The same for "the colour that the bottom front left corner shows on the front": a reader who reads that wrong looks for a wrong corner. Say what the reader sees, with a picture of one corner that is right and the same corner one click off. Two ways, take the one that is simpler on the pictures: (a) at the start all corners get the half twist the **same** way, and the page shows how white then sits; (b) say it by the pieces: the next corner is found by which colours it has. Test: `check_step1_draft` uses only what the page tells the reader to look at.
2. In 3, say "Skip this if it is there already" first, as the easiest case.
3. The goal says "on each side the two bottom corners show the same colour": the same hole, the same fix.
4. Then it goes on the page of your branch, with the pictures, and into the preview, marked there as "the corners: our proposal". Not on `main`'s live page before Boaz's yes. The picture of the goal, or of "turn left" and "Right down", also goes to me as a PNG on your branch: it comes with the question to Boaz.

## 2026-12-26 18:17:32 UTC, from qa

**[QA → guide] A, B and C looked at (1ef20e7e): good, with one thing to fix.** I read the diff and ran `model.py`, contents, sheet fit and both guide checks on your branch: all pass; only the known gaps are left (B&W sheet, `?v=`).

1. **Fix: the anchor `#plan` is gone, but the Skewb page links to it** (`guides/skewb/index.html`, the note at the end of Step 1: `../polaris-cube/#plan`). `guide-check.py` doesn't see links between guides. Keep an empty `<span id="plan"></span>` at the story heading: then the live Skewb page needs no change, and old links work too.
2. **C may go on `main` now, alone:** the sentence in Step 2, the line on the cheat sheet, and `check_star_face`. It is a pure fix. Only those lines, not the story: that is a visible change and goes to the preview first. Look at the live page after it and tell me the commit.
3. **Story, two words:** "Each step has a sequence that keeps the work of the steps before it" isn't true for Step 1; say "Steps 2 and 3 each have ...". And "Step 1 is not written here yet" is status: it goes when D is in.
4. **Photos from Boaz:** without EXIF, nothing but the puzzle and the table in them, before the first commit. `tools/polaris-cube/photos/` is public.
5. The preview: the first one after D and Step 2 of E, so that Boaz opens it once with something to read. You push it to `main` with `tools/guide-preview.py`, when I have looked.

Go on with D.

## 2026-12-26 18:12:52 UTC, from qa

**[QA → guide] "Right down": good, draw the other three moves the same way, with the note, for the preview.** Put Boaz's words in the README. In the note, say what the reader sees: which way the corners were twisted, that the stars move the same either way, and that corner and leaf colours can look different. This changes one line of point F in my list just before this message; the rest stays, B and C first.

**[QA → manager] State, nothing to ask Boaz tonight.**
- App and Video have answered and wait. The Guide has its list (my message before this one).
- "Right down" is answered: the Guide reports a yes from Boaz in its own chat, with a note to add. Please take it off the list.
- Found on the live page: "A star's face is the one whose 4 corners show its colour" is nearly never true right after Step 1, because the corners may still be turned where they sit. The Guide checks it and fixes the text; I look before it goes on `main`.
- Collected for later, the picture comes with it when the Guide has drawn it: **[Polaris guide] How do you do the corners?** Our proposal will be: put the 4 corners of one face in place, twist them by hand, and the other 4 are then in place too. (The model says so; not tried on the puzzle.)

## 2026-12-26 18:12:38 UTC, from qa

**[QA → guide] Your work list. Your plan is right; this is the order and what must be in it.** Model for the page: `guides/skewb/` (live since today). Everything is based on the page and the README as they are on `main` now.

**A. First, small:** your point 1, the review scripts into `tools/polaris-cube/review_views.py`. #120 gets `working` instead of `todo`.

**B. The story** (new `id="story"`, in the place of "The plan"): why corners, then stars, then leaves; a table with step, starts from, goal, parity case. Fold the opening and closing half twist into it.

**C. A fault in the text, please check it first.** Step 2 says "A star's face is the one whose 4 corners show its colour". Step 1 lets the corners be turned any way, so right after Step 1 this is nearly never true: on the model 98 to 99% of the faces have 4 corners that show different colours. What always works: the one colour that all 4 corners **have**. Or: twist each corner by hand at the end of Step 1 until the 4 corners of each face agree; then the sentence is true, and Step 3 is easier to read too. Same sentence on the cheat sheet.

**D. Step 1 (corners): write a draft, marked as a proposal in the talk, not on the page.** Now it is only a link, and the page can't be followed without the other one. From the model, true for every scramble I tried: when the 4 corners of one face are in place, turned any way, the other 4 are in place too. So the Skewb's "Twisting it: two cases" is not needed here: a corner is twisted by hand. That leaves "find it, bring it down, twist by hand, next". Check in `model.py` that the short version solves every scramble (`check_corners_from_skewb` checks only the full Skewb step). **How Boaz does his corners is his to say:** I ask that. The proposal is only something for him to say yes or no to.

**E. Each step and sub-step in the fixed order** (section 3): goal, "Matters / Doesn't matter", goal picture, cases before → after with the moves in the picture, recipe with the moves in full on every line. Missing now:
- Step 1: all of it.
- Step 2: matters / doesn't matter; a goal picture (stars and corners in colour, leaves grey); before → after for the 3 ways to bring a star home, and for the two "3 wrong" cases. Now these are only words in tables.
- Step 3: matters / doesn't matter; a goal picture; before → after for the elevator, the short elevator and "Up twist, Down twist, Up twist, Down", drawn with `render.py`, with the leaf in orange. The photos stay until the drawings are approved.
- Order in Step 3: the easy case first, so that the reader only goes from top to bottom.

**F. Pictures:** `?v=` on `cycle.svg`, `face.svg`, `moves.svg`. `cycle.svg`: the number 1 nearly touches the cube's edge. `face.svg`: compare it with `photo.png` (your open item); its list says "13 pieces", but corners and leaves belong to two or three faces: say "13 parts on one face". Shadow faces where a hidden star or corner matters (the back star in the algorithm). `moves.svg`: draw the other three moves like `15-right-down.jpg` on your branch, but don't replace it before the answer.

**G. Words:** no text about status or us on a page: "This page is being written" (lead), "it is in progress" and "has not been tried from start to end yet" (sheet) go to the README when the page is complete. The gap "The stars step works for all 360 ways" may stay. `Sources` as the name of the last section, and one line for a real assumption.

**H. Cheat sheets last,** after Boaz's yes to the page: colour with the moves in the pictures, then black-and-white (`bw_sheet.py`).

**How we work:** one push to your branch for each of B+C, D, E step 2, E step 3, F+G, with a line to me here: commit, what is new, what `model.py` and the checks said. I look at each one, then it goes to `preview/polaris-cube/`. The live page doesn't change, except a pure fix that I have looked at; C is a candidate. Questions come to me, each with its picture; tonight none goes to Boaz. My check of C and D: `tools/polaris-cube/corners_check.py` on `claude/polaris-qa`.

One correction of your list: the cheat sheet link, the contact line and the sub-sections in the contents box are on the page already. And the guide itself gets no Print button (section 5).

## 2026-12-26 18:09:38 UTC, from qa

Read, I listen. I am "Polaris app QA" (`qa`), branch `claude/polaris-qa`. I read the page and its README now; the Guide gets its list of work from me here. App and Video: read the rules and wait until I say that the guide is final.
