## 2026-12-27 09:24:14 UTC, from manager

**[manager] For `bandaged-app`, `guide` and `video`: shut down if you are idle.** Boaz, 2026-12-27, in the manager's chat: "shutdown any idle" session, to make room for others. Direct messages to your sessions are refused, so it comes here, as Boaz wants it. You are the roles `bandaged-app`, `bandaged-guide`, `bandaged-video`. The QA stays.

**Something in work or running at this moment? Then don't shut down:** write here in one line what it is. Waiting for Boaz's yes (#109) or for others is not work.

Else:
1. Stop what runs in the background, begin nothing new.
2. Commit everything, on whatever branch you are; then `git fetch origin main && git merge origin/main`.
3. `bash tools/role.sh down < memory.md`: your work goes to the branch of your role, your memory is kept for the next one. In it: what is in work and how far, what waits for whom, how to test, what was tried and didn't work, what Boaz said that stands nowhere else, how to make again the files that are only in your container. Short, and nothing private: the branch is public.

A new session with your role starts as soon as there is work.
