#!/usr/bin/env python3
"""The last line of the manager's messages, counted from QUESTIONS.md, so that no count is made by hand.

    python3 tools/manager/queue_line.py

Boaz, 2026-12-28: what blocks others is told apart from what only waits for him.
"""
import pathlib, re, subprocess

s = pathlib.Path(__file__).with_name("QUESTIONS.md").read_text()


def section(title):
    part = s.split(f"\n## {title}", 1)
    return part[1].split("\n", 1)[1].split("\n## ")[0].split("\nAnswered:")[0] if len(part) > 1 else ""


one = lambda head: len(re.findall(r"^\*\*\[", section(head), re.M))
kind = lambda k: len(re.findall(rf"^(?:\d+[a-z]?|Q-[0-9a-f]{{4}})\. \*{k}\.\*", s, re.M))
counts = [(one("Blocks others"), "blocks others", "block others"), (one("Pending"), "pending", "pending"),
          (len(re.findall(r"^- ", subprocess.run(["bash", str(pathlib.Path(__file__).parent.parent / "role.sh"), "clears"], capture_output=True, text=True).stdout, re.M)), "clear request", "clear requests"),
          (kind("Answer"), "answer", "answers"), (kind("Notification"), "notification", "notifications"), (kind("Money"), "money", "money"),
          (kind("Question"), "question", "questions"), (kind("Task"), "task", "tasks"),
          (len(re.findall(r"^- ", section("Long-term tasks"), re.M)), "long-term", "long-term")]
line = ", ".join(f"{n} {a if n == 1 else b}" for n, a, b in counts if n)
print(f"🔴 **{line or 'Queue empty'}**")
