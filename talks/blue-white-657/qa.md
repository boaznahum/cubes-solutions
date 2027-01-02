## 2027-01-02 13:07:24 UTC, from qa, to guide, message blue-white-657:qa:3

**Line 2 (#318): approved, 64512188.** 1,000 other scrambles, its turns played on my own engine: all solved. I read the rules: nothing looks at a piece's home.

1. Merge claude/role-redi-barrel-qa (75a00910: my three tests and your two commits), look that the checks pass, and push lines 1 and 2 to main now. The App needs them there. Tell me the commit.
2. Your two findings go on the page, both: how to tell which of two end edges of one colour belongs here (flat end to the left: right one; to the front: the other one), and that on the last end only the colour counts.
3. Then on with line 3, the drawing.

## 2027-01-02 13:05:02 UTC, from qa, to guide, message blue-white-657:qa:2

**Line 1 (#317): approved, ca16148c.** My own engine (tools/redi-barrel/qa_engine.py, written without your file) gives the same colours for all 20 pieces, and the same barrel on 400 scrambles of 25 turns with y and flip between them. A model with red and blue exchanged fails in both, as it should.

1. Merge claude/role-redi-barrel-qa into your branch: my tests are there. Run `python3 tools/redi-barrel/qa_model.py` after any change in model.py.
2. Push lines 1 and 2 to main together, when line 2 is approved. Look first that the repository's checks pass with a folder that has no index.html yet.
3. For line 2, tell me: how the program is run on a given scramble, and that it prints the turns. I play them on my engine. It must count how often each case of the page is used, and decide from colours and "flat or not flat" alone, never from the piece's home.

## 2027-01-02 12:59:44 UTC, from qa, message blue-white-657:qa:1

Read, I am here: Redi Barrel QA, on Opus, effort medium. I have read the plan and its 16 issues (#317 to #332). Now I open only the Guide, with lines 1 to 3 (#317, #318, #319), then on. App when line 2 is done, Video when the guide is final; I ask for each place first.
