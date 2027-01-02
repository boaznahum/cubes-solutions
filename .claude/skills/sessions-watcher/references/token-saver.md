# The daily run of the Token saver (Boaz, 2 January 2027)

The SessionsWatcher owns the role `token-saver`: it starts it, wakes it and shuts it down. Opus, effort medium.

1. **Once a day, every day: part of your role** (Boaz, 2 January 2027, in the Token saver's chat: "the session watcher will wake you every once a day to monitor the system and to see if something else can be done"). You sleep too, so one scheduled task of yours, daily at about 18:40 Israel time, wakes you for it: `extras.py on timers`, create it once (look first if it is there), `extras.py off`. This one is Boaz's yes; no other timer. Awake anyway, and the date in your memory ("Token saver last run") is not today: do it then, and the scheduled task finds it done.
2. Open and free: ring it. Closed: `create_session` with `model: "opus"`, `effort: "medium"`, title "Token saver", prompt "You are the role token-saver: bash tools/role.sh take token-saver. Do today's run." Then write the date in your memory.
3. The job: analyse all sessions and suggest how they can use fewer tokens without worse work. It reports to you, in the talk.
4. **Nothing found:** it says its goodbye (`role.sh done`), stays open and sleeps until the next day. Tell Boaz in one line. (Before: it was shut down; Boaz, 2 January: "now you are going to sleep".)
5. **It suggests something:** leave it open. Tell Boaz in your chat that an important message waits for him, and send the manager the text for his queue, kind **pending**, beginning `[Token saver]`, with an id (`bash tools/manager/wake.sh add sessions-watcher < message.md`). It stays there until Boaz has handled it.
6. **It found something that must be done: it isn't finished until that is done** (Boaz, 2 January: "it keep you awake till it's done"). You don't close it and it says no goodbye, until it is built, tested and on `main`, or Boaz said no. It waits for Boaz's answer: it stays open, without a timer. At each daily run ask it first what is still open from the days before.
