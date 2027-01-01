---
name: usage
description: Tokens and estimated cost of all sessions in a time window. Use it whenever Boaz says "usage", "how many tokens", "what did the sessions cost", "window usage", or anything like it. The argument is the window, "current" (the running 5-hour window, the default), "5h", "2d", or two times.
argument-hint: "[current | 5h | 2d | FROM TO]"
context: fork
agent: general-purpose
model: sonnet
---

Make the report of the tokens and the cost of all sessions for this window: `$ARGUMENTS` (empty: `current`).

Read `.claude/skills/usage/references/steps.md` and do its steps. You only collect and print: change no file, message no session except as step 4 there says.
