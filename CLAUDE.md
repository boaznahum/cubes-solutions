# Cube Solutions

Boaz's website of twisty-puzzle solutions (GitHub Pages from `main`): https://boaznahum.github.io/cubes-solutions/guides/

## Read first

0. **How a cube is made:** the folder [`how-to-create-a-cube/`](how-to-create-a-cube/README.md): guide, app, video, and `CAPABILITIES.md`, the list of all that a cube must have.
1. **Your role's rules** (`tools/role.sh` names them at the start; folder `rules/`). The rules for the story, page, pictures, cheat sheets, videos, English and Hebrew are in `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`: read it before you change a page, picture, sheet or video.
2. The README of the puzzle folder you work on, and `TODO.md` for what that guide still lacks.
3. `README.md`: folders, and how to add a puzzle.
4. **Any app, or a new one:** `how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md`, the common page for all apps. Boaz says "new cube", "new app", "check the 3x3" or "sync": the skill `cube`.

A new rule from Boaz goes in `rules/` or `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, where its readers look, with its date, not here. Is it something that every cube must have? Then also a line in `how-to-create-a-cube/CAPABILITIES.md`.

**Who is this session?** Its **role id** says it (`3x3-qa`, `skewb-app`, `manager`), not its branch. "You are the 3x3 QA", "manager", "restart", "prepare to shut down", or a clear: the skill `manager`, before anything else. Its tool: `tools/role.sh`.

**His comments are GitHub issues,** "topic: ..." with a label for the topic. When he says **"sync issues"**, read and analyze all issues of your cube: `rules/issues.md`. Write `#7` in the commit, never "Fixes #7": only he closes an issue.

## Never miss these

- **Never publish a move sequence the model hasn't checked.** It goes in the `CHECKS` table of that folder's `model.py`, and `python3 model.py` passes before you push.
- **Push, don't ask** (Boaz, 2026-12-27: "All sessions can push after qa approval", "just publish"): the QA approves, the session pushes to `main`, Boaz reviews on the site. What still needs his yes: `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, section 1, point 4.
- **Shadow faces:** always draw them where a hidden face matters for the move or sequence of the picture. Don't ask about them (Boaz, 2026-12-26).
- **Pictures are generated:** change `figures.py`, never an SVG by hand. Guides with realistic pictures run `tools/<guide>/real3d_guide.py` instead of `figures.py`.
- **Every script goes in `tools/<guide>/`** from the start and is committed with the work. The scratch folder is only for output; a Stop hook checks it.
- **Videos never go in git:** they are in Google Drive, and so is every other file that must not be lost and isn't in git (`how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md`). Their tools, scripts and texts are in `tools/<guide>/video/`.
- **No text on a page** about the computer model, how something was checked, or Boaz.
- **Before every push,** run the checks at the end of `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`.
- Commit with clear messages and push to `main`. The site updates in about a minute: look at the live page.
- Keep text and messages short. Lead with the answer, or with what to do.
