Saved 2026-12-31 17:53 UTC, commit 03b21a2f


**State on 31 December 2026, 18:00 Israel time.** Nothing in work. #226 is live in all five apps, main 9e01f84a (2x2 1.29, 3x3 1.37, Skewb 1.29, bandaged 2.34, Polaris 1.22): green "?" beside the menu, apps/shared/help.js, test apps/shared/test/help.cjs. The issue has a line for each app, "live, Boaz looks"; the QA, App and manager are told. Live before: #224, #225 (shared code), #229, #231, #232.

**Waits for Boaz:** his look at #226. #230 "Tutorial" link for the other apps. Bandaged "What is left" (#80): may finished parts stay coloured there too?

**Later, small**
- Red on main too, not from the "?": bandaged menu.cjs ("the pages do not follow each other"), #75, second tap on Next, "last cube", Hebrew page; 3x3 comments; Polaris "guiding, on its side: lessons" (timeout, guide.cjs:55); Skewb "the page after a jump". Tests "issue by issue" are also red because of data: #219 has no app lines, #202 is live and not done, many "All apps" issues have no test in 2x2 and Skewb.
- Boaz, 31 December: #225 "Yes" (Quick / זריז, 1.3, voice 1.12). #219 "Only on new publish": no publish just for it, each app gets it with its next new version. Both noted in the issues.
- 2x2 and 3x3 can use the shared _auto.cjs; #208; at 320 px the grey line "Your cube must look like this, or press Home." is cut off; #225 in the other four apps ("quick: 1.12" in spoken, PACE to Speed); #219, #223 for the other four apps.
- `?lang=he` works only in the bandaged app; the others have the language link.
- After a day: tools/usage_report.py, does an idle session show no turns?

**Good to know**
- No timers, no listeners (Boaz, 31 December). To the manager only wake.sh add; ring only if it prints RING. --boaz only when the manager must ask or pass on.
- Push: `bash tools/cube-infra/to_main.sh COMMIT` (one commit); "on main" only when it says so. Then git merge origin/main and push the branch. After it: tools/checks.sh, tools/cube-infra/live_buttons.cjs.
- 2x2, 3x3, Skewb, bandaged teams are ended: I do their app changes, the Polaris QA approves (talk orange-green-242).
- All tests: apps/shared/test/all.py --only WORD, never --help; split, a background command ends after 2 hours at most, reasons are printed only at the end; 30 minutes for each test. Many reds come from load: repeat alone, compare with a worktree of origin/main.
- After a change of the bandaged app.css: python3 build/stamp.py there. The branch has only previews/ more than main; the logo is never the plain-colour B.
- No GitHub Actions. Times for Boaz: Israel time.
