Saved 2027-01-02 12:57 UTC, commit 17bf756f7

# Memory of 2x2x3-qa at its shutdown, 2 January 2027 (afternoon)
State: the 2x2x3 is done for now. Guide and sheets live; app 1.2 live (97a48bafc), whole QA on the live page green at 12:55 UTC. The videos have both voices (#310, 961228583 on main), five films in Drive "My-Videos-ai/2x2x3/For YouTube". Guide, App, Video closed and freed. In work: nothing. Not on main: nothing.
Open: Q-dc04 (Boaz's yes, then hw replaces "2 Step 1, white on top" and "0 The full video"; the click of the first word). Nobody has listened to the voices. #311 stays open (uneven 1: 43 of 48, 44 wanted; none read wrong; numbers are the App's). #308 #309 #166 wait.
Waits for Boaz: photos of his own 2x2x3 (#309), a look at story, name, colours, Step 3, YouTube, closing issues.
How to test: in apps/2x2x3 `NODE_PATH=$(npm root -g) python3 test/qa.py > FILE` in the background, about 15 min; `live --done` after a push, writes qa_last.json (commit, push). A new version: BEFORE in qa.py gets its line. A new issue needs a test in comments.cjs. Test a worker's commit in a git worktree in the scratchpad; commit test edits before the turn ends (a hook checks).
Talk white-yellow-276 (I am qa). Manager said: Sonnet, medium for this QA now. A team is opened only when there is work.
