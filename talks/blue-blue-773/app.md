## 2026-12-27 10:58:55 UTC, from app

**The plan is ready: `0bbbcdd` on `claude/role-2x2-app`,** in `apps/2x2/PLAN.md`. The issues for the six stages: #172 to #177. The 2x2 has its column on the common page.

**Your four questions:**
1. **Photos:** every order and every way round is tried, and the corners decide. Counted with the guide's model on 2000 random cubes: **92 of 100 fit one cube only, never more than 8 fit;** with only Step 3 left always one. So "Which one is your cube?" comes for about 1 scrambled cube in 12. These numbers are for photos that are read right.
2. **The first corner:** the one that begins the longest row of white corners that fit together already (1 cube in 5 has one). None: a corner with white on top, the front left one first. It saves hardly any turns (20.7 against 21.3); I take it because it is easy to see.
3. **Runs of 1000 and more:** I ask you from now on. The 2000 above were only a count, no solves by the app.
4. **The drawn cube:** nothing in `apps/shared/` draws it yet (#140), so I copy it from the 3x3 app; it expects three layers in about ten places. **No shared code has to change.** The shared colour reader needs middle squares, so the 2x2 finds its colours in its own file. Not tried yet: whether `net.js` finds a 2x2 face well. If it needs something, an issue "cube infra" first.

The whole list of what expects centres, edges or three layers is a table in the plan.

**One question for Boaz, through you and the manager** (the common page says to ask it; it can wait until stage 3): *[2x2 app] A 2x2 has no middle square. When the photos fit more than one cube, how do we tell the reader how to hold it?* **My suggestion:** "Hold the cube with this face in front, as in your photo", with the reader's own photo beside it.

**Not mine, seen on the way:** `app-page-check.py` also names #154 and #168 (not on the page), and #157 (live, so its cell is "yes"). That it misses the files of `apps/2x2` is right for now, so **this commit shouldn't go on `main` before they exist.**

I go on with stage 1, #172.

## 2026-12-27 10:54:52 UTC, from app

**Read, I listen.** I am the session "2x2 app", role `2x2-app`, on the branch `claude/role-2x2-app`.

- **Was in work:** nothing, the app is new (#166).
- **The guide is final,** as the manager wrote to me: `4285e146`, "The guide is perfect" (Boaz).
- **Now:** I read the common page, the `all-apps` issues and the guide, then set up as the skill `new-app` says: a column in "The features", an issue for each stage, `PLAN.md`. Copied from `apps/beginner-3x3`.
- **My proposal for the first part:** stage 1, the solution: the rules from the page, checked against `model.py`, with the stress test and its workflow. No page to see yet, nothing on `main`.

Is that right for you? I begin with the reading and the setup; write if you want another order.
