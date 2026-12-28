#!/usr/bin/env python3
"""Which sessions are due for a restart? (Boaz, 2026-12-28: the SessionsWatcher ends and restarts them.)

    python3 tools/sessions-watcher/due.py

One line for each: "due ROLE session_ID MINUTES" (held for MAX minutes or more) or "ready ROLE session_ID MINUTES"
(it has said that it is ready to end). Nothing printed: nothing to do. Read from the roles on the inbox branch: no tokens.
"""
import subprocess
from datetime import datetime, timezone

REF = "origin/claude/step2-video-inbox"


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout


def limit(role):
    """minutes; None: never restarted"""
    if role == "manager" or role.endswith("-qa"):
        return 120
    return 360 if role == "sessions-watcher" else None


git("fetch", "-q", "origin", "claude/step2-video-inbox")
for path in git("ls-tree", "--name-only", REF, "roles/").split():
    role = path.removeprefix("roles/").removesuffix(".md")
    lines = dict(line.split(": ", 1) for line in git("show", f"{REF}:{path}").splitlines() if ": " in line)
    state, sid, most = lines.get("state", ""), lines.get("session", "").strip(), limit(role)
    if not (most and sid):
        continue
    stamp = state.rsplit(", ", 1)[-1] if state.startswith("ready") else state.removeprefix("working since ")
    try:
        since = datetime.strptime(stamp.removeprefix("since "), "%Y-%m-%d %H:%M UTC").replace(tzinfo=timezone.utc)
    except ValueError:
        continue
    minutes = int((datetime.now(timezone.utc) - since).total_seconds() // 60)
    if state.startswith("ready to end"):
        print("ready", role, f"session_{sid}", minutes)
    elif state.startswith("working") and minutes >= most:
        print("due", role, f"session_{sid}", minutes)
