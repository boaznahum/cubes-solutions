# The working plan of a cube

Boaz, 2027-01-01 (#269): "The skill create a working plan for the cube team. If it is a new cube, then the manager creates it [the team]; if it is existing, the manager starts the tree. In both cases it assigns the work: the creator plans, and the QA works till it is done."

| Who | What |
| --- | --- |
| **The creator** ("Cube creator NAME", on the model that Boaz chose) | looks, asks Boaz once, writes the plan; later changes the plan when the QA needs it. It builds nothing |
| **The manager** | makes the team of a new cube, or starts the tree of an existing one, and gives the plan to the QA |
| **The QA** | gives each line to Guide, App or Video, checks what comes back, and goes on until every line is done |

## The plan

**The file is `tools/<guide>/PLAN.md`,** on `main`. Is there one already: the new plan goes at its top, what is finished stays below as history. An example: [`tools/bandaged-3x3-tiles/PLAN.md`](../tools/bandaged-3x3-tiles/PLAN.md).

1. **What is known:** the puzzle, the source of its solution, Boaz's answers, his pictures and where they are. The QA and its team must not have to ask again.
2. **The work, one table,** in the order in which it is done. Small lines: one session finishes one in a few hours.

| No. | Work | Who | Waits for | Done when | Issue |
| --- | --- | --- | --- | --- | --- |
| 1 | the model of the puzzle | Guide | - | `python3 model.py` passes | #... |

   - A new cube: every line of [`CAPABILITIES.md`](CAPABILITIES.md) is in one of them. An existing cube: what [`CHECK-A-CUBE.md`](CHECK-A-CUBE.md) found missing, the important first.
   - "Done when" is something that the QA can look at or run, never "works well".
   - What can go side by side has no "waits for", so that no session stands still.
3. **What went wrong in other cubes,** and what is done here instead.
4. **What still needs Boaz,** and which line waits for it. All the others go on without him.

Each line has its issue (`rules/issues.md`); the state is in the issue, not in the plan, so the two can't differ.

## From the plan to the work

1. **The creator** pushes the plan, then tells the manager: `bash tools/manager/wake.sh add ROLE --now < message.md`, (`ROLE`: its own role id), and rings as it says. In the message: "new cube" or "existing cube", the path of the plan, which of Guide, App and Video have work in it. It opens no session of the team itself.
2. **The manager:**
   - A new cube: [`NEW-CUBE.md`](NEW-CUBE.md), sections 3 to 5: the roles, the labels, the QA.
   - An existing cube: the skill `manager`, part C, with only those sessions that have work. Sessions that are open already stay.
   - In both: the first word to the QA is "Your plan: `tools/<guide>/PLAN.md`. Work until every line is done." Then it tells the creator the QA's name in the talk.
3. **The QA** reads the whole plan, gives out every line that waits for nothing, and after each finished line the next. It doesn't ask Boaz whether to go on.
   - A line can't be done as written, or something is missing: it asks the creator, not Boaz. The creator changes the plan.
   - After every push to `main`: the issue, as always.
4. **Done:** every line is live. The QA runs `python3 tools/cube-check.py CUBE` once more; what it still names is a new line or has a reason. Then it tells the creator and the manager, and the creator tells Boaz, short, with the links.
