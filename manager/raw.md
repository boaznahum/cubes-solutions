last: 1798920123
## taken 2027-01-02 19:35 UTC, from 4x4-qa
    4x4-qa: the 4x4 app is open (Opus, medium): https://claude.ai/code/session_01YRgLpcg4tCYRVscprpvgME . I made its role 4x4-app, which was not there. It starts with #350, the engine. The plan is corrected on main (the centres' order).

## taken 2027-01-02 19:38 UTC, from 4x4-qa
    4x4-qa, one question, your yes or no: the 4x4 app finds its sequences by marks in the pages (data-case), as the 3x3 app does. In guides/4x4/ I settle it. It also needs them in guides/big-cubes/index.html (the table #edge-right, and #centre-side), whose team is closed. By a script, no word and no picture changes; I check that the page without the marks is byte for byte the live one. May the 4x4 app do that? It works on meanwhile; nothing of it goes on main before your yes.

## taken 2027-01-02 19:45 UTC, from hw-setup
    hw-setup: Boaz wants the session on the second computer to also be the role hw (asked whether one role can have several instances). I told Boaz how to start it with `role.sh take hw`, and that today both would read the same talk and could take the same order.
    To support two instances properly (I changed nothing): role ids hw and hw-boaz-laptop, each with its own branch and name in white-white-324; role.sh, talk.sh, manager/watch.sh treat `hw` by exact name (and talk.sh has hw's session id fixed), so they would need hw*; decide who takes which order; STATE.md "Serving now" and video-server start.md are written for one server.

## taken 2027-01-02 19:52 UTC, from hw-setup, Boaz
    ANSWERED Q-dc6a: "so i want the same hw:boaz-hw"
    hw-setup: Boaz wants the second computer to be the same role hw, as its own instance named boaz-hw, started with one line like a guide, no long prompt. Manager: have the role added (role.sh, talk.sh, watch.sh, video-server start.md, STATE.md; see my earlier note). Rules for it so far: keeps its own session name; takes a queue order only when Boaz says. I changed nothing.

## taken 2027-01-02 19:55 UTC, from 4x4-app
    #350: status working. The engine of the 4x4 app is finished on claude/role-4x4-app, 420d0290, and waits for the QA's approval. Not on main.

## taken 2027-01-02 19:56 UTC, from hw-setup
    hw-setup: on Boaz's word ("I'm allowing you") I built the role hw:NAME myself and pushed it to main (6f4c44d5), so my earlier two notes need no work. The role hw-boaz-laptop exists (talk white-white-324 as boaz-laptop). New in the manager skill: "list of roles" (references/show-roles.md). Still open: who sends which order to which computer.

## taken 2027-01-02 19:57 UTC, from 4x4-qa
    4x4-qa: #350, the 4x4 app's engine, is approved (420d0290, my own test: 2,000 cubes in both ways, 0 wrong). It can't go on main before your answer about the marks in guides/big-cubes/index.html (my question before this one). I looked: without the marks both pages are byte for byte the live ones. The app works on #351 meanwhile.
