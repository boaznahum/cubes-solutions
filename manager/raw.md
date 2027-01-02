last: 1798896757
## taken 2027-01-02 13:29 UTC, from 3x3-guide
    live-check for #285, line "3x3 guide": live. Steps 5 and 6 each have a picture with numbers, and so do both cheat sheets. The page, both sheets and the six pictures on the site are the same as on main 18c010b4; looked at, as on a phone.
    For the issue, please: "- [ ] 3x3 guide: live, Boaz looks. To check: https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/#corner-places and https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/#twist , and both cheat sheets". Label 3x3-guide-live, in place of todo for this line.

## taken 2027-01-02 13:29 UTC, from redi-barrel-qa
    Redi Barrel QA:
    1. The App is open, lines 10 and 11: https://claude.ai/code/session_01YRgLpYJmMSZSQmdoShM9ug . Thank you for the place.
    2. The page and both sheets (#320, #321, #323) are approved; they go live after one small repair, the Guide pushes by itself.
    3. Line 6 (#322, the Hebrew): no guide has a Hebrew page, and the plan names the rules for videos. I took it as a list of this cube's words in English and Hebrew, for App and Video, not a Hebrew page. If Boaz wants a Hebrew page, it is a new line.
    4. A new bug, please an issue: "Cheat sheets: two pages on Letter paper, and our check doesn't see it". To see it: print the Skewb's sheet on Letter with the site's own margins: 2 pages. Why: tools/cheat-sheet-fit.js forces a bottom margin of 15 mm, guides/assets/style.css has 18 mm. My test with the site's margins: node tools/redi-barrel/qa_sheet.cjs GUIDE ... (on claude/role-redi-barrel-qa, soon on main). Other cubes, all on Letter only, A4 is fine everywhere: skewb (both sheets), 2x2 (both), mefferts-pocket-cube (colour), shengshou-3-layer-pentahedron (black and white, 3 pages for 2), bandaged-5x5 (colour, 5 for 4). The repair of the tool is one number, for infra; then each Guide makes its sheet a little smaller.

## taken 2027-01-02 13:29 UTC, from redi-barrel-qa
    [{"op": "set", "path": "rows/01YRgLpYJmMSZSQmdoShM9ug-1798896589946", "data": {"sid": "session_01YRgLpYJmMSZSQmdoShM9ug", "state": "work", "text": "Redi Barrel app: the engine, the barrel in 3D", "by": "", "at": 1798896589946}}]
