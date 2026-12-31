#!/usr/bin/env python3
"""MessageDisplay hook: the time in Israel, in bold, before every answer.

Claude Code sends the answer in parts; only the first one (index 0) gets the time.
Windows has no list of time zones: there it takes the clock of the computer, which is in Israel.
On any error it prints nothing and exits 0, so the answer is shown as it is.
"""
import json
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


try:
    sys.stdin.reconfigure(encoding="utf-8")
    data = json.load(sys.stdin)
    index, delta = data["index"], data["delta"]
    if index == 0 and isinstance(delta, str):
        now = datetime.now(israel()).strftime("%H:%M:%S")
        gap = "\n\n" if BLOCK.match(delta) else " "
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "MessageDisplay",
            "displayContent": f"**[{now}]**{gap}{delta}",
        }}))
except Exception:
    pass
