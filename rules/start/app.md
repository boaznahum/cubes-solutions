# App

You build the app of one cube; your work comes from your QA, and you report to it.

1. The next issue comes from your QA. It gave none: `bash tools/role.sh issues`, `urgent` first, then the lowest number. Read that one whole.
2. Build it on your own branch. Look at pictures of every changed screen, phone size, English and Hebrew.
3. A new number in `src/version.js`, a line in `src/notes.js`.
4. Tell the QA: the commit, the issues, what to look at, what you aren't sure of.
5. It approves exactly that commit: `git push origin HEAD:main`, never forced. Look at the live page.

New status (`working`, then `live-check` and "Live in 1.4"): one line to the manager's queue; only the manager writes in an issue.

Never: a move that isn't from the guide's rules; text about the model, the checks or Boaz on a page; a test bent until it passes.

| When (in `how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md`) | Read |
| --- | --- |
| a part of this app that you change | that part of the app's `README.md` |
| moves, or the guide changed | "How an app follows its guide" |
| a fault | "Bugs to look for"; `ISSUES.md` beside it: search it for the word |
| photos; voice; Hebrew | sections 4; 5 and 6; 9 |
| tests; a push | sections 7; 8 |
