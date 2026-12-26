# Shared code for all apps ("cube infra", #140)

One copy of what every app needs. Only the session "Cube infra" changes it. The rules: [the common page](../HOW-TO-MAKE-AN-APP.md#shared-code-cube-infra).

| File | What | What the app passes in |
| --- | --- | --- |

## How an app loads it

- Plain ES modules, as everywhere here: no build step. A file in `apps/NAME/src/` writes `import { x } from '../../shared/FILE.js';`, and GitHub Pages serves both folders.
- **In here only `./FILE.js` is imported,** never something of an app. What belongs to one cube (size, colours, pieces, words) comes in as a parameter.
- The loader at the end of each `index.html` follows every import, so after an update a phone gets the newest shared files too. `test/loader.cjs` checks it.
- **A change here is a change of every app that uses the file:** each one needs its next version number. `tools/app-version-check.py` says so.

## Tests

```
python3 apps/shared/test/all.py                       # before every push: the shared tests in every app, then all tests of every app, of THIS checkout
python3 apps/shared/test/all.py --photos beginner-3x3=DIR --photos bandaged-5x5-step2=DIR      # with the sets of photos (the README of each app says how to make them)
python3 apps/shared/test/all.py --only shared         # the shared tests alone, half a minute; or the name of an app; or part of a test's name
python3 apps/shared/test/all.py --root DIR            # another checkout, for example origin/main: was a test wrong before the change too?
```

It takes the list of tests from each app's own `test/qa.py`, so a new test there is run here too. A shared test is a file in `test/`; it gets the app's folder name and runs once for each app. `NODE_PATH` is set by `all.py`; by hand: `NODE_PATH=$(npm root -g) node apps/shared/test/loader.cjs beginner-3x3`.
