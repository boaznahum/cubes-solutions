#!/usr/bin/env python3
"""MessageDisplay hook: the time in Israel, in bold, before every answer.

A ❗ beside the time: the context of this session passed 350,000 tokens, so Boaz may type /clear (Boaz, 2026-12-31).
The session goes on working; the rule: rules/all-roles.md, "A clear request".

Claude Code sends the answer in parts; only the first one (index 0) gets the time.
Windows has no list of time zones: there it takes the clock of the computer, which is in Israel.
On any error it prints nothing and exits 0, so the answer is shown as it is.
"""
import json
import os
import re
import sys
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

# Markdown that works only at the start of a line: the time goes on a line of its own.
BLOCK = re.compile(r"\s*(#{1,6}\s|```|~~~|\||>|[-*+]\s|\d+[.)]\s|---)")


def israel():
    try:
        return ZoneInfo("Asia/Jerusalem")
    except ZoneInfoNotFoundError:
        return None


CLEAR_AT = 350000   # tokens, the same limit as full() in tools/role.sh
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
    sys.stdin.reconfigure(encoding="utf-8")
    data = json.load(sys.stdin)
    index, delta = data["index"], data["delta"]
    if index == 0 and isinstance(delta, str):
        now = datetime.now(israel()).strftime("%H:%M:%S")
        if context(data.get("transcript_path")) >= CLEAR_AT:
            now += " ❗"
        gap = "\n\n" if BLOCK.match(delta) else " "
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "MessageDisplay",
            "displayContent": f"**[{now}]**{gap}{delta}",
        }}))
except Exception:
    pass
