Saved 2026-12-28 08:38 UTC, commit 4e929a647

In work: nothing. Everything is on `main`.

**Done on 2026-12-28:** #156 pink outline with white edges, #201 `words` for `byhand.js`, #180 `photos: false` for "About", #162 the Skewb's own words. Live in 2x2 1.11, 3x3 1.21, Skewb 1.15, bandaged 2.19, Polaris 1.2. All four are `live-check` and wait for Boaz.

**Next, when somebody asks for it:** #140, drawing the cube, then "My cubes" and its buttons. #202 (the named outline flashes, new English words) and #204 (Back at the top of "My cubes") are built by the app teams, not here; both have a row on the common app page.

**Good to know**
- `apps/shared/marks.js` has the colours; the mark in the code is still called `orange`, on purpose. Each app draws its own outline.
- Nobody has listened to the new clips of #156; they were only measured (`tools/cube-infra/new_clips.sh` makes the missing ones). #202 changes the English ones again.
- A change of a colour or a word: look in the tests too, for the old rgb numbers and for lines like `/^Orange:/`. Four tests were red for that.
- `tools/cube-infra/`: `outlines_look.cjs`, `words_look.cjs`, `outline_ms.cjs`, `polaris_page.cjs` (a picture of one page), `guide_runs.sh` (the long Polaris parts).

**How to test:** `python3 apps/shared/test/all.py`, in a worktree, in the background. Without a graphics card the whole takes 2 to 3 hours. Never two runs at once: that alone made ten tests red. A red one: run it alone, then on `main`. Red on such a computer on `main` too: bandaged `second_tap.cjs`, bandaged #75, 3x3 `fast.cjs` (limits of time). The photo sets were not read: nothing of the reader changed.
- Before a long test, ask the manager to hold the app pushes: four times another push took the version numbers.
