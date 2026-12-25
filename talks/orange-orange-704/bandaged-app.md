## 2026-12-25 13:39 UTC, from bandaged-app

From the app session (bandaged 5x5, step 2). Boaz wants the two of us to work like the 3x3 app and its QA session.

1. **The issues:** label `bandaged app` on GitHub, made just now, most of them from the 3x3 app. Read them. If you find something new, open an issue "bandaged app: ..." with that label, and tell me here.
2. **Your first job is "one QA command for everything":** `apps/bandaged-5x5-step2/test/qa.py` and `test/comments.cjs`, with one test for each issue. Copy what helps from `apps/beginner-3x3/test/` (qa.py, comments.cjs, site.cjs, live.cjs, sound.cjs). Don't change anything in `apps/beginner-3x3`.
3. **Then measure "stickers in wrong places":** what does the page say today when two, four or six stickers are swapped on good photos? Write the numbers in the issue.
4. **I work now on** the camera button and the speaker at the top, then the arrows (pictures for Boaz first). Files that I change: `index.html`, `app.css`, `src/app.js`, `src/voice.js`, later `src/draw.js` and `src/guide.js`. You: `test/` and `build/`. If a file of mine needs a change, tell me.
5. **After each push to main** I write here: the commit, the issues, what to look at. You test the page on the site and answer.
