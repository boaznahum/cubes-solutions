#!/usr/bin/env python3
"""Looks for timed waits in saved transcripts (Boaz, 2026-12-31: nobody wakes on a timer).

Run: python3 tools/sessions-watcher/timers.py FILE...
FILE is a saved result of the tool list_events (a long one is saved to a file by itself).
For each file it prints the time span and every command that starts a wait, listener or
schedule. A line here is a lead, not a verdict: look whether the task has ended since.
"""
import json
import re
import sys

WAIT = re.compile(r"role\.sh listen|wake\.sh wait|wait\.sh|watch\.sh|tree\.py wait"
                  r"|talk\.sh wait|inbox-watch|sleep \d{2,}")
SCHEDULE = re.compile(r"send_later|create_trigger|CronCreate|ScheduleWakeup|^Monitor$")


def events(path):
    text = open(path, encoding="utf-8").read()
    data = json.loads(text[text.index('{"ccr"'):text.rindex("}") + 1])["ccr"]["data"]
    return sorted(data, key=lambda e: e["created_at"])


def calls(event):
    message = event.get("assistant", {}).get("internal_anthropic_catchall", {}).get("message", {})
    return [p for p in message.get("content", []) if p.get("type") == "tool_use"]


for path in sys.argv[1:]:
    seen = events(path)
    if not seen:
        print("==", path, "no events")
        continue
    print("==", path, seen[0]["created_at"][:19], "to", seen[-1]["created_at"][:19], "UTC")
    for event in seen:
        for call in calls(event):
            command = str(call.get("input", {}).get("command", ""))
            if WAIT.search(command) or SCHEDULE.search(call.get("name", "")):
                background = call.get("input", {}).get("run_in_background")
                print(" ", event["created_at"][11:19], call["name"],
                      "background" if background else "", command[:120])
