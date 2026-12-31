#!/usr/bin/env python3
"""The one-time edit that makes "start the X app" open only what contains it (Boaz, 2026-12-31): tree.py and the two skills.
Already applied, so a second run stops at its first check. Run from the root: python3 tools/manager/start_minimal.py
"""


def sub(path, old, new):
    text = open(path).read()
    assert text.count(old) == 1 and new not in text, (path, old)
    open(path, "w").write(text.replace(old, new))


T = "tools/sessions-watcher/tree.py"
sub(T, '        extra = [f"{args[0]}-{job}" for job in args[1:]]      # "up polaris auditor": only when Boaz asks for it\n',
    '        extra = [f"{args[0]}-{job}" for job in args[1:] if job == "auditor"]      # "up polaris auditor": only when Boaz asks\n'
    '        only = [f"{args[0]}-{job}" for job in ("qa", *args[1:]) if job != "auditor"]\n'
    '        members = members_of(command, args[0], roles())\n'
    '        if command == "up" and len(only) > 1:          # "up 3x3 app": the app and its QA, nothing more\n'
    '            members = [n for n in members if n in only]\n')
sub(T, '"members": members_of(command, args[0], roles()) + extra,', '"members": members + extra,')
sub(T, "    python3 tools/sessions-watcher/tree.py down bandaged ",
    "    python3 tools/sessions-watcher/tree.py up 3x3 app          only the app and its QA\n"
    "    python3 tools/sessions-watcher/tree.py down bandaged ")
sub(".claude/skills/manager/SKILL.md", '**"Start all tree"**',
    '**One session named, only the minimal tree that contains it** (Boaz, 2026-12-31: "if I say start the app then only the minimal that contains it"). '
    '"Start the 3x3 app": the manager opens the QA, the QA opens the App, and no Guide or Video. The same for the guide or the video. '
    'The tree: `tree.py up 3x3 app`.\n\n**"Start all tree"**')
sub(".claude/skills/sessions-watcher/SKILL.md", "`python3 tools/sessions-watcher/tree.py up CUBE` (or `all`), then send the manager Boaz's words.",
    "`python3 tools/sessions-watcher/tree.py up CUBE` (or `all`), then send the manager Boaz's words. "
    "One session named (\"start the 3x3 app\"): only it and its QA, `tree.py up 3x3 app` (Boaz, 2026-12-31).")
