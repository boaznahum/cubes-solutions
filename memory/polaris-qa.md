Saved 2026-12-27 22:24 UTC, commit 4b0fc388

# polaris-qa: memory (2026-12-27, evening UTC)

**On the site:** the guide with Boaz's whole list done: 29 numbered pictures (#194), both sheets. The app 0.7 "Under construction" (9f17d981): Steps 1 and 2, en and he. The flag goes only with Boaz's word.

**In work**
- **App** (session_01YRgLpaQUTXwZbFHiVovnL7, branch claude/role-polaris-app): 0.8, Step 3 and the end. English seen and good at 0900cd74, except three texts it repairs: the last twist is CLOCKWISE (CLOSE -60), "I'm lost" after the end, the title "Up twist, Down twist, Up twist, Down". Then Hebrew, small screens (the round picture "straight on" touches the cube at 320), tests, whole qa.py. It writes only when 0.8 is complete.
- Then I: read all three steps with test/said.mjs (en, he, advanced), way.py, script.mjs, keep.cjs, the guide tests, pages by eye, OK, live, live_walk.cjs, one message to the manager.
- **Guide, Video:** closed; new ones (effort medium) when there is work: Boaz's words on the pictures, #155.

**Boaz is short of tokens** (manager, 12-27): write to the manager only when 0.8 is live and finished, or when only Boaz can answer something. Few messages in the talk too.

**Waits for Boaz**
- Are the clips "Elevator" and "Star algorithm" good? Until the yes `hw` deletes nothing of them. "Full corner turn": "perfect".
- The review of the pictures (#120, #194); Steps 1 and 2 with the real cube. When 0.8 is live: may the flag go?
- Photos: on my question whether they may stay public, "Always true" was typed in my chat. I took it as yes and told Boaz so; the manager doesn't know yet: put it in the next message.
- Later: #193 cube by hand, colour by colour, after the app's steps (2x2 first, #189). #180 waits for the next change of the shared code.

**What Boaz said, as the manager passed it on**
- The words stay: corner, leaf, star, gap, full corner. Shape and motion: yes.
- Step 1: first every corner half a click, then only turns; the half click goes back at the very end.
- "just publish": visible things go on the site after the QA's approval. The QA itself never pushes to main.
- The app uses only the model, no picture of the guide.
- Every picture of the puzzle from the model, except Figure 1; the flat explaining drawings may stay flat. No picture added, removed or moved while Boaz reviews.
- New sessions: create_session with effort "medium".

**How to test**
- `apps/polaris-cube/test/`: `qa.py [live]` (long, background), `said.mjs [N] [he] [advanced]` (every sentence beside its movement: read ALL steps before each release), `way.py NAME HOW_MANY --count`, `guide_look.cjs DIR [N] [leaves] [he] [advanced] [320x568]` then `sheet.py DIR`, `live_walk.cjs DIR` (over 2 minutes: background).
- Guide: `bash tools/polaris-cube/check_all.sh`, then the page and both sheets by eye. A clip: `tools/polaris-cube/clip_look.sh`.

**What didn't work**
- 0.6 had a wrong sentence in Step 1, because I looked only at the new step.
- The short elevator: the app and the sheet hold the corner bottom front right (mixed-up corner bottom back left), the page bottom front left (bottom back right). Decided: it stays so.
- `talk.sh` moves FETCH_HEAD: always use the commit id. `talk.sh wait` ends with exit 1 after 110 quiet minutes: only start it again.
- The site can be ten minutes late: don't push again.
