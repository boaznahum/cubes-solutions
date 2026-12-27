# One issue for each wish, for all apps: the plan

Boaz, 27 December 2026, 23:05 UTC: "Yes merge". **Nothing on GitHub is changed yet** (looked at and planned only). Do it with one script, `tools/manager/merge_all_apps.py`, first a dry run. Delete this file when done.

## What Boaz was told, and said yes to

- One issue for each wish, with a tick line per cube. It carries the label of every cube where it is still open, so `3x3-app` finds it.
- Boaz says it is good in the 3x3: that line is ticked and the label `3x3-app` goes off. The issue closes when all are ticked; only Boaz's word ticks a line.
- A new cube: an open wish gets one more line and the new label. A closed one stays closed; the new app reads the closed ones too and has them from its first version; its QA tests that. Something missing there: an issue of its own, for that cube.
- Asked with the yes: "what happens if the same issue is found in version 1 or later". Answered: the same issue is opened again, only for that cube: its label comes back, its line is unticked and names the version. The other cubes stay ticked. The QA adds a test, so that it is found the next time.

## The issues (parent: copies that are open now)

33: 35 (34, 3x3, is closed: ticked) · 38: 36 37 · 39: 40 41 · 42: 43 44 · 50: 51 52 · 57: 58 59 · 65: 66 67 · 69: 70 71 · 72: 73 74 · 82: 83 84 · 90: 91 92 · 94: 95 96 · 97: 98 99 · 101: 88 (3x3) 102 · 103: 104 105 106 (3x3 guide) 123 (bandaged guide) · 107: 19 (bandaged) 108 · 127: 128 129 · 135: 136 137 · 188: 189 (2x2) 190 (3x3) live; 191 (skewb) 192 (bandaged) 193 (polaris) todo · 196: one issue already, only its lines and labels.

- 73 and 74 are replaced by 83 and 84 (Boaz, 26 December): 72 can go into 82; see their last comments.
- 19 and 88 are older than their parents, with Boaz's own words: keep the words, link them in the line.
- 140, 141 and 156 are `cube-infra`: not part of this. 196: 2x2 (1.6) and 3x3 (1.17) are repaired, Skewb, bandaged and Polaris not looked at.

## Steps

1. Read all copies again (state, labels, comments): something may have changed.
2. Each parent: put the lines in the body, `- [ ] 3x3: live, Boaz looks. To check: ... (before: #36)`; what to check is in the copy's last "Look at" / "To check". Labels: `all-apps`, those of the cubes still open, the status, `feature` and `urgent` as the copies have them; `copied-apps` off. Set the labels first, then open the issue again. Edit the body, no comment: fewer mails.
3. Each open copy: one comment "Goes on in #38" with the footer, then close it as `duplicate`. That is Boaz's yes to close; nothing else is closed.
4. A few seconds between the writes, or GitHub stops us.

## What must change with it, in the same go

- `HOW-TO-MAKE-A-GUIDE.md`, section 1: the row `copied-apps`, "All apps: ..." with its points 1 to 4, "the label goes on the copies", "found again" (above). Date it.
- `apps/HOW-TO-MAKE-AN-APP.md`: line 43 ("with copies"); cells that are `#191`, `#192`, `#193` become `#188`.
- `tools/app-page-check.py`: it takes a cell as live when its issue is closed or has `live-check`. For an issue of all apps it must read the line of that app instead.
- `.github/workflows/issue-status.yml`: it takes `todo` off when `live-check` is there. An issue with `all-apps` may have both (188: live in two apps, todo in three).
- `.claude/skills/new-app/SKILL.md`: "closed as soon as each app has its copy"; and add: an open wish gets a line and the label of the new app.
- The texts of the labels `all-apps` and `copied-apps` on GitHub.
- The table in `tools/manager/QUESTIONS.md`; tell the Polaris QA and App (open now) in one message.
