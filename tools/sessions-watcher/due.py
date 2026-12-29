#!/usr/bin/env python3
"""Which sessions are due for a clear? (Boaz, 2026-12-29: no restarts; a session gets ready and Boaz types /clear.)

    python3 tools/sessions-watcher/due.py

One line for each: "due ROLE session_ID MINUTES": the manager or a QA, MINUTES since its last clear (or since it took its
role), 120 or more, and no request open. Nothing printed: nothing to do. Read from the inbox branch: no tokens.
Nobody is asked from 23:00 to 07:00, Boaz's time.
An open request is not repeated: "asked" again only after 120 minutes with no answer, "ready" waits for Boaz.
"""
import subprocess
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

REF = "origin/claude/step2-video-inbox"


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout


def fields(path):
    return dict(line.split(": ", 1) for line in git("show", f"{REF}:{path}").splitlines() if ": " in line)


def due(state, clear, now, most=120):
    """state: the role's "state:" line; clear: the fields of clear/ROLE.md; now: seconds. Minutes, or None."""
    if not state.startswith("working since "):
        return None
    try:
        since = datetime.strptime(state.removeprefix("working since "), "%Y-%m-%d %H:%M UTC").replace(tzinfo=timezone.utc).timestamp()
    except ValueError:
        return None
    kind, at = clear.get("state"), int(clear.get("at", 0))
    if kind == "ready" and at >= since:
        return None
    if kind in ("asked", "cleared"):
        since = max(since, at)
    minutes = int((now - since) // 60)
    return minutes if minutes >= most else None


def night(now):
    """23:00 to 07:00 Boaz's time: nobody is asked, a request would ring his phone."""
    return not 7 <= datetime.fromtimestamp(now, ZoneInfo("Asia/Jerusalem")).hour < 23


def main():
    git("fetch", "-q", "origin", "claude/step2-video-inbox")
    now = datetime.now(timezone.utc).timestamp()
    if night(now):
        return
    for path in git("ls-tree", "--name-only", REF, "roles/").split():
        role = path.removeprefix("roles/").removesuffix(".md")
        if not (role == "manager" or role.endswith("-qa")):
            continue
        lines = fields(path)
        sid = lines.get("session", "").strip()
        minutes = sid and due(lines.get("state", ""), fields(f"clear/{role}.md"), now)
        if minutes:
            print("due", role, f"session_{sid}", minutes)


if __name__ == "__main__":
    main()
