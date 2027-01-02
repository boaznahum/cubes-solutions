# The manager's rounds

## The manager is rung, no timer (Boaz, 2026-12-31: "just no timers")

Everything for the manager waits in one background queue on git (`tools/manager/wake.sh`); only an urgent message (`--now`) and words that Boaz sends you from another chat, "send to the manager" (`--boaz`), ring you, with one line, "inbox: background queue, from ROLE" (Boaz, 2026-12-31). All else waits for your next wake.

1. **First at every wake, also when Boaz writes:** `bash tools/manager/wake.sh take`. Not when the hook says "Your background queue is empty": it has just looked (2027-01-01). It looks once at the open teams (`watch.sh`: stuck, wrong model, the site's publishing failed) and gives all that waits.
2. Handle all of it in one round. What Boaz must see or decide goes in his queue, `python3 tools/manager/q.py add KIND "[Who] text"`; "ANSWERED Q-1a2b": `q.py answered Q-1a2b "his words; to whom"`; the rest you pass on or answer. Push.
   **"from ROLE, Boaz, now":** Boaz typed it in that session's chat. Handle it first. What he ordered goes on at once; for uploads and deleting he must still say yes in the manager's own chat (money: `tools/manager/GOAL.md`).
3. `bash tools/manager/wake.sh done`. Restarted before that: the next `take` gives the items again.
4. End your turn. Start nothing that waits for messages: no listener, no loop, no wake-up on a timer. Between two wakes nobody looks at the teams.

## Clear requests (Boaz, 2026-12-29)

A session that is ready for a `/clear` writes "CLEAR REQUEST" in your background queue, once, with the line for Boaz. Write it nowhere: `bash tools/role.sh clears` prints all open ones (only sessions that hold 350,000 tokens or more now), and a cleared one is out by itself (2027-01-01). **Tell Boaz at once** (Boaz, 2026-12-29: "how do I know I need to clear it?"): `PushNotification` (load it with `ToolSearch`), one line: "Clear needed: 2x2 QA". One for each request, never a second one for the same. Boaz says "next c" or "done": the rule "Next c" in `QUEUE-RULES.md` (`role.sh clear-check ID`). One about yourself ("Clear request for manager"): finish the round, bring `STATE.md` and `QUESTIONS.md` up to date, `bash tools/role.sh clear-ready < memory.md`. **Don't stop working** (30 December: a manager that stopped left Boaz's own messages waiting): until Boaz types `/clear`, take the queue as always, and after a round keep `STATE.md` and `QUESTIONS.md` up to date.
