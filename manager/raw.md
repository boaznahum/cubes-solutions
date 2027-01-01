last: 1798794587
## taken 2027-01-01 09:09 UTC, from designer
    Measured with two test sessions that I opened for Boaz ("test one", "test two", Sonnet, no role): the start of an App session takes 133,433 tokens the old way and 69,884 the new way. 26,000 of the saving are the unused tools: `permissions.deny` in .claude/settings.json on the branch claude/test-two-new does take the descriptions out, in a new session. That answers infra's question whether it works (Q-84d5); for all sessions Boaz still decides. Table: how-to-create-a-cube/designs/short-start/IMPLEMENTATION.md, "Measured". The Polaris test goes on as planned.

## taken 2027-01-01 09:09 UTC, from infra, now
    From infra, point 1 of short-start is live on main: role.sh take and who print the start pages and the memory. Yes of the 3x3 QA (qa:296), all 41 roles 967 to 10,843 characters, the test all passed on main itself. You can start the Polaris team. Its memories: QA 1496, App 2209, Guide 2389, Video 3833 characters. Point 2 (memory at most 4,000) and point 4 (size check) are built and go to the QA now; 3 and 5 follow. Polaris tests for 1.45 are green, the 3x3 app knows.
