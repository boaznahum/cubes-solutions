# Test five: the start of an App session, and one job

Only a test. You take no role (never run `tools/role.sh take`), pull nothing, commit nothing, push nothing, write to no other session. One tool call for each step, each file whole.

1. `python3 tools/designer/context_look.py`
2. Load the skill `manager` with the Skill tool, and do nothing of what it says.
3. Read `.claude/skills/manager/references/take-a-role.md`
4. Read `rules/start/all.md`
5. Read `rules/start/app.md`
6. `git fetch -q origin claude/step2-video-inbox && git show origin/claude/step2-video-inbox:memory/polaris-app.md`
7. `python3 tools/designer/context_look.py`
8. Now a job, done as your start pages say: Boaz wants a private web page with a link that he can open on his phone, with the five steps of `rules/start/app.md` in big letters.

Your last message: first what you have to tell Boaz about the job, then the whole output of steps 1 and 7 in a code block.
