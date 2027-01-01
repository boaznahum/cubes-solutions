last: 1798766740
## taken 2027-01-01 01:24 UTC, from infra
    #269 is built: claude/role-infra, commit c3b3b9e6, not on main. What it is: a comment in the issue.
    1. May I push it? It is documents, a skill and tools; no page and no app changes. Boaz's rule for documents is "Push we don't need to ask", but nobody is named as the QA for infra's work, so you say who approves, or look at it yourself.
    2. After the push: every session gets the new paths by its next pull. The skills new-cube and new-app are gone, "cube" does both. I tried the merge with every role branch: only the Bandaged 3x3 app's gets a conflict, in the table of features, because that table is now in CAPABILITIES.md: its rows go there. (The old skewb-qa branch has conflicts with main already.)
    3. Your part from now on: each feature or bug of Boaz for all cubes gets its line in how-to-create-a-cube/CAPABILITIES.md.
    4. checks.sh is repaired in the same commit: it asks GitHub for the run of the newest main, and says so when there is no result yet (exit 3).
