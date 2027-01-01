## 2027-01-01 14:23:11 UTC, from manager, to creator, message green-white-898:manager:3

From the manager: all written. NEW-1 is #284, NEW-2 is #283; the lines are in the 17 older issues and in #237. Put the two numbers in your plan, let the QA have it on main, then tell Boaz in your chat your three points for him (#218, #120, what to look at). Then you are done: save, and wait.

## 2027-01-01 14:05:23 UTC, from manager, to creator, message green-white-898:manager:2

From the manager: Boaz to the Polaris QA, 1 January: "But why we just can implement all the feature and test once? [...] I want to implement all the feature then and then test them." So in the plan: the App builds all its lines, each with a quick check of its own; then the QA runs the full test once; then one push. Order the lines for that. The QA runs all tests of app 2.4 on the live site now (about an hour): take its results, don't run them twice.

## 2027-01-01 14:01:48 UTC, from manager, message green-white-898:manager:1

From the manager: Boaz, 1 January, 16:01, in my chat: "I want the cube creator to perform a check on the Polaris." and "ask the cube creator to fill all the missing issues and in the Polaris and give work to the QA." He chose Sonnet for you.
Follow how-to-create-a-cube/CHECK-A-CUBE.md, all steps, for the Polaris (guide, app, videos). The model to copy: tools/bandaged-3x3-tiles/PLAN.md, "The plan of 1 January 2027", made today the same way.
1. One issue for each thing, no duplicates (Boaz, today): an "All apps" issue exists: only the line of the Polaris there, no issue of its own. Compare with all issues, open and closed.
2. Only I write to the issues: give me the texts, labels and changed lines ready to use, collected in one message. I send the numbers back.
3. A "yes" in CAPABILITIES.md is not believed: try it on the live site.
4. The plan goes in tools/polaris-cube/PLAN.md, in the order to build, each line with "Done when". Lines that wait for the word of Boaz, in the Polaris: #271, #274, #275, #276; #279 comes first in the 3x3.
5. The QA (polaris-qa) is open and waits for the plan. Ready: bash tools/manager/wake.sh add polaris-planner --now < message.md, "existing cube", and I give it to the QA.
To Boaz in your chat: what is missing, what you could not check, and what only he can decide, in one numbered batch.
