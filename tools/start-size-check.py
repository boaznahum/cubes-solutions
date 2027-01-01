#!/usr/bin/env python3
"""The texts that a session reads at its start stay short (Boaz, 2027-01-01; how-to-create-a-cube/designs/short-start/).

    python3 tools/start-size-check.py [FOLDER]      exit 1: one is too long, or names a file that is not there
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent)
START, PAIR, SKILL, STATE = ROOT / "rules/start", 6000, 2000, 4000      # characters; only Boaz raises a limit
bad = []


def size(path):
    return len(path.read_text(encoding="utf-8"))


def limit(what, n, most):
    if n > most:
        bad.append(f"{what}: {n} characters, at most {most}. A new rule goes in the long file; here one in, one out")


def files_in(path):
    """Every file named in `...` that looks like a path from the root of the repository."""
    for name in re.findall(r"`(?:bash |python3 )?([\w.-]+(?:/[\w.-]+)+/?)[^`]*`", path.read_text(encoding="utf-8")):
        if re.match(r"(rules|tools|how-to-create-a-cube|apps|guides|\.claude)/", name) and not re.search(r"[A-Z]{3,}/|/NAME|GUIDE/", name):
            if not (ROOT / name).exists():
                bad.append(f"{path.relative_to(ROOT)}: {name} is not there")


pages = sorted(START.glob("*.md"))
for page in pages:
    limit(f"rules/start/all.md with {page.name}", size(page) + (size(START / "all.md") if page.name != "all.md" else 0), PAIR)
skills = sorted((ROOT / ".claude/skills").glob("*/SKILL.md"))
for skill in skills:
    limit(str(skill.relative_to(ROOT)), size(skill), SKILL)
state = ROOT / "tools/manager/STATE.md"
if state.exists():
    limit("tools/manager/STATE.md", size(state), STATE)
queue = ROOT / "tools/manager/QUESTIONS.md"
if queue.exists() and re.search(r"^(Answered|Done):", queue.read_text(encoding="utf-8"), re.M):
    bad.append("tools/manager/QUESTIONS.md: an answered item is in it. Take it out with tools/manager/q.py answered")
for path in pages + skills:
    files_in(path)
print("\n".join("WRONG " + b for b in bad) or f"ok: {len(pages)} start pages, {len(skills)} skills")
sys.exit(bool(bad))
