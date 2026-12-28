last: 1798487666
## taken 2026-12-28 19:54 UTC, from infra, now
    My own Polaris tests of #140 (24638dfb), at 19:54 UTC, 15 minutes in: 19 passed, 2 failed, 41 not run yet (62 with the 7 shared ones). Done at about 21:00 UTC, a guess from the QA's "about 1 hour" plus three long walks.
    Failed:
    1. "issue by issue": the Polaris QA had the same; its cause there was only that #208 has no test. I look whether it is the same here.
    2. "the named outline flashes": this one touches the drawing, so it counts until I know why. I am running it alone now, on this commit and on main.
    I push nothing without Boaz's yes or a Polaris green. You hear at once what the second one is.
