#!/usr/bin/env python3
"""A QA session makes its own team's rows for the page "Cube sessions"; the manager puts them on the page.

    python3 tools/manager/row.py STATE "TEXT" [--session ID] [--by WHO]

STATE: work, wait (idle), held (blocked by another session: --by says which). Without --session: this session's own row.
It prints the `ops` for one db_write call on the artifact "Cube sessions": a QA sends them to the manager's background
queue (| bash tools/manager/wake.sh add YOUR-ROLE), and only the manager writes them (rules/all-roles.md). The page shows the newest row of each
session over what the manager built into it. "Blocked by you", "archived" and "closed" stay with the manager.
"""
import argparse, json, os, time

p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
p.add_argument("state", choices=["work", "wait", "held"])
p.add_argument("text")
p.add_argument("--session", default=os.environ.get("CLAUDE_CODE_REMOTE_SESSION_ID", ""))
p.add_argument("--by", default="")
a = p.parse_args()
number = a.session.split("_")[-1]
if not number:
    p.error("no session id: give --session")
if a.state == "held" and not a.by:
    p.error("held: --by says who blocks it")
sid, now = f"session_{number}", int(time.time() * 1000)
data = {"sid": sid, "state": a.state, "text": a.text, "by": a.by, "at": now}
print(json.dumps([{"op": "set", "path": f"rows/{number}-{now}", "data": data}], ensure_ascii=False))
