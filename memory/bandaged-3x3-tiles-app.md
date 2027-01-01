Saved 2027-01-01 00:36 UTC, commit eced14b9

# Bandaged 3x3 app: memory, 1 January 2027
QA: talk red-blue-458 (I am `app`). Read up to qa:45. Its session is in `role.sh list`; ring it with `inbox: message red-blue-458:app:N`.
**0.5 (rounds one and two of A4 #250, #254, #219): approved by the QA (qa:45), not live.** The push to main was refused by the permission check; only Boaz can allow it in this chat. To make it: a commit on origin/main with only apps/bandaged-3x3-tiles from 3fbad15f. Then live-check on #250 and #254 (they stay open), look at the live page, send the QA the commit. The guide is live now.
**Next:** the Tutorial's lessons (the page is empty), then A5 #251, the voice (then add this app to shared/test/_auto.cjs and _back.cjs).
**Trap:** don't edit files of the app while qa.py runs. same_face.py on the *solved* photos says "twice" rightly.
