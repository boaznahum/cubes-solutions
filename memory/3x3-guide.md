Saved 2027-01-01 12:45 UTC, commit 9b05a37cd

**3x3 guide: state on 2027-01-01, 14:50 Israel time.** You make and change `guides/beginner-3x3/` (page, pictures, both cheat sheets) and `tools/beginner-3x3/`. Work comes from the 3x3 QA; you report there. No listener: `role.sh news`, and ring whom `talk.sh send` names.

**The team closes** when #277 and #278 are live and checked (qa:324): begin nothing new, don't shut down by yourself, the QA closes you.

**In work, NOT on main: #278.** Commit 9b05a37cd on claude/role-3x3-guide, with the app's 469a57d34 (1.50) merged in. Step 4a has two separate tutorials (Boaz: "Use mine ... it should two duffrent tutorial don't try to optimize"): Beginner only `F U R U' R' F'` (dot, line, L, cross; pictures `yellow-one-*`), Advanced two sequences (`yellow-cross-*`, the app's marks). Both sheets: Beginner only. It goes to main ONLY together with the app: with the old word number (new: f5544a49) the live app warns "The guide has changed".
It waits for: 1. the app: `link.mjs` is red (c06 has no step 6 in Beginner now); 2. the bandaged 5x5 app: the number in its recipe.js; 3. the QA's yes to the last commit (it said yes to 1eb7c7148, before the links); 4. Boaz, **Q-ef3f**: "Is step 4a good, so that it can go live together with the app?" Not answered yet. He answers: `wake.sh add 3x3-guide` with `ANSWERED Q-ef3f: "his words"`, tell the QA. After the push: compare the live page, sheets and pictures with the files, `live-page.cjs`, tell the QA and the app, and Boaz here with the link `.../guides/beginner-3x3/#yellow-cross-4a-yellow-up-on`.

**Done today, live: #277** (e8517de60): 4a shows the three edges that move in pink, an arrow for the yellow of each, a round sign on the two that turn over (`moved_edges`, `yellow_ways`, `turn_sign`). Q-7cd2, Q-51be, Q-c449 are answered.

**New tools:** `app_cases.mjs` (do the links of steps 4 to 6 open the case that they name? run it after every change of the app's moves), `step4a_look.cjs`, `step_file.py` (a part of the guide as one file, to show Boaz in the chat before the push).

**How to test, before a push** (`export NODE_PATH=$(npm root -g)`, side by side): `model.py` in the guide's folder; `tools/contact.py`, `guide-check.py`, `guide-rules-check.py beginner-3x3`, `app-version-check.py`; `tools/beginner-3x3/marks.py --check`, `app_cases.mjs`, `app_links.cjs OUT`; `contents-links.js`, `cheat-sheet-fit.js`, `line-breaks.js`, `pictures-sharp.cjs` (each with beginner-3x3); `page.mjs` of both apps, `link.mjs`. Then `git push origin HEAD:main` as a command of its own, `bash tools/checks.sh`.

**Pictures:** only arrows, outlines or words changed: `pip install bpy pillow`, `real3d_guide.py --keep NAMES`, seconds. Black-and-white sheet: `bw_sheet.py`, raise its VERSION. A changed picture needs a new `?v=`.

**Waits for Boaz:** the live issues; only he closes them. In his chat speak only of the 3x3.
