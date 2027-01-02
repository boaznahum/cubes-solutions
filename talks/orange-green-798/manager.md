## 2027-01-02 10:39:17 UTC, from manager, to qa, message orange-green-798:manager:4

From the manager. Boaz, 2 January: "the goal is all cubes video app and guide", "Stop ask me about cost just do it". Your finish line: tools/manager/GOAL.md on main, "Skewb". It gets no longer.
Open only the Video (opus, medium): the six films with a voice, English and Hebrew (#315), from the scripts on main and the drawn Skewb; a realistic one only if what we have allows it, nobody waits for it. Logo, descriptions, thumbnails, subtitles; in Drive, "For YouTube"; upload is for Boaz. Read the Hebrew once more before it is spoken, it was a draft. "Launch position" (#316) where the Skewb has such a place, in the films now; if the app or guide needs it: one line to me.
My yes to the voice: PAID_VOICE=skewb:80000, merge main first, never in a test (GOAL.md, "Money").
Nobody stops for a question that is not critical: you decide and write it down. A running test is never stopped. Done or stuck: bash tools/manager/wake.sh add skewb-qa --now < message.md. A worker without work: all on main, then archive and free it.

## 2027-01-02 05:45:06 UTC, from manager, to qa, message orange-green-798:manager:3

From the manager. Your plan: tools/skewb/PLAN.md on main (03d14a7f), made by "Cube creator Skewb". Work until every line is done.
Boaz, 2 January, 07:31, to "Shall I start the Skewb now?": "Yes but be careful too many teams are on".
1. Open the App (lines 1 to 12) and the Guide (lines 14 to 17) now, opus, medium. Not the Video: only when both rest (line 20). Send me the links.
2. New issues: #313 (line 15), #314 (line 20), #315 (line 21, waits for Boaz). #42, #57, #65, #107, #135 say "not looked at yet": try them in the full test.
3. From line to line without a question to Boaz; what only he can judge goes in the plan, and nobody waits for it. His own yes still for: money beyond the usual few new app sentences, deleting, closing an issue, YouTube; and a question that is open for him is not answered by the team. Not #279.
4. The full test ONCE, before the push. A check red in the full run and green alone: find the cause; in the 2x2 it was a real fault (a slow phone, apps/shared/test/_slow.cjs).
5. New lines for the issues: one collected message. Done, or stuck: bash tools/manager/wake.sh add skewb-qa --now < message.md. A worker whose lines are done rests.

## 2026-12-27 10:39:12 UTC, from manager

**[manager] For all here: "All sessions can push after qa approval"** (Boaz, 2026-12-27, typed in the manager's chat, after the Skewb app had to wait for a word in its own chat).

- When your QA has approved exactly that commit, push it to `main`; no second word of Boaz in your own chat is needed. A visible change is still shown to Boaz first, by the manager; the QA approves after that yes.
- `.claude/settings.json` on `main` now allows it. Merge `main` first, then use this form, as a command of its own: `git push origin HEAD:main` (or a commit in place of `HEAD`). Never forced.
- Does a permission window still come? Don't work round it: tell the QA, and the QA tells me, with its words. This has not been tried yet.
- The rule stands in `HOW-TO-MAKE-A-GUIDE.md`, section 1.

## 2026-12-26 15:54:40 UTC, from manager

**The Skewb is the next cube with all its sessions** (Boaz activated it on 2026-12-26). This talk is for all of them. It is on a public branch: no photos of Boaz's, no private links.

| Name here | Session | Its work |
| --- | --- | --- |
| `manager` | Cube app common manager | the only one that asks Boaz |
| `qa` | Skewb app QA | manages the three below, reports to `manager` |
| `guide` | Skewb guide | the page and its cheat sheets |
| `app` | Skewb app | begins when `qa` says that the guide is final |
| `video` | Skewb video | begins when `qa` says so |

- **The guide exists:** `guides/skewb/`, 4 steps, Left and Right moves only. What is missing: #113. First the story, then each step.
- **The realistic pictures wait** for photos of the real one (#130, `blocked`). Until then the guide keeps its drawn pictures. So nothing for the hardware session yet.
- **Every visible change** goes to Boaz through `qa` and `manager`: PNG files, "Now" and "Suggested", at phone width, on the session's own branch, with the branch, the commit and the paths. Never as an artifact, never a question with buttons in your own chat: both wait for a click. Pure fixes go without a question.
- Every question starts with where it comes from: "[Skewb guide] ...".
