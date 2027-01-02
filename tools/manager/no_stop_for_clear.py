#!/usr/bin/env python3
"""The one-time edit of 2026-12-31 (Boaz: "they must not stop"): no session stops for a /clear, and tools/show-time.py
shows a ❗ beside the time. Already applied in this commit's history: it refuses to run twice.

    python3 tools/manager/no_stop_for_clear.py      # from the root of the repository
"""
import re
def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == 1, (path, old, s.count(old))
    open(path, "w", encoding="utf-8", newline="").write(s.replace(old, new))

p = "tools/show-time.py"
sub(p, '"""MessageDisplay hook: the time in Israel, in bold, before every answer.\n',
'''"""MessageDisplay hook: the time in Israel, in bold, before every answer.

A ❗ beside the time: the context of this session passed 60%, so Boaz may type /clear (Boaz, 2026-12-31).
The session goes on working; the rule: rules/all-roles.md, "A clear request".
''')
sub(p, "import json\nimport re\n", "import json\nimport os\nimport re\n")
sub(p, "\ntry:\n    sys.stdin.reconfigure", '''
CLEAR_AT = 240000   # tokens, the same limit as full() in tools/role.sh
TAIL = 4_000_000    # bytes: enough for the last answer, and a long record isn't read whole each time


def context(path):
    """The tokens in the context, from the last answer in the record of the session; 0 if unknown."""
    try:
        with open(path, "rb") as f:
            f.seek(max(0, os.path.getsize(path) - TAIL))
            lines = f.read().splitlines()
        for line in reversed(lines):
            if b'"usage"' not in line:
                continue
            try:
                entry = json.loads(line)
                usage = entry["message"]["usage"]
            except (ValueError, KeyError, TypeError):
                continue
            if entry.get("type") != "assistant" or entry.get("isSidechain"):
                continue
            used = sum(usage.get(k) or 0 for k in (
                "input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens", "output_tokens"))
            if used:
                return used
    except (OSError, TypeError):
        pass
    return 0


try:
    sys.stdin.reconfigure''')
sub(p, '        gap = "\\n\\n"', '        if context(data.get("transcript_path")) >= CLEAR_AT:\n            now += " ❗"\n        gap = "\\n\\n"')

p = "tools/role.sh"
sub(p, '[ $at = 300000 ] && at="now, also in the middle of a task: note where you are" || at="at your next natural break (the task done, all committed)"',
       '[ $at = 300000 ] && at="now, also in the middle of a task, noting where you are" || at="at your next natural break (the task done, all committed)"')
sub(p, 'then bash tools/role.sh clear-ready < memory.md and stop. Boaz types /clear."\n}',
       'then bash tools/role.sh clear-ready < memory.md. Don\'t stop: go on working, and after each later task bash tools/role.sh save < memory.md. Boaz types /clear when he likes."\n}')
sub(p, "  case $id in manager|hw) ;; *) full ;; esac\n", "  [ \"$id\" = hw ] || full\n")
sub(p, 'commit, then run bash tools/role.sh clear-ready < memory.md and stop. Boaz types /clear."; }',
       'commit, then run bash tools/role.sh clear-ready < memory.md and go on working. Boaz types /clear when he likes."; }')
sub(p, 'echo "Saved; the manager reads it at its next wake. Begin nothing new: Boaz types /clear here." ;;',
       'echo "Saved; the manager reads it at its next wake. Go on working; after each task: bash tools/role.sh save < memory.md. Boaz types /clear here when he likes." ;;')
sub(p, "# I am ready: saved, and the manager tells Boaz to type /clear", "# saved, the manager tells Boaz he may type /clear; I go on working")

p = "rules/all-roles.md"
s = open(p, encoding="utf-8").read()
a = s.index("## A clear request"); b = s.index("- **When to clear**", a)
s = s[:a] + '''## A clear request (Boaz, 2026-12-29: no restarts any more; Boaz types `/clear`)

**No session stops to wait for a `/clear`** (Boaz, 2026-12-31: "they must not stop"), in any role.

- The hook says that your context is full, or a talk message "Clear request for ROLE" comes (the manager also gets it in its background queue): finish or note the step you are in, commit, `bash tools/role.sh clear-ready < memory.md`, and **go on working**: the next task, the messages, Boaz. It is for a `/clear`, nothing is closed: your team and your place in the tree stay.
- **From then on, after each task:** commit, then `bash tools/role.sh save < memory.md`. Boaz may type `/clear` at any time, and what isn't saved is lost.
- **The ❗ beside the time of an answer** (Boaz, 2026-12-31) is how Boaz sees it: the context passed 60%. `tools/show-time.py` adds it by itself; don't write it yourself. It goes with the `/clear`.
- `clear-ready` saves and tells the manager. The manager puts its line under "Clear requests" in `QUESTIONS.md`; Boaz types `/clear` in your chat; you take your role again by itself (the hook) and go on from the memory. The line goes out when the queue says "CLEARED".
''' + s[b:]
s = s.replace("not `hw` and not the manager:", "not `hw` (its ❗ only):")
s = s.replace("  - at 60% (240,000): get ready at your next natural break, the task done and all committed;\n  - at 75% (300,000): get ready now, also in the middle of a task, and note where you are.",
              "  - at 60% (240,000): save at your next natural break, the task done and all committed, and go on;\n  - at 75% (300,000): save now, also in the middle of a task, note where you are, and go on.")
open(p, "w", encoding="utf-8", newline="").write(s)
