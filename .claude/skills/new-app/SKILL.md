---
name: new-app
description: Start a new guided app for a puzzle of this repository, or its QA session, with every feature and rule that the other apps already have. Use it whenever Boaz says "new app", "new app: skewb", "an app for this cube", "make an app like the 3x3 one", "QA for the X app", or anything like it, at the start of a session or later.
---

# A new app

**First of all: pull main** (`rules/all-roles.md`, "First pull main"): `git fetch origin main && git merge --no-edit origin/main`, then read this skill again if it changed.

Boaz wants to say only the puzzle's name (2026-12-25). Everything else is written down: don't ask for what the common page answers.

**A QA session?** Then follow [`QA-PROMPT.md`](QA-PROMPT.md) and not this file.

## 1. Read, whole

1. `apps/HOW-TO-MAKE-AN-APP.md`: **the common page.** Sessions and how they talk, features, how an app follows its guide, where the apps differ, bugs to look for, parts, voice, tests, what the issues taught.
2. **Every issue with the label `all-apps`,** also the closed ones, with their comments (Boaz, 2026-12-25). Each one is a feature of your app too. An open one gets a line for your app, "- [ ] skewb app: todo", and its label (`HOW-TO-MAKE-A-GUIDE.md`, section 1, "All apps"); a closed one stays closed, and your app has it from its first version. One that has no row in "The features" gets it now.
   `gh api 'repos/boaznahum/cubes-solutions/issues?state=all&creator=boaznahum&labels=all-apps&per_page=100' --jq '.[] | "#\(.number) \(.title)\n\(.body)\n"'`
3. `HOW-TO-MAKE-A-GUIDE.md`, section 1; the README, page and `model.py` of the puzzle's guide.
4. README and `PLAN.md` of the app to copy from:
   - each square has its own colour, one step after the other: `apps/beginner-3x3` (also the realistic cube and the sets of photos)
   - pieces that are joined, or more than three layers: `apps/bandaged-5x5-step2`

**Which puzzle?** If Boaz didn't say it: ask with buttons, the guides that have no app yet. No guide, or an unfinished one: say so and stop. The app follows a guide; it never invents a method.

## 2. Set up, without asking

1. Your session's title: "NAME app" (`set_session_title`), NAME as in the guide.
2. The label `NAME-app` on GitHub (no spaces, no colon) (look first if it is there), and these issues, each with the label, "Boaz: new app" with the date, and the footer: the whole app; one for each stage of section 4 below. They get the label `feature` too. The status `todo` comes by itself.
3. On the common page: a line in "The apps", and a column in "The features", every cell `todo` or `no: why`. **That column is your list of work.** `python3 tools/app-page-check.py` names what is missing.
4. The folder `apps/GUIDE-FOLDER/`. **Copy** the files of the other app and change them; never import from its folder, and don't change that app.
5. `PLAN.md`: every place where the guide leaves a choice, with the answer you took (the guide's order; else the fewest turns of the whole cube). Tell Boaz only those that change what the reader does.

## 3. Ask Boaz only for

- six photos of the real puzzle, scrambled, one of each face (his private Drive; never git). Go on without them, with made-up photos
- Push after the QA's approval, without asking Boaz (2026-12-27); a real question goes app → QA → manager → Boaz, never in the app's own chat
- a place where the guide has no answer: the guide has a gap

Everything else: take the sensible choice, go on, and tell in one line.

## 4. The stages

Each ends with a commit on your branch. Show something early: after stage 2 he can try it.

1. **The solution:** the rules from the page, the cube against `model.py`, the stress test with a referee after every case, spoiled pages all caught. Its GitHub workflow.
2. **The guiding** with ready cubes and subtitles, in English, the Hebrew texts in the same table. **Is there no QA session yet?** (The manager opens it for a new cube.) Then start it now: `create_session` with this repository, `effort: "medium"`, the title "NAME app QA", the branch `claude/NAME-app-qa`, and the text of `QA-PROMPT.md` with the names filled in.
3. **The photos,** with "Is this your cube?", and their sets.
4. **The voice:** when Boaz is happy with the words, make the clips yourself, here in the cloud (section 6 of the common page). Your sentence may have its clip already in another app: same words, same file name.
5. **On the site,** with his yes, and the link at the top of the guide.
6. **Hebrew:** he reads the texts and hears a short sample; then the clips, then live on his word.

## 5. Finished

- No cell of your column says `todo`, and `python3 tools/app-page-check.py` finds nothing.
- The QA session has said "all right" about the version on the site.
- What this app taught is on the common page. A new feature of yours has a cell for every other app, and their sessions know.
