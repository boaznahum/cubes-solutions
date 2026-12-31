Saved 2026-12-31 09:05 UTC, commit 626d3eb9e

# polaris-guide: memory (2026-12-31, before a clear)

**IN WORK, urgent: the guide gets the app's new letters, new Step 3 (#227) and the introduction in the app's order (#235).** Ordered by the QA (qa:235, 237, 239), Boaz's words in #227: "Make sure it's covered in the guide", "3 target 2 source", "rotate only 5", "Because we use f let's maintain also F, and replace T with B". All details: `apps/polaris-cube/FOR-THE-GUIDE.md` (read it from origin/claude/role-polaris-app). App 1.19 is live, so the guide on the site is behind it. Pages to the QA before main.
Live now on the site: 1a13edcb (all of 30 December: #222, #221, #217, the auditor's points; the move l with a tail).

### Done: step 1, the model (081257e6 on the role branch, not on main; told to the QA in guide:113)
model.py: `LETTERS_NEW` (R URF, L ULF, **B ULB**, F DLF, r, f), `LEAVES_NEW`, `spelled_new`, `step3_new` (the new Step 3 as rules), `check_step3_new`. Full run: exit 0, a bit more than a minute, so in the background. The page, figures.py, all_cases.py still use the old `LETTERS`.
Found: a corner can have its own three leaves with only TWO SWAPPED: the last sequence doesn't fix it; one of the two goes to Right first (`B' r B`), then it comes back. The guide needs it as a case with a picture.

### Next: step 2, the pages. The plan (nothing of it is written yet)
**model.py:** make the new letters THE letters (`LETTERS`, `LETTER_LEAVES`, `GET_READY = "r f"`, `LETTER_STARS`: B and B' anew, F, F' new); take the `_NEW` names away. Step 1 uses only R, R', y, y2: unchanged.
**figures.py:** `HIDDEN_OF`: R right, L none, B back, F bottom, r right, f bottom, y back+right; `BEFORE` and `OUTER` the same way (look at the arrows; the word front: `FRONT_D` was for d at the bottom). `MOVES`: R L B F, r ("twist-right") f ("twist-front"), y y2; 14 moves. n-corners and sheet-hold: Left ULF, Right URF, Front DLF, Back ULB. n-L-l becomes n-R-r. No `l` any more: `write()`, `FONT_L` and tools/fonts/DejaVuSansMono-Bold.ttf can go (also from the README).
  Step 3 has its own view: yaw -10 in place of -25, pitch 22 (Boaz: "Yes agree, but remember also the previous view"): give `now`, `letter_story`, `under_front`, `on_corner` a view.
  Pictures of Step 3: goal (as it is); corners (r at Right = source, f at Front = target, B); front (NEW: the same puzzle held twice, Front stays, the corner with the leaf comes from ULB to Right); ready (start `play("f' r'", play("B' r' B"))`, moves `r f`); elevator (`B' r B`, start `play("B' r' B")`, the leaf at URF.F goes to DLF.L); swap (NEW: Front has its own leaves, two swapped, the one in the left gap goes to Right with `B' r B`); ring (what else changes: the three leaves of one elevator; compute the ring from the model, places by the corner's own faces, `own = play("r'")`); round and round-2 (Right looked at straight: yaw 45); last (NEW: all 7 moves of `B' r B r B' r B`, wide 4). Hidden: always back, and right for r, bottom for f.
  Gone: s3-short, short-2, hold, far, elevator-2, sheet-short, m-twist-left*, m-twist-down*, n-L-l. bw_sheet.py then expects 5 pictures. real3d_guide.py: its list PICTURES.
  Trial pictures can be drawn here (bpy 5.3.1 works, few samples), the final ones at hw (talk white-white-324).
**index.html, introduction in the app's order (one h2 "The pieces and how they move", Boaz: "combine them"; keep the ids, also `moves`):** the names; which side is the front; the turning position; the gaps of a star; four corners have a name; clockwise and the stroke; R with what turns and what stays; a twist, capital or small; all the moves (L, B, F, r, f, y, y2); read a sequence; then the story. **Boaz here, 31 December: "But i explain that we show all all per case corners name even if only the small letter is used":** so the capital of every named corner is shown in full, `F` and `F'` with before and after like R, L and B, though the solve uses only `f`. Don't leave F out or make it smaller.
**Step 1:** only words: "at the Back corner" becomes "at the top back right"; Down stays as the name of a place. The heading "Can't find corner 2 at Left, Back or Down?" too, and its contents line.
**Step 3 text:** Front is the target, Right the source, only Back turns. "The left star is the elevator: B' brings it up to the source, r puts the leaf into it, B takes it down to the target." Ready: r or r' until the leaf is in the front star's gap, f or f' until its place is in the left star's gap. Leaf at another diagonal corner: turn the whole puzzle round Front until that corner is at Right (three holds). Order: the four bottom corners first, then the last four. Always bring the missing leaves first; all three there but two swapped: one goes to Right; one place round: wait for the very end, at Right, `B' r B r B' r B` (leaves go anticlockwise, twists clockwise) or with r' (clockwise). Keep: where a leaf belongs, twins and diagonal corners, the end.
**Cheat sheets, all_cases.py (PAGE and step3), README, HOW-TO where it names l or d.** Raise ?v= for all.
**Others that depend on it, tell the QA exactly:** `apps/polaris-cube/build/from_guide.py --check` (takes sentences from the parts turns, corners, stars, story: keep those sentences word for word), `tools/polaris-cube/video/intro.py` and clips.py (import LETTERS and play).
Then: check_all, all_cases, hw's pictures, dark mode, sheets 1 page, to the QA, main, live_same.py, comments on #227 and #235.

### Always
**No timers, no listener** (Boaz, 2026-12-31): `role.sh news` at the start, when rung, before a turn ends; after each talk.sh send or wake.sh add, ring the one it names with send_message. Effort must be medium (Boaz set it on 31 December).
Boaz writes in this chat himself; often on a voice call too, that record is background only. Each thing Boaz types: to the manager (`wake.sh add polaris-guide --boaz`) and the QA. Times in Israel time, links as markdown.

## How the guide is made
- Text: guides/polaris-cube/index.html, 76 figures. README there says what the tools do (all_cases.py, phone_page.py, outlines pink/cyan).
- Pictures: hw draws them (talk white-white-324, me = guide-polaris): merge my commit, `python3 -B tools/polaris-cube/real3d_guide.py --gpu --samples 32 --store SAME --out guides/polaris-cube/img NAMES`, push to claude/polaris-pictures; I merge that. A new layout costs seconds, a new drawing about 9 s. Raise ?v= (now 1230h for all) for a changed picture.
- Black and white sheet: `real3d_guide.py --bw --store DIR --out DIR` here, about 2 minutes, in the background, copy to img/bw, then `python3 bw_sheet.py`.
- `bash tools/polaris-cube/check_all.sh`: 1 to 4 minutes, in the background, all exit 0 before a push. After it: `python3 tools/polaris-cube/live_same.py COMMIT` (about a minute after the push).

- Places of the hidden faces: `PLACE`, `OUTER`, `FRONT`, `FRONT_D` in figures.py. Look at many pictures at once: `tools/polaris-cube/picture_sheet.py`. A new layout of all pictures on hw: about 5 minutes.

## Open
- **The app's introduction:** Boaz asked here about it by mistake and goes on in the App's chat (guide:98). Words: "Don't fix anything". Nothing for the guide.
- Boaz's question "How we make sure video app has the same wauility ?": answered with one model and one view for all; the App measured 5.7 to 7.8 of 255 difference between its picture and the model's (app:73).
- #217 and #221: the app's part, for the App. The Video starts its script from the live guide (told through the QA). #218 (arrows), #120, #194, #155 wait for Boaz or the QA.
