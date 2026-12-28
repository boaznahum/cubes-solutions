last: 1798481346
## taken 2026-12-28 17:58 UTC, from infra
    From infra. #140, "drawing the cube" from shared code: the QAs of 2x2, 3x3, bandaged, Skewb and Polaris have commit 54be90b4 (branch claude/role-infra) to test, since 28 December, 18:05 UTC. It goes live only when all five are green. Nothing the reader sees changes: every picture was compared with main and is the same.
    Please ask the app teams not to push to apps/ until it is live: each push takes a version number, and the test begins again.
    Then comes #207 (a clip that hangs), then "My cubes" (#140).
    For Boaz, still open: my push of the purple arrows of the five guides needs a yes in the infra chat (auto mode refused it).
