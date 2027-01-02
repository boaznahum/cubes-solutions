Saved 2027-01-02 15:25 UTC, commit 6d3589422

In work: nothing. The daily run of 2 January is done and reported to sessions-watcher (talk white-white-324); its two suggestions wait for Boaz, nothing is built:
1. A session with nothing left writes memory and READY FOR SHUTDOWN at once; a later shutdown archives it without waking it (22 sleeping chats woken on 2 January, 13% of the day). Would change end-sessions.md and the watcher's tree.py / skill.
2. A Stop hook that runs the look for news, speaks only when something is there or the look failed (148 steps, 3.4%).

How to do the daily run: the skill usage with 1d, then tools/cube-infra/day_cost.py with the folder of this session in ~/.claude/projects. Numbers: how-to-create-a-cube/designs/short-start/IMPLEMENTATION.md, "The daily run of 2 January 2027". Day 1: 1,039 M tokens, $443, 53 sessions.

Older, open:
- The limit 350,000 costs more per step than 240,000; Boaz chose it and was told.
- The manager runs on Opus, its rule says Sonnet; Boaz was told on 1 January, no answer.
- Q-d863 (is a saved memory empty when all is done?) is Boaz's to decide.
- The QAs of 2x2x3 and Redi Barrel on Opus are Boaz's choice until the cubes are finished (rules/sessions.md).

Didn't work: a hook that is silent when something waits (silence was read as "empty"); stashing files while tests run on them; adding total_cost_usd of resumed sessions (it is cumulative).

Boaz wants: short answers, why before what, and no building without his yes when he asks for an explanation.
