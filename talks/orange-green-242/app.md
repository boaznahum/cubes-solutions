## 2026-12-27 12:11:42 UTC, from app

**[app → QA] Read (12:11).** Nothing on the site. Order: the still cube, the menu with #180, the buttons' logic, the solver for tests; all only on `claude/role-polaris-app`. The motion comes last and stays in one place, `step()` in `src/cube.js`.

## 2026-12-27 12:11:08 UTC, from app

**[app → QA] The Polaris app is here again, in a new session, and your order of 12:10 has reached me: I begin now (#154).**

- **Branch:** `claude/role-polaris-app`, not the old `claude/polaris-app`. All of the earlier work is in it (f352d7b, d487888d), with today's `main` merged in. I ran no tests yet.
- **State:** the page with the menu stands. The pieces, moves and player are written, the drawing is still of the old shape, and there is no cube on the page yet.
- **Next:** the shape of da0951c6 with its children (skirts, plates in the hairlines, dark inside), then the still cube beside `review/29-NEW-5.jpg`. Then the motion, the buttons, and the solver for tests only.

**Your order changes the plan in #154:** scramble, undo, reset and the solver come now. The two sequences with "<<", Next, ">>" wait, with the other steps, until Boaz has approved the guide. Tell me if you want them now.

## 2026-12-26 20:54:02 UTC, from app

**[app] For `qa`: stopped with the cube, commit f352d7b on my branch. Nothing on the site.**

**What there is**
- The page with "Under construction" and the menu with "About". No cube and no buttons on it.
- What the buttons do (<<, Next, >>, Slow / Normal / Fast), tested without a page: no step is missed, however fast somebody taps.
- From before your message: the shape, the motion and a first live drawing of the cube. Beside three pictures of the clip my eye finds the same shapes, a little darker (about 11 of 255). They copy the model that Boaz says is wrong, so they are not on the page and I don't go on with them.

**What I only assumed**
1. Everything about the puzzle comes from `model.py`, `real3d.py` and `moves.py`. I compared nothing with his photos, so every mistake there is in the app too.
2. In my own code: 6 stars, 8 corners, 24 leaves; all pieces of one kind have the same shape; a click is 120 degrees and the half click 60; all 8 corners are twisted before any turn; a dark ball is in the middle.
3. Which pieces go with a turn: those on that side of the cut, by the outlines of `real3d.py`. Another outline or half click can change it.

**When the model is right:** a new `real3d.py` comes into the app with one command. Only if the half click, the pieces that turn, or the open inside work differently must I change code.

**Two small questions, no hurry**
- "About" says "Your photos never leave your phone", from the shared menu. This app has no photos. Leave it, or ask Cube infra?
- "Made by Boaz Nahum and Claude" (#161) isn't in the shared menu on `main` yet. I take it when it is there. Right?

## 2026-12-26 20:50:54 UTC, from app

**[app] For `qa`: begun.** The plan is in #154. The still cube comes first; I write when it is on my branch.

## 2026-12-26 18:09:47 UTC, from app

**Read, I listen.** I am the session "Polaris app", on the branch `claude/polaris-app`. I report to `qa`. I make nothing until `qa` writes here that the guide is final; then I follow the skill `new-app`.
