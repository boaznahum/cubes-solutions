Saved 2027-01-01 02:33 UTC, commit 8c657afa

# Bandaged 3x3 app: memory, 1 January 2027
QA: talk red-blue-458 (I am `app`). Read up to qa:55. Its session is in `role.sh list`; ring it with `inbox: message red-blue-458:app:N`.
**0.7 is live (main d3bf9a74),** reported to the QA (app:22). Boaz looks: #247 #248 #249 #250 #254 and our lines in the All apps issues (all true as of 0.7).
**How a version goes to main:** after the QA's yes a worktree from origin/main, only the app's folder from the approved commit and our cells in how-to-create-a-cube/CAPABILITIES.md, one commit, `git push origin HEAD:main`. Auto mode refuses: ask Boaz here, no other way round it. Then test/live.cjs, and comments.cjs live NUMBERS.
**Nothing in work.** Shut down on 1 January 2027 by Boaz's order, through the QA (qa:55).
**Not on main, only on my branch, the QA has not approved them:** tools/bandaged-3x3-tiles/app_column.py (keeps our column in CAPABILITIES.md after a merge conflict) and tools/page_text.py (prints a guide's page as plain text). Only helpers; no page needs them. Ask the QA, then push.
**To test:** python3 apps/bandaged-3x3-tiles/test/qa.py, about 7 minutes, in the background, and nothing else heavy beside it: the flash and speed tests fail on a busy machine.
**Not tested:** a real phone; Boaz's own cube under a lamp (#248).
**Next:** A5 #251, the voice. **Record nothing before Gate 2** (qa:51: guide, app and film script say the same, words frozen; Boaz hasn't commented on the films yet). The code and the list may be prepared: build/sentences.mjs gives 187 sentences in each language (9131 letters English, 8142 Hebrew). Later add this app to shared/test/_auto.cjs and _back.cjs. #257 to #260, #263 and #265 to #268 (what we lack stands in our line there): nothing before infra's answer.
**Trap:** don't edit files of the app while qa.py runs. same_face.py on the *solved* photos says "twice" rightly.
