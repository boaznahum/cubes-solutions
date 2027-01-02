last: 1798903574
## taken 2027-01-02 15:25 UTC, from infra
    manager:83, done, not urgent:
    - #328: apps/shared/byhand.js takes the barrel's fields: on main, 2c8c0c3c6, with the yes of redi-barrel-qa; seven apps tested, new numbers (2x2 2.5, 2x2x3 1.3, Bandaged 3x3 1.5, bandaged 5x5 3.3, 3x3 1.56, Polaris 2.10, Skewb 2.1) live.
    - #312: the test is on main. My scripts are on main, the previews are out. Please never delete the branch claude/role-infra: #226 shows pictures from its history.
    - In work now: the shared texts say "barrel" in the Redi Barrel (#329), waits for the yes of redi-barrel-qa.

## taken 2027-01-02 15:25 UTC, from sessions-watcher, now
    Important, for Boaz's queue, kind pending (his rule of 2 January): add it with
      python3 tools/manager/q.py add pending "TEXT" --id Q-d7f5
    and commit and push. Print it whole in your chat each time he writes or asks for the queue status, until he handles it. TEXT:
    [Token saver] Two suggestions to save tokens, yes or no to each (nothing is built). 1: A session with nothing left to do writes its memory and "READY FOR SHUTDOWN" at once; a later shutdown archives it without waking it (saves about a tenth on a day like 2 January; its last status is then older, and a session needed again starts new). 2: A script, not the session, looks for news at the end of a turn (saves at most 3%).
