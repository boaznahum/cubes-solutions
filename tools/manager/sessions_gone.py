"""Which sessions of the page "Cube sessions" are deleted? (Boaz, 2026-12-27: "some of the deleted session are still shown as archive")

    first call the tool list_sessions with limit 100, then:   python3 tools/manager/sessions_gone.py

It reads the answer of that call from this session's own transcript, and prints each session of the page that is no longer in it, or
that has another state there. Deleted: on the board "closed" with no id; in OLD the line goes away. Before you change a row, ask
get_session once: "not found" is the proof.
"""
import pathlib
import re

import sessions_page as page

logs = sorted(pathlib.Path.home().glob(".claude/projects/*/*.jsonl"), key=lambda p: p.stat().st_mtime)
best = ""
for line in logs[-1].open(encoding="utf-8"):
    if '"tool_result"' in line and "last_id" in line and line.count("session_status") >= 90:
        best = line
assert best, "no answer of list_sessions (limit 100) found: call it first"
text = best.replace('\\"', '"')
live = {m[1]: (m[2], m[3]) for m in re.finditer(r'"id":"(session_\w+)", "title":"([^"]*)", "session_status":"SESSION_STATUS_(\w+)"', text)}
print(len(live), "sessions in the last list")
rows = [(f"{c} {r}", x[0], x[2]) for c, cells in page.ROWS.items() for r, x in zip(page.ROLES, cells)]
rows += [(o[0], o[1], o[3]) for o in page.OTHERS] + [(f"old: {t}, {d}", "archived", sid) for t, d, sid in page.OLD]
for name, state, sid in rows:
    if not sid:
        continue
    if sid not in live:
        print("GONE      ", name, sid)
    elif (live[sid][1] == "ARCHIVED") != (state == "archived"):
        print("OTHER     ", name, sid, "page:", state, "now:", live[sid][1])
