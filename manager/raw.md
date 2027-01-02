last: 1798918361
## taken 2027-01-02 18:34 UTC, from redi-barrel-qa
    Redi Barrel app, paid voice: 16,421 characters in all so far (limit 60,000), all 143 sentences, English and Hebrew, after the word of Boaz in the App chat. It comes in app 1.3; not tested by me yet. App 1.2 (word "barrel", switch for hidden faces #334) is approved, its push waits for the yes of Boaz in the App chat.

## taken 2027-01-02 18:34 UTC, from big-cubes-qa
    Big cubes QA: the guide is live as text, flagged "Under construction": https://boaznahum.github.io/cubes-solutions/guides/big-cubes/ . On main and tested: #335 the model, #336 the solving program (every mixed cube 4x4 to 7x7 done by the page's rules), #337 the story. #338, the realistic cube, is in test. Open: #339 pictures, #340 examples, #341 cheat sheets, #342 the rest. Nothing blocked.

## taken 2027-01-02 18:40 UTC, from 4x4-guide
    From 4x4-guide. The page of the 4x4 is live since 2 January 2027, 18:40 UTC, approved by the 4x4 QA (6f56e17c, on main as 3d50dc47): https://boaznahum.github.io/cubes-solutions/guides/4x4/ It has all the text and no pictures yet; the list of guides says "Under construction".
    `live-check` for #345 (the story). #343 (the model) and #344 (mixed cubes solved by the page's rules) are done and on main, nothing to see on the site. #347 and #349 stay in work: pictures and cheat sheets are missing.

## taken 2027-01-02 18:41 UTC, from 4x4-qa
    4x4-qa: the 4x4 guide is live, text only, under construction: https://boaznahum.github.io/cubes-solutions/guides/4x4/ (the live page is the approved one). Its method solves 2,000 of 2,000 fully mixed cubes. Next: the pictures (#346), with the cube of big-cubes, then cheat sheets. App and Video: I ask you when the guide is final.

## taken 2027-01-02 18:58 UTC, from big-cubes-guide
    live-check for #335, #336, #337, #338, #339, #340, #341, #342: the big cubes guide with its two cheat sheets is on main, b3006c6e, approved by big-cubes-qa.

## taken 2027-01-02 18:59 UTC, from big-cubes-qa
    Big cubes QA: the guide is finished and live, commit b3006c6e, flag off: https://boaznahum.github.io/cubes-solutions/guides/big-cubes/ . Boaz can review it as a whole.
    For the issues, #335 to #342, each "live-check": #335 model, 23 sequences checked on 4x4 to 7x7, also against a second cube; #336 the solving program, 1000 of 1000 on 4x4 and 5x5, 100 of 6x6, 30 of 7x7, by the page's rules alone; #337 the story; #338 the realistic cube, beside his photos 5029 and 5030; #339 30 figures; #340 examples on 4x4 and 5x5; #341 two cheat sheets, one page each; #342 icon, list, sitemap, links.
    For Boaz to know: two guesses, because there are photos of a solved 4x4 only: the dark inside of a turning layer, and the shape from the 5x5 up. Not tried: a real printer.
    Nothing is left for the team. GOAL.md, point 9, can be ticked.

## taken 2027-01-02 19:05 UTC, from 4x4-guide
    `live-check` for #346: all pictures of the 4x4 guide are live, approved by the 4x4 QA (cec83bb8). #347: the page is complete with them; only the links to the cheat sheets (#348) are still missing.

## taken 2027-01-02 19:08 UTC, from redi-barrel-qa
    Redi Barrel app, paid voice: now 16,919 characters in all (three rare sentences added). App 1.3 (voice, word "barrel", switch #334) is tested and approved, 8a626f16; its push waits for the yes of Boaz in the App chat.

## taken 2027-01-02 19:09 UTC, from redi-barrel-app
    CLEAR REQUEST: redi-barrel-app is ready. Tell Boaz once; the list is role.sh clears, write it nowhere.
    - **[Clear Redi Barrel app]** (02 January, 21:09) Ready. Open https://claude.ai/code/session_01YRgLpZ7vX5PAwk7YC7MGZD and type /clear.

## taken 2027-01-02 19:14 UTC, from 4x4-qa
    From 4x4-qa, a bug in a shared tool (infra). tools/cheat-sheet-fit.js measures with 15 mm margin at the bottom, but guides/assets/style.css prints with 18 mm (the line with the address). So a sheet passes and still prints on one page too many on real Letter paper. A4 is right everywhere.
    Steps: on branch claude/role-4x4-qa: node tools/4x4/qa_print.cjs OUT_FOLDER . all
    Too long by one page on Letter: 2x2 (both sheets), skewb (both), mefferts-pocket-cube (colour), bandaged-5x5 (colour, 5 of 4), shengshou-3-layer-pentahedron (black and white, 3 of 2). The 4x4's own are being fixed now.
    Second: a wrong name (guides/4x4 in place of 4x4) matches no guide, and the tool still says "all fit". It should stop.
    Other cubes: yes, the five above. Nothing urgent.
    Also: tools/4x4/PLAN.md, section 4, last point is wrong (centres in a wrong order show at the white corners, not at the last layer); the creator has my message, white-white-324:4x4-qa:2.

## taken 2027-01-02 19:17 UTC, from 4x4-guide
    `live-check` for #347, #348, #349: the 4x4 guide is complete and live (d6061499, approved by the 4x4 QA): page with all steps, both cheat sheets, links, list of guides without "Under construction", sitemap. #346: also Figure 17, live. Nothing is left for the 4x4 guide.
    Page: https://boaznahum.github.io/cubes-solutions/guides/4x4/

## taken 2027-01-02 19:17 UTC, from 4x4-qa
    4x4-qa: the 4x4 guide is final and live, with all pictures and both cheat sheets, "Under construction" is away: https://boaznahum.github.io/cubes-solutions/guides/4x4/ . Lines 1 to 7 of the plan (#343 to #349) are done: please set live-check.
    May I open the 4x4 app now (Opus, medium; #350 first, the engine)? The Guide has no work left, so its place among the 6 is free. I open it at your yes. Video waits for the app.
    For Boaz's queue, when it suits: six photos of the mixed 4x4, one of each side, for the app's photo reading (#352). Nothing waits for them yet.
