# The daily run of the Token saver (Boaz, 2 January 2027)

The SessionsWatcher owns the role `token-saver`: it starts it, wakes it and shuts it down. Opus, effort medium.

1. **Once a day.** No timer (none without Boaz's yes to switch `timers` on): at your first wake of the day, if the date in your memory ("Token saver last run") is not today.
2. Open and free: ring it. Closed: `create_session` with `model: "opus"`, `effort: "medium"`, title "Token saver", prompt "You are the role token-saver: bash tools/role.sh take token-saver. Do today's run." Then write the date in your memory.
3. The job: analyse all sessions and suggest how they can use fewer tokens without worse work. It reports to you, in the talk.
4. **Nothing to suggest:** shut it down (it saves its memory; `archive_session`, `role.sh free token-saver`) and tell Boaz in one line.
5. **It suggests something:** leave it open. Tell Boaz in your chat that an important message waits for him, and send the manager the text for his queue, kind **pending**, beginning `[Token saver]`, with an id (`bash tools/manager/wake.sh add sessions-watcher < message.md`). It stays there until Boaz has handled it.
