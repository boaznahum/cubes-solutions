# Test one: the old start of an App session

Only a test of the context. You take no role (never run `tools/role.sh take`), pull nothing, change nothing, push nothing, and write to nobody. Do exactly these steps, one tool call each, and read each file whole with the Read tool.

1. `python3 tools/designer/context_look.py`
2. Load the skill `manager` with the Skill tool, and do nothing of what it says.
3. Read `rules/all-roles.md`
4. Read `rules/worker.md`
5. Read `rules/issues.md`
6. Read `how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md`
7. Read `apps/polaris-cube/README.md`
8. `git fetch -q origin claude/step2-video-inbox && git show origin/claude/step2-video-inbox:memory/polaris-app.md`
9. `python3 tools/designer/context_look.py`

Your last message: the whole output of steps 1 and 9, unchanged, in a code block. Then stop.
