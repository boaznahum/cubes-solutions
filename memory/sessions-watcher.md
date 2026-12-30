Saved 2026-12-30 11:47 UTC, commit dffc6c37

**Memory of the SessionsWatcher** (30 December 2026, 13:47 Israel time, before Boaz's /clear of this same session)

- Clear requests replaced the restarts (skill sessions-watcher, "Clear requests"; rules/all-roles.md "A clear request"). Now by context size, 60% / 75%. No requests 23:00-07:00 (my addition; Boaz told, no answer).
- infra and polaris-app: cleared. In Boaz's queue at 13:47: clear for me, the manager (ready since 11:43) and the Polaris QA (since 07:03).
- The page "Cube sessions": tools/manager/sessions_page.py; rebuild on "Refresh" (his button or the word). Never write its id or private links into git or memory.
- Boaz may say "shut down ..." (skill, tree.py) or "clear the X" (role.sh clear-ask X).
- Times for Boaz: Israel time.
- Asked and not answered: should the manager also ring his phone for a clear request.

**After the clear:** in the background, both with timeout 7200000: `bash tools/role.sh listen` and `bash tools/sessions-watcher/wait.sh`. Start each again when it ends.
