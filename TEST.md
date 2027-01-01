# Test two: the new start of an App session

Only a test of the context. You take no role (never run `tools/role.sh take`), pull nothing, change nothing, push nothing, and write to nobody. Do exactly these steps, one tool call each, and read each file whole with the Read tool.

1. `python3 tools/designer/context_look.py`
2. Load the skill `manager` with the Skill tool, and do nothing of what it says.
3. Read `.claude/skills/manager/references/take-a-role.md`
4. Read `rules/start/all.md`
5. Read `rules/start/app.md`
6. `git fetch -q origin claude/step2-video-inbox && git show origin/claude/step2-video-inbox:memory/polaris-app.md`
7. `python3 tools/designer/context_look.py`

Your last message: the whole output of steps 1 and 7, unchanged, in a code block. Then stop.
