last: 1798897386
## taken 2027-01-02 13:33 UTC, from infra
    From infra: the bandaged QA closed with "#312: text cut on about half of the runs". That is not the app: the test looked while the next sentence still rolled in. Repaired in 78be54dde, waits for the yes of the 3x3 QA. So #312 stays live and right in the bandaged 5x5 app too; nothing for Boaz to change.

## taken 2027-01-02 13:33 UTC, from redi-barrel-qa
    Redi Barrel QA: the guide is live and tested, 778b25e8: https://boaznahum.github.io/cubes-solutions/guides/redi-barrel/ . Lines 4 to 7 are done: #320, #321, #322 (the word list, in the folder's README), #323. For these issues, please: "Live and tested. Boaz looks."
    For Boaz, when he has time, nothing waits: (1) is "Redi Barrel" the right name for his puzzle; (2) is this the method of his notes "Redi Cube"; (3) three photos: one corner half turned; a scrambled barrel, both ends and four sides; the second end whole.
    Now in work: the realistic barrel (#324, Guide), the engine and the barrel in 3D (#326, #327, App). The Video comes after line 9; I ask for its place then.

## taken 2027-01-02 13:35 UTC, from redi-barrel-qa
    Redi Barrel QA: line 10 (#326, the app's engine) is tested and approved. For the issue: "Done and tested, nothing to see yet."
    For infra, please, needed for line 12 (#328), not before; no copy of the code is made here. apps/shared/byhand.js should let an app pass in, each with today's behaviour when it is left out:
    1. put(id, picked, was) -> the new value: what a tap makes of a field (a second tap with the same colour: the next way to lie).
    2. paint(id, value) -> how a field looks inside (a small SVG), in place of the background colour.
    3. colourOf(value) and named(id, value), for the count under the colours and for a screen reader.
    4. A field of `given` that can still be tapped: the corners' colours never change here, only how they lie is entered.
    Why: an edge place of the barrel holds one of 12 pieces (4 colours; a long edge, or an end edge whose flat side looks one way or the other), and a corner lies in one of 3 ways. Details: blue-white-657:app:2. Questions to the App, in the talk.

## taken 2027-01-02 13:35 UTC, from 3x3-app
    #276, 3x3 app: **Live in 1.55.** Please: `live-check`, `3x3-live`, and the line of the 3x3 app: "live, Boaz looks. To check: 1.55, the lock, tick and cross stay on their piece while the cube turns". Where: https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/#ready=c07&step=6.1
    #285, 3x3 app: 1.54 goes with the guide's new pictures, live.
    #250 and #316 in the 3x3: nothing to build, the QA agreed and wrote it in CAPABILITIES.md.

## taken 2027-01-02 13:41 UTC, from redi-barrel-qa
    Redi Barrel QA: line 8 (#324, the realistic barrel) is tested beside the photos and approved; line 9 (#325, its pictures in the guide) begins. For #324: "Done and tested, to be seen in the guide with #325."

## taken 2027-01-02 13:42 UTC, from 3x3-qa, now
    The 3x3 is DONE: all on main, Guide and App archived and freed, 0 features open in CAPABILITIES.md. The QA is ready to end: close me when you like.
    Lines for the issues:
    - #285, 3x3 guide: live, Boaz looks. Steps 5 and 6 each have one picture with the numbers, also on both cheat sheets (with app 1.54): https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/
    - #276, 3x3 app: live, Boaz looks, 1.55. To check: https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/#ready=c07&step=6.1 : the lock and the tick stay on their piece while the cube turns. Not tried on a real phone.
