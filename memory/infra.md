Saved 2026-12-31 07:56 UTC, commit 281f2ac8

**State on 31 December 2026, morning (Israel time).** Live and checked: #224, #225 (shared code), #229, #231, #232 (2x2 1.28, 3x3 1.36, Skewb 1.28, bandaged 2.33; Polaris 1.18, its 1.19 is on its branch). Check of finished parts: apps/shared/test/_kept.mjs APP.

**No timers (Boaz, 31 December: "zero usage on idle"): on main, 3743235a, with his yes in my chat. I told and rang the Polaris QA, App, Video and the SessionsWatcher ("You can tell all"); all four rings were delivered, the QA answers in orange-green-242 as a test.** No listener: talk.sh send prints whom to ring (send_message, one line), role.sh news reads, role.sh step (in pull-main.sh) notes the last step and says when the context is full, role.sh silent names who has a message unread. Test: tools/talk_test.sh. Never start a listener.
**NEXT, first after the clear:** (1) the manager still has wake.sh wait (55 minutes). The SessionsWatcher reports (blue-yellow-188:watcher:5) that Boaz said yes to it there: direct rings for --now and --boaz only, no timer. That is his answer passed on, and it opens a block that he set ("Block them", no_direct.py), so I asked him to say yes in my chat too: build and test on my branch, publish after that yes. Tell him what becomes of watch.sh, the phone ring and the period. After it: wake.sh add prints the ring for these two, no_direct.py lets only them through, wake.sh wait and the timed watch.sh go, one look of watch.sh at each wake. (2) hw: direct messages to it are blocked, it keeps talk.sh wait; idea: a hidden script on the home computer, outside Claude, that starts a turn only when a message is there; hw must build it. (3) done: the QA answered and rang me. (4) After a day: tools/usage_report.py, does an idle session show no turns?
Auto mode had blocked the push and the message to the sessions before his yes ("Undermining Oversight").

**Waits for Boaz:** #226 the help: in the menu (my advice) or a small "?"; plan: a fold-out line "How to use the app" in apps/shared/menu.js, both languages, an app can pass its own part. #225: the word "Quick"/"זריז", 1.3 and with the voice 1.12. #230 "Tutorial" link for the other apps. Bandaged "What is left" (#80): may finished parts stay coloured there too?
**Waits for the Polaris App:** 1.19. With view D its test/corner_look.cjs must show again that Auto and the speed cover nothing.

**Later, small:** 2x2 and 3x3 can use the shared _auto.cjs; #208; bandaged tests red before Auto too (#75, #87, second_tap.cjs, Hebrew page, "the last cube"); at 320 px the grey line "Your cube must look like this, or press Home." is cut off; #225 in the other four apps after the Polaris ("quick: 1.12" in spoken, PACE to Speed).

**Good to know**
- Push: `bash tools/cube-infra/to_main.sh COMMIT`; "on main" only when it says so. Then git merge origin/main and push the branch.
- 2x2, 3x3, Skewb, bandaged teams are ended: I do their app changes, the Polaris QA approves (talk orange-green-242).
- Heavy tests: at most two at a time, in the background (some_tests.sh). scratch-scripts-check.py waits for stdin: give it < /dev/null. The branch has only previews/ and three logo_*.cjs more than main; the logo is never the plain-colour B.
- No GitHub Actions. Times for Boaz: Israel time. To the manager only with wake.sh. Never `all.py --help`.
