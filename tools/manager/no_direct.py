#!/usr/bin/env python3
"""Refuses send_message to the manager (Boaz, 2026-12-28: "Block them"), but for the ring that wake.sh add prints
(Boaz, 2026-12-31: "Yes, just no timers"): exactly "inbox: background queue, from ROLE", so one short line and nothing else. A PreToolUse hook (.claude/settings.json): the call's JSON on stdin,
exit 2 refuses and the text on stderr goes to the session that tried. Only the SessionsWatcher may (its restart message).
When the roles can't be read, nothing is refused.
"""
import json, os, re, subprocess, sys

BRANCH = "claude/step2-video-inbox"
RING = r"inbox: background queue, from [a-z0-9:-]{1,40}"


def git(*args):
    root = os.environ.get("CLAUDE_PROJECT_DIR", ".")
    return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, timeout=12).stdout


def number(session):
    """session_X, cse_X and X are the same session."""
    return str(session or "").strip().split("_")[-1]


def field(role, name):
    text = git("show", f"origin/{BRANCH}:roles/{role}.md")
    return next((line.split(": ", 1)[1] for line in text.splitlines() if line.startswith(name + ": ")), "")


def main():
    arg = json.load(sys.stdin).get("tool_input") or {}
    git("fetch", "-q", "origin", f"+refs/heads/{BRANCH}:refs/remotes/origin/{BRANCH}")
    manager, me = number(field("manager", "session")), number(os.environ.get("CLAUDE_CODE_REMOTE_SESSION_ID"))
    if me and me in (number(field("sessions-watcher", "session")), manager):
        return 0
    mine = ""
    if me:
        found = git("grep", "-l", "-E", f"^session: {me}$", f"origin/{BRANCH}", "--", "roles/")
        mine = found.split("\n")[0].rsplit("/", 1)[-1].removesuffix(".md")
    to = str(arg.get("session_id") or "")
    direct = (manager and number(to) == manager) or str(arg.get("session_name") or "").strip() == "Cube manager"
    # a QA, infra or the designer was opened by the manager or for it: its "@parent" reaches the manager
    direct = direct or (to == "@parent" and (mine.endswith("-qa") or mine in ("infra", "designer")))
    if not direct:
        return 0
    ring = re.fullmatch(RING, str(arg.get("message") or "")) and arg.get("priority") != "now" and not arg.get("attachments")
    if ring:
        return 0
    print("Refused: nobody messages the manager (rules/all-roles.md). Write it in the background queue, and ring with the line it prints, exactly: "
          f"bash tools/manager/wake.sh add {mine or 'YOUR-ROLE'} < message.md", file=sys.stderr)
    return 2


sys.exit(main())
