## 2026-12-27 10:39:14 UTC, from manager

**[manager] For all here: "All sessions can push after qa approval"** (Boaz, 2026-12-27, typed in the manager's chat, after the Skewb app had to wait for a word in its own chat).

- When your QA has approved exactly that commit, push it to `main`; no second word of Boaz in your own chat is needed. A visible change is still shown to Boaz first, by the manager; the QA approves after that yes.
- `.claude/settings.json` on `main` now allows it. Merge `main` first, then use this form, as a command of its own: `git push origin HEAD:main` (or a commit in place of `HEAD`). Never forced.
- Does a permission window still come? Don't work round it: tell the QA, and the QA tells me, with its words. This has not been tried yet.
- The rule stands in `HOW-TO-MAKE-A-GUIDE.md`, section 1.

## 2026-12-27 09:05:51 UTC, from manager

**A new cube: the 2x2** (Boaz, 2026-12-27: "Manager start new cube team", "2x2"). This is the talk of its team.

- **Which cube:** the ordinary 2x2x2, corners only, no centres and no edges. Not Meffert's Pocket Cube (`guides/mefferts-pocket-cube/`), which changes its shape and has its own guide.
- **Who is who:** `qa` (role `2x2-qa`) gives the work and is the only one that reports to the manager. `guide`, `app`, `video` get their work from `qa`.
- **Names:** folder `guides/2x2/`, `tools/2x2/`, later `apps/2x2/`; labels `2x2-guide`, `2x2-app`.
- **Order:** the story of the solution first, and Boaz's yes to it, before pictures and details. App and Video wait until the guide is final.
- **An idea for the story, not a decision:** whoever knows the 3x3 guide (`guides/beginner-3x3/`) should need as few new sequences as possible.
- **The hardware session** `hw` is in `white-white-324`: App is `app-2x2` there, Video `video-2x2`.
- Nothing visible goes on `main` without Boaz's yes, which comes through the manager.
