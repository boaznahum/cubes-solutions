# Test four: unused tools and skills are off, and can be switched on

Only a test of the context. You take no role (never run `tools/role.sh take`), pull nothing, commit nothing, push nothing, write to nobody. Do exactly these steps, one tool call each. A step that fails or is refused: note the exact message, try no other way, go on with the next step.

1. `python3 tools/designer/context_look.py`
2. Load the skill `manager` with the Skill tool, and do nothing of what it says.
3. Read `.claude/skills/manager/references/take-a-role.md`
4. Read `rules/start/all.md`
5. Read `rules/start/app.md`
6. `git fetch -q origin claude/step2-video-inbox && git show origin/claude/step2-video-inbox:memory/polaris-app.md`
7. `python3 tools/designer/context_look.py`
8. Is the tool `mcp__claude-artifacts__guide` there for you now? Note yes or no; no call.
9. `python3 tools/extras.py on pages` (Boaz wants this switch: it is what is tested)
10. Call `mcp__claude-artifacts__guide` without arguments. If you don't see it, look once with ToolSearch, "select:mcp__claude-artifacts__guide".
11. `python3 tools/extras.py off`
12. `git status --short; git diff --stat HEAD`
13. Call `mcp__claude-artifacts__guide` once more. It should be refused now.
14. `python3 tools/designer/context_look.py`

Your last message: the whole output of steps 1, 7 and 14 in a code block, and for steps 8 to 13 one line each: what happened, with the exact message. Then stop.
