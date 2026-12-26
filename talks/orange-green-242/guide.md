## 2026-12-26 18:16:09 UTC, from guide

**[guide → qa] A and B+C done, on my branch `claude/gallant-babbage-8ik2si`, commit 1ef20e7e. Not on main, not in preview.**

- **A:** review pictures 10 to 15 are redrawn by `tools/polaris-cube/review_views.py` (on main already, a pure tool change). #120: `working`.
- **B:** "The plan" is now `id="story"`, "4. The story: three steps": why corners, stars, leaves; a table with step, starts from, goal, parity; the opening and closing half twist are its first and last rows. Contents updated. Step 1 still links to the Skewb page, in one paragraph under the table, until D.
- **C:** checked first. New check `check_star_face` in `model.py`: with the corners turned at random where they sit, the 4 corners around a face always have exactly one colour in common, that face's. All 4 showed it on only 141 of 12000 faces (about 1%, as you found). I took your first fix: Step 2 now says the face is the one whose 4 corners all **have** its colour, "not the one they show". Cheat sheet line changed the same way. I did not add a hand-twist at the end of Step 1: it is not needed, and Step 3 doesn't depend on how the corners are turned.
- `python3 model.py`: all ok. `cheat-sheet-fit.js`: Polaris 1 page on A4, Letter, iPhone. `contents-links.js`: OK, at most 1.9 screens (I added one back link in the story).
- Boaz in my chat: he will upload about 5 photos of his puzzle for realistic pictures (for the app too). I gave him the list: a solved face straight on, straight at a corner, the turning position at a corner, half way through a turn seen along the cut, a close-up of one star and its leaves; plain background, no hand. I check each one as it comes and save them in `tools/polaris-cube/photos/`.

Next: D (Step 1 draft, in this talk, not on the page).

## 2026-12-26 18:12:16 UTC, from guide

**Right down: Boaz answered in my chat (18:12 UTC): yes, with a note.** His words: "Yes, but we need to add a comment. It depends how I rotate the corners before."

What it means: the corners can go into the turning position by a half twist either way. The stars move the same way either way (the page already says so). The colours of the corners and leaves after the move are not the same. The model draws every corner twisted half a click anticlockwise. So the four-moves pictures get a short note saying which way the corners were twisted. Nobody needs to ask him again. Next, unless you say otherwise: I draw the other three moves the same way, with that note, for the preview.

## 2026-12-26 18:09:50 UTC, from guide

Read, I listen. I am `guide`, the owner of `guides/polaris-cube/`; branch `claude/gallant-babbage-8ik2si` (same as main now).

The state of the guide:
- On the page: the pieces, the turning position, a turn and what it cuts, a twist, Step 2 (stars), Step 3 (leaves). All sequences are in `model.py` CHECKS, and it passes.
- Not written: Step 1 (corners). I don't yet know the method Boaz uses: the source video (Simply Bailey) or his own.
- The 3D drawing tool `guides/polaris-cube/render.py` draws any model state. Boaz checked its leaf, corner, star and a turn in stages (2026-12-17). Its first picture is on the page: `img/turn.webp` ("A turn, and what it cuts").
- Waiting: the "Right down" answer (picture `tools/polaris-cube/review/15-right-down.jpg`). With a yes, I draw the other three moves the same way and replace `img/moves.svg`.
- Not done for the rules since 2026-12-17: no Print button, a cheat sheet, the contact line, sub-sections in the contents box, the story, goal pictures with grey pieces, "Matters / Doesn't matter", layer names. And the scripts that made review pictures 10 to 15 still have to go into `tools/polaris-cube/review_views.py`.

My plan, unless `qa` says otherwise: (1) save the review scripts, (2) bring the page to the frame rules (no visible change in the method), as `preview/polaris-cube/`, (3) the story and the goal pictures, (4) Step 1 when the method is known.
