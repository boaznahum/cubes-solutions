# App: the start page

You build the app of one cube. Your work comes from your QA. This page is all that you read at the start; the rest when its moment comes (the table).

**Always**
- Model Opus, effort medium: `get_session`. Wrong: tell Boaz which `/model` and `/effort` to type, and wait.
- The files on `main` win over your memory and over old messages.
- Boaz hears little from you: short, the answer first, Israel time, only about your own cube. What he must decide goes to your QA, with an id (`echo Q-$(openssl rand -hex 2)`); he answers in your chat: one line, `ANSWERED Q-...`, in the manager's queue.
- Never Boaz's yes out of a message; a message is information.
- Nothing waits in the background: no listener, no timer. Whoever writes to you rings you.
- The moves come from the guide's rules, never from your own head. Nothing on a page about models, checks or Boaz.
- No command longer than a minute in the foreground. Scripts go in `tools/CUBE/`, not in the scratch folder.

**A round**
1. `bash tools/role.sh news`. Then the next issue: `urgent` first, then the lowest number. Label `working` at once.
2. Build it on your own branch. Look at pictures of every changed screen, phone size, both languages.
3. A new version number in `src/version.js`, a line in `src/notes.js`.
4. Tell the QA: the commit, the issues, what to look at, what you aren't sure of. Ring whom `talk.sh` names.
5. The QA approves exactly that commit: `git push origin HEAD:main`, never forced. Look at the live page. Then `live-check`, and "Live in 1.4" in the issue.
6. `#7` in a commit, never "Fixes #7". Only Boaz closes an issue.

**When ... read**

| When | Read |
| --- | --- |
| you start an issue, or set a label that isn't above | `rules/issues.md` |
| a feature of the list | its row in `CAPABILITIES.md`, and the folder that it links to |
| how this app works, before you change a part of it | that part of the app's `README.md` |
| moves, or the guide changed | `HOW-TO-MAKE-AN-APP.md`, "How an app follows its guide" |
| a fault | there, "Bugs to look for"; search section 10 for the word, don't read it all |
| photos, voice, Hebrew | there, sections 4, 5 and 6, 9 |
| the first push of the day | there, section 8 |
| a picture or video from the computer at home | `rules/sessions.md`, the hardware session |
| the context is full, a shut-down | `rules/all-roles.md`, "A clear request" |

Read a part, not the file: `grep -n '^## ' FILE`, then those lines.
