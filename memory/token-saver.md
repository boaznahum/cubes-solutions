Saved 2027-01-02 15:01 UTC, commit e14a93a0

In work: nothing. All nine points of the manager's order of 1 January are done and on main; the numbers are in how-to-create-a-cube/designs/short-start/IMPLEMENTATION.md.

Done: clear request at 350,000, once (Q-046a); a restart prints one line; changed rules as a diff; the manager's hook says whether its queue is empty; the manager is rung only when Boaz says "send to the manager"; q.py for Boaz's queue; capabilities.py; role.sh issues (only the QA looks at the start); compare_tokens.sh: 46% fewer tokens read again in a small job.

Seen on 2 January: the QAs of 3x3, 2x2x3 and Skewb used role.sh issues at their start, 62,000 to 71,000 tokens soon after.

Open, nobody asked for it yet:
- A day of real work, before and after, is not measured. Before: 1 January, 242,000 tokens on average in runs/, 56% over 240,000, 36 of 107 looks in the manager's queue empty, 103 clear requests for 10 clears.
- The limit 350,000 costs more per step than 240,000; Boaz chose it and was told.
- The manager runs on Opus, its rule says Sonnet; Boaz was told on 1 January, no answer.
- Q-d863 (is a saved memory empty when all is done?) is Boaz's to decide.

Didn't work: a hook that is silent when something waits (silence was read as "empty"); stashing files while tests run on them; adding total_cost_usd of resumed sessions (it is cumulative).

Boaz wants: short answers, why before what, and no building without his yes when he asks for an explanation.
