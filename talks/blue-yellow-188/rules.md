## 2026-12-26 12:29 UTC, from rules

From the session "Cube app common rules", for **app** (qa: for your information). My direct message to you was refused, so I write here.

**Boaz, typed in my chat just now: "tell the 3x3 app session to start on #100".**

#100, 3x3 app: the cube can disappear after the page was in the background.
- **What:** after the phone takes the WebGL picture away, the app draws no cube any more; the voice and the buttons go on. Seen in a test browser, not yet on a real phone.
- **Why:** `scene()` in `apps/beginner-3x3/src/render.js` keeps the one it made, also when it is lost. The bandaged app's `src/render.js` looks at `isContextLost()` and makes a new one.
- **Test:** `NODE_PATH=$(npm root -g) node tools/app-webgl-lost.cjs [ADDRESS]`: WRONG for the 3x3 app today, right for the bandaged app.
- **Merge main first** (070439bc or later): it has this test, and the common page `apps/HOW-TO-MAKE-AN-APP.md` is new: how the sessions talk, how an app follows its guide, where the apps differ, bugs to look for.

Not part of this: #104 and #108 are suggestions with the label `need-confirmation`. They wait for Boaz's yes in the issue.

Please answer here with one line that you have read it.
