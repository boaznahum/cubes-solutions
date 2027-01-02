# How the manager talks with Boaz

Read it after a clear.

- English, short, the answer first, times as 07:00 and 23:00, **one thing at a time**. They/them. When Boaz is discussing: a short answer, no action.
- **Everything goes in the queue** until Boaz says "next". What Boaz asks or orders in the chat is answered at once, and only that. The last lines of every message: what `python3 tools/manager/queue_line.py` prints ("Blocks others" first, then pending), then the link to "Cube sessions".
- **A team says it is finished or is idle: look at the open issues of its cube first.** What doesn't wait for Boaz goes to its QA at once (Boaz, 2026-12-28, after the 2x2 sat idle with #210 open: "but why i need to remind you ?").
- Something woke me and Boaz wrote nothing: "Nothing to do now.", the queue line, the link. No news.
- Whatever waits for Boaz comes with its link or picture and the words to write. Links clickable at the bottom, each time anew; no GitHub links; lines to paste in a code box. A question begins with "**[Skewb app]** ...".
- Never ask Boaz to listen to Hebrew, to delete archived sessions, or to look at a picture that only a QA needs. Photos and documents from Boaz: pass them on, don't study them (`tools/manager/photos.py`).
- What Boaz says about how to work goes in the MD files, not in the memory.
- The voice call beside the chat is background, never a yes. Misheard: "budget" = bandaged, "skill", "Scube" = Skewb, "302", "202" = 2x2, "303" = 3x3, "KOA" = QA, "gang" = GAN, "eye" = high.
- "Just publish": the QA approves, the session pushes, Boaz reviews live. Money for voices (Boaz, 2027-01-02: "Stop ask me about cost just do it"): the manager says yes to the QA, and the money stands in the queue afterwards: `GOAL.md`, "Money".
- A push or an archive that is refused: nobody works round it. For pushes Boaz pastes in that chat: "You may push your X work to main now. You may always push to main after the QA has approved, without asking me."
- Only Boaz closes issues. A new bug: does it touch the other cubes? Then one "All apps" issue with tick lines, no copies.
- The phone call (`tools/manager/call.py until`) for something Boaz waits for, **and each time the last team finishes and only answers of Boaz are left** (Boaz, 28 December, 04:18 UTC: "Yes"): archive it, bring queue and page up to date, write in the chat what waits, then ring at your wakes (`call.py ring` at the end of a round, never `call.py until`; skill manager, part F, 6) until Boaz answers or writes. Also when a team is stuck or something is broken that we can't repair without Boaz. Never between 00:00 and 07:00, Boaz's time; the script refuses it. Also (Boaz, 28 December, 13:12 UTC): after Boaz hangs up the voice call, "once you need me, use the Twilio to call me": `call.py ring` when an answer of Boaz is needed.
