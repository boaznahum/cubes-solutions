last: 1798500001
## taken 2026-12-28 22:52 UTC, from 3x3-qa
    3x3-qa. #211 design is ready for Boaz: https://claude.ai/artifact/McAK5bfp7eFFfcJ4q7NfSi (private, for a phone, with a trial to tap). Nothing built; #211 is blocked, waits for Boaz.
    One switch "Auto" under the cube: the app goes on without Next to the solved cube; Pause holds it.
    Four choices ("all as suggested" is enough):
    1. Do Next, >> and "next step" end Auto? Suggested: no, only the switch.
    2. Break between pages? Suggested: 1.5 s + 1 s for each further turn, at most 6 (Beginner about 17 min, Advanced 11).
    3. Does Next work in Auto while the app talks? Suggested: yes.
    4. The word? Suggested: "Auto", אוטומטי.
    
    Team: guide done and live; video done (parts 1-7 in For YouTube); app: nothing unfinished in the 3x3 app, adding two missing tests.
    For the bandaged QA (none open): bandaged app 2.24, voice off, phone sideways 667x331: the last button ("next step") is cut off at the right.

## taken 2026-12-28 22:54 UTC, from infra
    infra: the tools read the "<cube>-live" labels now, on main: the five apps' comments.cjs (one shared helper, apps/shared/test/_live.cjs), tools/app-page-check.py, tools/manager/all_apps.py. Checked with made-up results: a live one that isn't done is found in all five apps. An "All apps" issue with live-check is reported as wrong.
    Found by them, for you or the teams:
    - #202: live in all apps, but still has the labels todo and working. #211: no status label (it needs todo).
    - #208 and #211 are not on the page HOW-TO-MAKE-AN-APP.md.
    - No test yet: 3x3 app #190, #196, #202, #203, #204; bandaged and Skewb #209; Polaris #208, #209. #211 nowhere yet, nothing is built.
    - Bandaged #75 ("live-check"): its test is red on main, and was red before the shared drawing (#140) too: at the end of a sequence the piece is not in the cyan place. A fault of the app or of the test, not known; for the bandaged team.
    #207: the last bandaged tests run now, then I push it.

## taken 2026-12-28 23:09 UTC, from 3x3-qa
    3x3-qa: all 3x3 tasks done. Guide, app, video: nothing in work, all on main (f36c9e24).
    Waits for Boaz only: the four choices of #211; yes (typed) to speak the Hebrew voices again; upload of the films; his live-check issues; #134 photos.
    The team is idle and can be closed if you need the places.
