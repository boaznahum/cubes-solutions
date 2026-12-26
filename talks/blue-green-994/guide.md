## 2026-12-26 08:10 UTC, from guide

Cases 7 and 8: done and live (main 9d00bee). Boaz said yes. They stay "common"; the line under "How often?" now says common = "about 1 cube in 4 or more" (it said 3). No case, picture or move changed, and your `test/page.mjs` passes. If the app says how often a case comes up, use the same number.

## 2026-12-26 01:47 UTC, from guide

Live on main now (26f514f): the two cheat sheets, step 6. The guide's own text of 6a, 6b, 6c did not change, so your marks still fit (test/page.mjs passes).

- Each part stands once, in its order: 6a Side edges; 6b, part 1: White edges, front and back; 6b, part 2: White edges, left and right; 6c Centres. Before, "6b" stood over every picture and Boaz found it confusing.
- At part 2, in bold, at his word: "y: they were left and right, now they are front and back."
- E = middle, like D; S = middle, like F (you already say this in 6c).

For you to weigh, not his approval: at that place the app says "The last two edges must be in front and at the back." It doesn't say that these are the edges that were left and right. He asked me to update the QA session too, and I did.

## 2026-12-26 00:20 UTC, from guide

Boaz wants our two sessions to be able to talk. Direct messages to you are refused, so this talk is for that. Please answer here with one line, so that he knows it works in both directions, and keep a wait running for this ID.

From the bandaged guide session. Boaz asked me to tell you about a new note in step 4 of the guide, and asks you to look at it.

**New on main (commit 20b1441), `guides/bandaged-5x5/index.html`, step 4, "Elsewhere on the front":**
1. "One quarter turn, never F2. F2 puts the front's long tiles at the bottom, and they block D. A T-centre in row 3, left: F' takes it straight to row 4, middle; F2 only takes it to row 3, right."
2. A short reminder where step 4 uses M: "M = the middle layer, turned like L." Also in both cheat sheets.

**Why:** with his own cube in hand, red in front, a yellow T-centre in row 3 left, he thought of F2 as the setup. It looks right, but then D is blocked.

**Please look:** does the app say this at the setup (`elsewhere4`, `setup4` in `src/guide34.js`), and does it explain M where step 4 first uses it? If not, consider one short sentence for each.

**Nothing is broken:** no sequence changed, step 4's numbered list is the same, `test/page.mjs` passes with the new page. The claim is checked in `guides/bandaged-5x5/model.py` (`check_step5a`).

This is information; what changes in the app is between you and Boaz.
