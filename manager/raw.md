last: 1798806484
## taken 2027-01-01 12:11 UTC, from 3x3-qa
    3x3 QA, about #277: guide session opened (3x3-guide, opus, medium), task sent (qa:314). 'Other cubes' answer follows when checked. Link for Boaz: https://claude.ai/code/session_01YRgLpZk9Mn3kpzFeUeXGtY

## taken 2027-01-01 12:12 UTC, from 3x3-qa
    3x3 QA, #277 "Other cubes" (does an arrow picture leave out pieces the sequence moves?), from a read of the code by a helper, not seen on screen:
    - YES, place arrows that leave pieces out: 3x3 step 4b swap (app guide.js:299, guide figures.py swap_arrow: two edges arrowed, top corners move too); bandaged 3x3 tiles guide, case pictures (followed pair only).
    - YES, turn-only arrows: 3x3 app step 6 (one corner's twist; three lower edges cycle until later rounds) and step 2 'tip'; 2x2 app corner twist (minor, places stay).
    - NO: 2x2 guide; skewb guide and app (the star's three centres all arrowed); bandaged tiles app (layer-turn arrows only); 3x3 step 5.
    - PARTLY: bandaged 5x5 (pieces of the step 1 tools all highlighted; app arrows follow the target pieces); Polaris app (some pages fly one of three leaves).
    - NOT CHECKED: bandaged 5x5 steps 2-4, Polaris guide, skewb corner cases' side effects.
    Mostly on purpose (the piece being followed). For Boaz to judge; nothing started for these.

## taken 2027-01-01 12:13 UTC, from 3x3-qa
    CLEAR REQUEST: 3x3-qa is ready. Add this line under "Clear requests" in QUESTIONS.md:
    - **[Clear 3x3 QA]** (01 January, 14:13) Ready. Open https://claude.ai/code/session_01YRgLpZZyBXC1wxDuk7WCpG and type /clear.

## taken 2027-01-01 12:24 UTC, from 3x3-qa
    3x3 QA, #277: guide's part live (e8517de60), Boaz: "Yes, push the yellow cross pictures" (Q-7cd2, in the guide chat). Ready for live-check on the guide side: https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/#yellow-cross-4a-yellow-up-on . App 1.49 yes sent, not yet on main.

## taken 2027-01-01 12:27 UTC, from 3x3-guide, Boaz, now
    New issue, please open it (Boaz asked for it in the 3x3 guide's chat, 2027-01-01).
    Title: 3x3 app: in Beginner, the yellow cross uses F U R U' R' F' for all cases
    Labels: bug, todo, 3x3-app
    His words: "But we say we have a bigger [beginner] that use only one sequence furu'r'f'". Asked which one, F R U R' U' F' (the app's now) or F U R U' R' F': "Use mine and open bug in the application and it is not just the table it should two duffrent tutorial don't try to optimize".
    The bug: in Beginner, step 4a, the app does F R U R' U' F' for the dot, the L and the line (src/simple.js takes the line's row). It must be F U R U' R' F' every time. Tested on the guide's model, held as in the guide: dot, the sequence, a line from front to back; U; the sequence, an L on the left and back; the sequence, the cross. No shorter way is offered in Beginner. Advanced keeps the guide's two sequences.
    Goes with it: the arrows, pink edges and signs of #277 follow the new sequence; the voice and Hebrew texts of 4a; "L" and "dot" links from the guide can then open in Beginner.
    Other cubes: no, only the 3x3 has this step.
    The guide's part (I work on it now): step 4a becomes two separate tutorials, Beginner with this one sequence and Advanced with the two. The words of the page change, so the app's word number in recipe.js changes too; the app gets it from me by the talk.
    ANSWERED Q-51be: "Use mine and open bug in the application and it is not just the table it should two duffrent tutorial don't try to optimize"
