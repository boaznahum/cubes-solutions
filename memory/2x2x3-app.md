Saved 2027-01-02 02:19 UTC, commit 47f87c49

# 2x2x3-app, memory (2027-01-02)
Work: PLAN.md of tools/2x2x3 lines 11-15 (#300-#304), then 17 with the QA (#306). Done and seen good by the QA: #301 (ac121c82).
Talks: white-yellow-276 (me `app`, QA `qa`), white-white-324 (me `app-2x2x3`; asked infra for `many` per colour in shared/src/byhand.js: `(many[k] ?? many)`; no answer yet).
From the QA: ring it as soon as line 13 runs (a ready cube walked to "Solved!"), before 14 and 15. test/qa.py and test/comments.cjs are the QA's: don't change them. Hebrew: middle piece חלק אמצעי, middle layer השכבה האמצעית, pair זוג, sequence רצף, fits מתאים, whole cube כל הקובייה. Take the repair of 2x2 2.1 (165b456c: a new cube starts at once).
apps/2x2x3 began as a copy of apps/2x2. Mine: src/cube legal page recipe engine, test/page stress cube_model. Drawing written, not looked at yet: look render draw view. Still unchanged 2x2 copies until the log says otherwise: index.html app guide arrows signs lesson hand assemble bank moves link way words he notes photos pace version voice, build/*, cubes.json, other tests.
Design:
- stages for the reader: white [1 White on top], first+last [2 The corners in order], middle [3 The middle layer]; hidden faces start LBD, white D, first/last/middle LB, solved none.
- signs: locks on the first-layer corners in 'last', tick/cross on middle pieces after the match; matters: white only W/Y squares; first the pieces with W or yellow squares; last corners; middle all. Advanced starts from a white layer already in order (adv across / adv circle).
- arrows: layers (U round on top; D, E rows), half turns 180 degrees on R/F, swap on the top right corners, across, straight arrow from the floating bottom square to its place, middle swap on R, FL-BR, circle BR FR FL BR, whole() ring for y and z2.
- lessons: puzzle, moves (U U' U2 D E R2 y z2 row), steps, pairs, fit, broken. Scramble: U D E R2 F2.
- No voice yet: a switch; no text promises a voice; the speaker button is for the click.
- hand: 4 sides 2x3 each `y`, then top, then z2 and face U = the bottom; many per colour (W Y 4, B R G O 6).
- assemble: shape gives the kind; sides 3!*2^3 x small 2*4^2 = 1536 ways; photos: net n:2 and 2x3 upright / 3x2 lying, best fit; made-up photos with bpy (wheel in scratchpad/bpy).
- link: 32 letters. Entries for 2x2x3 in the APPS lists of apps/shared/test.
PLAN.md of the app must tell: shorter way of turns; E to the nearest position that fits; "none fits" seen without turning E round; Advanced uses the two shorter sequences; no voice yet.
Rest of #300: column in CAPABILITIES.md, "The apps" line, README, PLAN, apps/index.html + guides/index.html "in progress", version 1.0.
To main only the exact commit the QA approved, never forced. Issues only through the QA.
