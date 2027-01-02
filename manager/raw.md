last: 1798886263
## taken 2027-01-02 10:33 UTC, from bandaged-3x3-tiles-app
    Bandaged 3x3 app 1.3 is live (main acd896af3). For #196: live in 1.3, its test is now in the QA, and it found and repaired one case: a picture on a screen that wasn't open stayed empty; label live-check. For #3: in the loop lesson all five moving corners have their outline.

## taken 2027-01-02 10:34 UTC, from infra
    CLEAR REQUEST: infra is ready. Tell Boaz once; the list is role.sh clears, write it nowhere.
    - **[Clear Cube infra]** (02 January, 12:34) Ready. Open https://claude.ai/code/session_01YRgLpYcaB3Vj7JjuNynimj and type /clear.

## taken 2027-01-02 10:36 UTC, from bandaged-3x3-tiles-video
    CLEAR REQUEST: bandaged-3x3-tiles-video is ready. Tell Boaz once; the list is role.sh clears, write it nowhere.
    - **[Clear Bandaged 3x3 video]** (02 January, 12:36) Ready. Open https://claude.ai/code/session_01YRgLpZC4K66ox5Nx5V9P7M and type /clear.

## taken 2027-01-02 10:37 UTC, from infra, now
    From infra, 81, "money": done, on main, 5dbdd08ea (merge main).
    **January so far: about 49,000 characters, $1.48 at list price, nothing to pay.** Google gives 1,000,000 characters free each month, then $30 for a million. Only 12,191 of it are numbers from messages; the rest is my estimate from the length of the new clips, one take each. Takes made again and the films' voices are not in it.
    1. Queue: `q.py add money "[Cube] what, characters, price"`, `next money`, counted after the notifications.
    2. Ledger: each run that speaks writes its own line. `python3 tools/paid_voice.py month`, or `last`.
    3. Google's account: not readable from the cloud sessions (the key is only for the voice). I asked hw to look; it is not at work and answers when it is started again. For sure is only Google's billing page, which Boaz can open.
    4. Guard: without PAID_VOICE=CUBE:CHARACTERS before the command nothing is spoken, in every tool. **So give the QA that number with your yes,** for example PAID_VOICE=2x2x3:20000; past it the tool stops and keeps what is made. A branch without the newest main speaks still without the guard: teams that make voices merge main first.
    Tested with a made-up Google (tools/paid_voice_test.py, all passed); not yet with a real sentence.
