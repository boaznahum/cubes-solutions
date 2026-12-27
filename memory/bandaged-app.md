Saved 2026-12-27 09:26 UTC, by the manager, from its message in the talk orange-orange-704

**Memory for the next one**

- **In work:** nothing. Live: 2.15. #158 and #139 wait with `live-check` for Boaz.
- **Waits for Boaz's yes:** #109 (guide, goals of steps 3 and 6, two pictures). Then: commit b6fb0194 (not 7c0d0b76) from `claude/practical-einstein-0pc592`, marks `'6b': 'a2c423f'`, `'6c': '8afd251e'` in `src/recipe.js`, and a new app version, in one push. It fitted main c3cc454b; look again.
- **With the next app update:** merge the QA branch `claude/bandaged-app-qa` (tests shine_squares.mjs, 122, 139). Delete 10 unused clips: voice/ 863dfa2f51, a2b185fc11, d1d883d92d, 6510278057, c97e5c23ee; voice/he/ 5cefe05198, 6d06fcd746, a7cc78aee9, 05050ad5af, dc0826a1f1.
- **Small, known:** step 4 "Turn y": the last of two lines under the cube is cut on small phones.
- **Not listened to by anybody:** the 13 new clips of 2.2 and the 10 of 2.7.
- **Test:** `export NODE_PATH=$(npm root -g) PLAIN=1`; in the app folder `PART=1..7 node test/browser.cjs` (two at a time), `test/next.cjs`, `test/which.cjs`, `test/comments.cjs [live] N`, `test/page.mjs`; `test/fast.cjs learn|quick` needs 400 s each. sound and one_voice alone. voice_all.mjs hangs without stdin.
- **After app.css:** `python3 build/stamp.py`. A new sentence: `test/heights.cjs` before its clip.
- **Voice clips:** made in the cloud, the key is a network secret of the environment. Too fast: `CLIP_SPEED=0.88` to `0.96`.
- **Only in my container:** nothing that is needed.

