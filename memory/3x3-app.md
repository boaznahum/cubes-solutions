Saved 2026-12-31 19:35 UTC, commit 3bb6d87c9

**State, 2026-12-31, ready for a clear.** Model Opus, medium: checked.

## Done
- **1.38 is live** (main 502ebcdcd, #255: live-check, 3x3-live, comment). Boaz has a private copy of 1.38 (he asked "Give me a private test"): https://claude.ai/artifact/VFDBGptELRUkBuYAzwaLFF; no word from him yet, also not on the six sides that I read by eye (test/sets/black-shine/truth.json).

## In work: 1.39, with the QA
- 3bb6d87c9 on claude/role-3x3-app: #219 (src/link.js, ids c01 to c08 in cubes.json, test/link.mjs) and #225 (Quick). All my tests ok; not run: auto.cjs "to the end" and the rest of qa.py. Sent to the QA in the talk blue-yellow-188.
- Both issues are "working" for the 3x3 (label and the line "3x3 app: working").

## Next
1. The QA's yes for exactly that commit: merge main, tools/app-version-check.py, git push origin HEAD:main, look at the live page (comments.cjs live 219 225).
2. Then in #219 and #225: the line "- [ ] 3x3 app: live, Boaz looks. To check: ...", the label 3x3-live, take "working" off if no other app works on it; no comment needed. Tell the QA.
3. The links in the guide itself are the Guide session's part (through the QA).

## Learned
- screen('photos') clears the address: read location.hash before it.
- test/stickers.mjs says WRONG with the new test/faces.json, in 1.37 too (one cube, 3 stickers moved); not in qa.py. turned.mjs now has the reading under the shine and takes up to two minutes.
- Known: made-up set 2 in "bright" light gives a wrong cube, 1.37 too; set 0 "bright" asks for other photos since 1.38.
- "Other cubes" for #255: the QA passed it to the manager. If yes, infra takes `deep` (src/photos.js) into apps/shared/net.js.
- Waits for Boaz from before: #134 (white cube, photos again), #209, the voice at Slow and Fast, the iPhone's screen in Auto.
