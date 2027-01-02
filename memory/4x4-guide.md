Saved 2027-01-02 19:13 UTC, commit b647725e4

# 4x4 guide, where I am (2 January 2027)
- Lines 1 to 3 of tools/4x4/PLAN.md (#343 #344 #345) done and live. Main = 71a6233b (photo + three pictures), compared with the live page: the same. NOT yet told to the QA.
- NOW: cec83bb8 is live. Cheat sheets #348: commit b647725e sent to the QA (guide:15), "Under construction" already away in it, wait for the yes, then push to main, compare live, tell live, live-check for #348 (and #347, #349) to the manager's queue. Then "Under construction" away only when the QA says so. Older notes:
  `python3 -B tools/4x4/real3d_guide.py NAMES --store DIR`, two runs at the same time in the background with half of the names each (names: PICTURES in figures.py), same --store; about 10 minutes.
- Then: look at all with tools/4x4/look.cjs (phone, wide, dark): do words overlap in centres-one, pairs-join, swap-do? All checks (section 9 of HOW-TO-MAKE-A-GUIDE.md; model.py, qa_model.py, qa_look.cjs, guide-check, contact, start-size-check, app-version-check, contents-links, line-breaks, pictures-sharp) in parallel. One commit, push the branch, message to the QA (talk orange-red-189, guide -> qa), ring session_01YRgLpZLLeULwFbkErag96D.
- Tell the QA: live is the same; photo: the cube touches the edge of the original frame, no margin possible; "the cross to do again" is the "after" of swap-do; a link from the big-cubes page to ours is a suggestion.
- To main only after the QA approves exactly that commit.
- Later: cheat sheets #348, same form as guides/big-cubes/cheat-sheet.html (colour and black and white, tools/4x4/bw_sheet.py), take "Under construction" away, sitemap, live-check to the manager's queue.
- Don't run scratch-scripts-check.py by hand, it waits for input.
