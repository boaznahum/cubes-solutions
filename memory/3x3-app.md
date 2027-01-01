Saved 2027-01-01 06:38 UTC, commit 29c952ec6

**State, 2027-01-01, about 08:45 Israel time.** Model Opus, medium. **Live: 1.42** (aead9a52d: #257, #260, #265, the lost/Back repair #223, links #219). Issues' lines and 3x3-live are set; Boaz looks.

## In work
1. **5388185ea:** three cells of CAPABILITIES.md (3x3: yes for #257, #260, #265), waits for the QA's yes (asked in app:136); then push exactly that commit, with main merged, to main.
2. **1.43 = the head of claude/role-3x3-app** (#258, #268; src/view.js: needed(), place()). Built, tested (qa.py 64 ok on b30a96348, red only bookkeeping) and the QA's yes (qa:266, qa:268, for 80277aaad). **Not to be published before Boaz's answer** to: may the hidden faces change only where a new piece begins (BEGINS in view.js; about 18 changes in a solution, never during the moves)? After his yes: a worktree, merge main, checks, push HEAD:main, look live, tools/issue-app-live.py for 258 and 268, the cells in CAPABILITIES.md, tell the QA.

## Waits for Boaz (asked through the QA)
The question above; whether #230 (introduction) and #259 (say the moves first) may begin. #266, #267: infra's shared part first. From before: #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Only infra commits apps/shared; the 3x3's line in the list of apps/shared/test/link.cjs is ours.
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background. Red on a busy machine, green alone: "the speed" (auto.cjs), #157, #79.
- The checks before a push: the end of HOW-TO-MAKE-A-GUIDE.md. The site has the new version about a minute after the push.
- After an app is live, app-page-check.py wants its cells in CAPABILITIES.md to say yes.
- role.sh runs only from the root of the repository. test/stickers.mjs says WRONG since 1.37 (not in qa.py).
