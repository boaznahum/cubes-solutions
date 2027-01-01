Saved 2027-01-01 00:28 UTC, commit 3fbad15f

# Bandaged 3x3 app: memory, 1 January 2027
QA: talk red-blue-458 (I am `app`). Read up to qa:36. Its session is in `role.sh list`; ring it with `inbox: message red-blue-458:app:N`.
**0.4 (round one of A4 #250, with #254): approved by the QA (qa:37), not live.** The push to main was refused by the permission check; only Boaz can allow it in this chat. To make it: a commit on origin/main with only apps/bandaged-3x3-tiles from 398b7f60. Then live-check on #250 and #254 (they stay open), say in #250 that same_solution.py needs the guide's new model.py, and send the QA the commit. Never push my whole branch to main: it holds the guide's page, which Boaz has not published.
**0.5 (round two): reported, commit 3fbad15f,** qa.py all ok; waits for the QA.
**Next:** the Tutorial's lessons (the page is empty), then A5 #251, the voice (then add this app to shared/test/_auto.cjs and _back.cjs).
**Trap:** don't edit files of the app while qa.py runs. same_face.py on the *solved* photos says "twice" rightly.
