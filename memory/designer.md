Saved 2027-01-01 13:07 UTC, commit f94bc88d8

BANDAGED 3x3 CHECK (Boaz, 1 January; speech writes "budget 303"): DONE. Plan: top of tools/bandaged-3x3-tiles/PLAN.md, 15 lines, on main. New issues #280 (all apps: outlines), #281 (corners home in Step 2), #282 (words against the guide), all other lines changed by the manager. Its QA has the order to start App and Guide; it may ask me to change the plan.
- Boaz's rule there: a thing that an "All apps" issue covers gets no issue of its own for the cube.
- OPEN with Boaz, asked in my chat: Q-ad4d, may #239 and #240 be closed (they only repeat smaller issues)? His answer goes to the manager: ANSWERED Q-ad4d: "his words". Also asked: the eight drawn films in Drive (#252), five pink outlines in the loop (Q-ea3d, the manager's), a print of the black-and-white sheet (#238).
- Not checked: the films by eye, the app on a real phone.
- Tools for a look: tools/designer/check/ (walk.cjs OUT, guide_shots.cjs OUT, picture_lost.cjs). Some shared tests don't know this app (told the manager for infra). A shared test called with an app's name may take it as its OUTDIR (_click, _top, _settings): look for a stray folder after it.

FREE PLAY (#279, Boaz 2027-01-01): designed and chosen, how-to-create-a-cube/designs/free-play/, sample in tools/designer/free-play/ (make.py OUT.html or FOLDER; check.cjs tests it, half a minute). Nobody builds before the 3x3 app is finished and he says so (Q-6de8, "After").
- A pencil on every page of the guiding; Back goes on with the solution from the played cube, at the first unsolved step, after a page "Does your cube look like this now?".
- He has the private page "Play with the cube: a sample" (only the playing). Changing it: make.py FOLDER, publish again to the same page (needs PAGES, ask him).
- He looks at them in the first cube: the place of the pencil, the page after Back, "Solve it" on the first screen. Not tried on a real phone. Speed of a flick from e.timeStamp; the page for him must be separate files.
CLICK SOUND (#274): chosen, live in the 3x3; built differently and he likes it: correct its DESIGN.md.
WAITS FOR INFRA: it built that app-page-check.py and cube-check.py read how-to-create-a-cube/ISSUES.md (bfb2d0141, branch claude/role-infra-tests, not on main yet, needs a QA yes). Infra tells me when it is on main; only then I move section 10 of HOW-TO-MAKE-AN-APP.md there and repair its references (the table at the top of that page, rules/start/app.md). Also asked: more tries in talk.sh put(), a loud line when a memory isn't saved.
WAITS FOR THE MANAGER: his "go" for STATE.md (one part "Now", at most 4,000 characters) and QUESTIONS.md (only open ones; the rest in ANSWERED.md).
SHORT START is live for all since 1 January. A start far above 42,000 to 57,000 tokens: tools/designer/context_look.py.
The branches claude/test-one-old, test-two-new, test-three, test-four, test-five may go (ask Boaz first).
Always: no app code; clips and samples for Boaz with a link in the message.
STATE: nothing in the middle, all committed and on main.
