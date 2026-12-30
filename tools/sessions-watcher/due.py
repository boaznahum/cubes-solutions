#!/usr/bin/env python3
"""Which sessions are due for a clear? (Boaz, 2026-12-29: no restarts; a session gets ready and Boaz types /clear.)

    python3 tools/sessions-watcher/due.py

One line for each: "due ROLE session_ID TOKENS": any session whose context holds 240,000 tokens or more, 60% of 400,000
(Boaz, 2026-12-30; before: 120 minutes since its last clear), and no request open. At 300,000, 75%, it is asked again, to
get ready at once (role.sh clear-ask words the message by the number). The tokens are in runs/ROLE.md, which the session
writes itself. Nothing printed: nothing to do. Read from the inbox branch: no tokens.
Nobody is asked from 23:00 to 07:00, Boaz's time.
An open request is not repeated: "asked" again only at 75% or after 120 minutes with no answer, "ready" waits for Boaz.
"""
import subprocess
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

REF = "origin/claude/step2-video-inbox"


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout


def fields(path):
    return dict(line.split(": ", 1) for line in git("show", f"{REF}:{path}").splitlines() if ": " in line)


def due(state, clear, run, now, most=240000, firm=300000):
    """state: the role's "state:" line; clear, run: the fields of clear/ROLE.md and runs/ROLE.md; now: seconds. Tokens, or None."""
    if not state.startswith("working since "):
        return None
    try:
        since = datetime.strptime(state.removeprefix("working since "), "%Y-%m-%d %H:%M UTC").replace(tzinfo=timezone.utc).timestamp()
    except ValueError:
        return None
    kind, at = clear.get("state"), int(clear.get("at", 0))
    last, used = int(run.get("last", 0)), int(run.get("context", 0))
    if kind == "ready" and at >= since:
        return None
    if kind == "asked" and now - at < 7200 and not (used >= firm and int(clear.get("used", 0)) < firm):
        return None
    if kind == "cleared" and last <= at:      # the number is still from before the clear
        return None
    return used if used >= most and last >= since else None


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
        if role == "hw":
            continue
        lines = fields(path)
        sid = lines.get("session", "").strip()
        used = sid and due(lines.get("state", ""), fields(f"clear/{role}.md"), fields(f"runs/{role}.md"), now)
        if used:
            print("due", role, f"session_{sid}", used)


if __name__ == "__main__":
    main()
