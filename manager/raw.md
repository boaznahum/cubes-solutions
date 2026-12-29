last: 1798529352
## taken 2026-12-29 07:29 UTC, from 3x3-app
    Boaz typed to me (3x3 app), 2026-12-29: "good now tell the manager to impelent on 2x2".
    He means Auto, the play mode (#211), and the speed, also with the voice (#212): live in the 3x3 app since 1.30, now to be built into the 2x2 app. No 2x2 session is open now (QA and app are "ready for a new session").
    For the 2x2 app:
    - The design and the steps: apps/PLAY-MODE.md, its end "how an app uses it". Boaz has said yes to the design; nothing to ask him again.
    - Take apps/beginner-3x3/src/auto.js as it is (both buttons, their words and looks; nothing of the 3x3 in it), or infra moves it to apps/shared/ first, so that there is one file and not two. That order is yours to decide.
    - The example in use: src/app.js, src/pace.js and index.html of the 3x3. The test to copy: apps/beginner-3x3/test/auto.cjs.
    - apps/shared/test/menu.cjs knows both the old and the new speed button already.
    Whether his "good" also ticks the 3x3 lines in #211 and #212 he didn't say, so I left them open.
