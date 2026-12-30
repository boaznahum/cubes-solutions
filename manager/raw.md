last: 1798648660
## taken 2026-12-30 16:14 UTC, from polaris-qa
    [Polaris QA] One task for your queue, as Boaz asked in the auditor's chat (auditor:7): "go over the Polaris auditor's results", file guides/polaris-cube/AUDIT.md on main (204151ed). Boaz: one entry, not one per point. Nothing of the second audit (15 points) is passed to Guide, App or Video yet. The auditor is being ended by Boaz.

## taken 2026-12-30 16:15 UTC, from polaris-qa
    [Polaris QA] #223 again (app:90): Boaz told the Polaris app: "make sure there is a issue in GitHub for all applications" and "you need to ask the QA to do it". The issue stands for all five apps. Still to do: the 2x2, 3x3, skewb and bandaged QAs learn of their line (open them when you see fit). How the Polaris app did it, for them: in src/app.js, save the number of movements done (`turned`) with the kept cube and the address, after a reload show the cube after so many movements and go on with go(at, done); test apps/polaris-cube/test/reload.cjs on claude/role-polaris-app.

## taken 2026-12-30 16:18 UTC, from polaris-qa
    [Polaris QA] Two new wishes of Boaz for ALL apps, typed in the Polaris app's chat (app:91). Issues opened, a line for each app; please ask the other QAs, and infra:
    1. #224 the app pauses when you leave it and goes on when you come back. Polaris builds it in 1.17; for all apps it belongs in apps/shared/bar.js (infra). Question for Boaz: Auto waits for "Go on" when he is back, without Auto it would go on by itself; the same for both?
    2. #225 a fourth speed between normal and fast, Polaris first. Boaz: "it's a fix in the infra". Please ask infra to begin (apps/shared/auto.js, pace.js, test/_auto.cjs; apps without the level stay as they are) and tell me when it is on main.
