# A short start for every role: how to build it

The design: [`DESIGN.md`](DESIGN.md). Not before Boaz's yes there. The Designer writes the texts, infra the scripts.

## The texts (Designer)

1. `rules/start/`: `app.md`, `guide.md`, `video.md`, `qa.md`, `manager.md`, `infra.md`, `designer.md`, `auditor.md`, `planner.md`, `watcher.md`. Each QA, infra and the manager read the page of their role once and say what is missing.
2. **The skill `manager`** (20,000 characters, loaded whole when a session takes its role): `SKILL.md` keeps "which role?" and part A. The parts B to F and the manager's rounds become files beside it, opened when that job comes.
3. **`HOW-TO-MAKE-AN-APP.md`:** section 10, the story of the issues (17,500 characters), becomes a file of its own. Old text goes out where a newer rule replaces it: "When messages are blocked" still says to keep `talk.sh wait` running in the background, which Boaz ended on 2026-12-31; `rules/sessions.md`, too.
4. **`tools/manager/STATE.md`:** one part "Now", written over. The notes of 28 to 31 December go out; git keeps them. **`QUESTIONS.md`:** only what is open; the rest in `tools/manager/ANSWERED.md`.

## The scripts (infra)

1. `tools/role.sh take` and `who` print the start page of the role and its memory, in place of the list of files to read. Printed once, so nothing is read twice.
2. `tools/role.sh save`, `clear-ready`, `down`: a memory over 4,000 characters is not saved; the message says how long it is, so that the session shortens it and saves again. **Exception:** `down` saves it anyway and says so, because nothing may be lost at a shut-down.
3. `tools/role.sh news`, the first time in a container: now it prints the whole history of a talk (170,000 characters were seen), which is cut off, and new messages are overlooked. New: what came since the role's last step (`runs/ID.md`), the newest first, at most 2,000 characters, then "N older: talk.sh read ...". After that as now, whole and never cut.
4. `tools/start-size-check.py`: every page in `rules/start/` at most 6,000 characters, `STATE.md` at most 4,000, every file named in them is there. It runs with the checks before a push.
5. **One role first:** the App of one cube, for a day. Then the others.

## How it is tested

- `role.sh take` for each role prints at most 12,000 characters in all.
- A page with 6,001 characters is refused; a memory too.
- A new session of the trial role takes its role, does one small issue to its end and breaks no rule. Its QA looks at: labels, version, notes, the approval before the push, no listener.
- `python3 tools/designer/context_look.py` in that session, and in one of the old way: the tokens after taking the role, and after one issue. Both numbers go to Boaz.
- Every sentence that left a file stands in another one, or was replaced by a newer rule: a list of these goes to Boaz.

## Still open

- Boaz's yes to this plan.
- Which cube tries it first: the manager says, the one with work now.
