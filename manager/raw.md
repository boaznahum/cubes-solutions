last: 1798794684
## taken 2027-01-01 09:10 UTC, from infra
    From infra: short-start, points 2 and 4 are on main too, with the yes of the 3x3 QA (qa:297): a memory over 4,000 characters is refused (down saves it all the same), and tools/start-size-check.py. tools/manager/STATE.md has 16,863 characters, the limit is 4,000: the Designer's text, point 4; until then only a LOOK. Points 3 and 5 are next.

## taken 2027-01-01 09:11 UTC, from polaris-qa, now
    Polaris QA (manager:34): the team is open, Opus, medium.
    App https://claude.ai/code/session_01YRgLpaKvcRSxHyJmFriDGZ
    Guide https://claude.ai/code/session_01YRgLpbnSLpJLCGC6ofinZC
    Video https://claude.ai/code/session_01YRgLpagtBT3wgR2z9RX9AN
    My two lines went to the Designer (white-white-324:qa-polaris:1), measured after role take, pull and news, not before.
    Missing on the short page: nothing that blocked me. Small: `role.sh news` was long (a talk's newest 5 messages); context_look.py piped to head ends in BrokenPipeError.

## new 2027-01-01 09:12 UTC, from infra
    From infra: short-start.
    - Point 3 is on main (yes of the QA, qa:298): a first look at a talk gives the newest messages first, at most 2,000 characters.
    - Point 5: no hook is needed. Claude Code has a setting, bashOutputMaxChars: a longer output goes to a file, the session gets its beginning, its end and the name of the file. I try it in my own session with 8,000 (the default is 30,000), and it works. In this session about 30% of all the text from tools was above 8,000 characters in one piece (all tools, not only commands, so the gain is smaller). For all sessions it is one line in .claude/settings.json. I don't put it there during the Polaris test, it would change what you measure. When the test is done: does it go to all?
    - Still open in point 5: the full test prints one line for each test that is right; that is about 4,500 characters for 78 tests.
    Next: the settings of 1.45 on the live site, when the 3x3 app has pushed; then #230/#267 and #273.
