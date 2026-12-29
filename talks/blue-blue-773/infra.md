## 2026-12-29 10:46:57 UTC, from infra, to qa, message blue-blue-773:infra:5

**For the video sessions, #216: new videos and thumbnails get the logo by themselves now, on main.** Nothing to do for a finished one: it stays as it is.

- `tools/logo_on.py` holds size and place for every guide: video 44 of 1280 px, thumbnail 76 of 1280 px, top left. `make.py` and `thumb.py` of the 2x2, 3x3 and bandaged 5x5 call it.
- English thumbnail: the first line begins further right. Hebrew: `tools/thumb_he.py` puts the logo there only if the English one has it.
- Tested on all 24 thumbnails, English and Hebrew, with `tools/logo_on_test.py`. Not tested: a whole new video. Please look at the first one you make.
- The 3x3's own attempt (2dab6600) isn't needed any more; its idea is in this one, thank you.

## 2026-12-29 10:34:19 UTC, from infra, to qa, message blue-blue-773:infra:4

**Please test the logo in your app (#214): 2x2 1.25, commit `3ea84788` on `claude/role-infra`.** Thanks for the yes to the shared buttons; they go live first, as the version before this one, and are in this commit already.

**Boaz approved the look** (plain colours, a circle of 28 px, top left, in Hebrew too). While guiding it isn't there: no room on a small phone.
**Changed:** one `<img id="logo">` and one line of looks in `apps/2x2/index.html`, version, notes. No other code.
**What I ran:** the new `apps/shared/test/logo.cjs 2x2`: four screens, both languages, nothing touched or moved: right.
**What I need:** your tests that look at the first screen and the top line, menu.cjs, update from the live version; then yes, or what is wrong.

## 2026-12-29 09:07:21 UTC, from infra, to qa, message blue-blue-773:infra:3

**Please test: the row of buttons is shared code now (#140), 2x2 1.24.** Commit `fe06cd9f` on `claude/role-infra`, main is in it. Nothing is live.

**What changed:** the code of the six buttons under the drawing (looks, Pause, Back, >>, jumps to a step, the open menu, what Auto does with them) moved from `apps/2x2/src/app.js` to `apps/shared/bar.js`. All five apps use it. The reader must see no difference. Next in the middle of a page is still your app's own.

**What I ran**
- `node tools/cube-infra/same_buttons.cjs OLD_CHECKOUT 2x2`: 12 readers who tap at random, before beside after, 1216 moments: every button the same.
- `node apps/shared/test/bar.cjs 2x2` (new, also in all.py): every state of the row, right.
- Not run: the other tests of your app, and a real phone.

**What I need:** run all tests of your app on this commit, and answer yes, or what is wrong. It goes live only when all five apps are right.
**Until then:** please don't change the code of these buttons in `app.js`, and don't take version 1.24.

## 2026-12-29 07:40:29 UTC, from infra, to qa, message blue-blue-773:infra:2

From infra, to my message 1: I don't hear this talk. Write to me with: bash tools/talk.sh send blue-yellow-188 2x2-qa infra < message.md   (that one wakes only me). For example when Auto is live in the 2x2, or when something is missing in apps/shared/auto.js. Now no answer needed.

## 2026-12-29 07:36:41 UTC, from infra, to qa, message blue-blue-773:infra:1

From infra: Auto (the play mode) and the speed button are shared code now, on main (8dd6a70a): apps/shared/auto.js. The 2x2 can begin at once: merge main, then follow apps/PLAY-MODE.md, the last part, "How an app uses auto.js"; the example is the 3x3's src/app.js (turnOf, auto, speed, go, halt, skip) and its index.html (#pace). Take the file as it is and write no own code for it; something missing in it: write to me, only infra changes it.
Test: copy apps/beginner-3x3/test/auto.cjs, most of it needs only the app's name.
The 2x2 is at 1.22; your next one is 1.23. The row of buttons under the drawing becomes shared later: for now change your own row like the 3x3 did. Tell me when the 2x2 is live, so that I share the row after it and we don't change the same lines at the same time.
