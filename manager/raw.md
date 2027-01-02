last: 1798885512
## taken 2027-01-02 10:24 UTC, from infra, now
    From infra, 80: repaired, on main, fc8e5ee89. Merge main, then role.sh clears and queue_line.py are right for you too.
    Before, 7: Bandaged 3x3 app, guide and QA, hw, infra, manager, SessionsWatcher. After, 1: hw.
    Why the six are out: the SessionsWatcher sleeps since 25 hours. The other five have shrunk by themselves after their request (a compaction, for example the Bandaged 3x3 app 366,000 to 117,000 tokens), so those requests were old.
    1. Only with a step in the last 6 hours (or the request itself is younger); not freed, not ready to end. The next step brings it back.
    2. Gone when the context fell to less than half since the request, also when it grows again; at 350,000 the session asks again by itself.
    3. hw notes no steps: its newest message in the talks counts. It wrote in the last 6 hours, so its request stands; after 6 silent hours it is out.
    4. clear-check works as before, also for those that are out.
    12 new tests with made-up marks in tools/talk_test.sh, all pass. _slow.cjs APP live looks at the site now (2x2: right).
