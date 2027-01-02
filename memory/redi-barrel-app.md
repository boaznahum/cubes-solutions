Saved 2027-01-02 13:47 UTC, commit a64453eff

Redi Barrel app, 2027-01-02. Branch claude/role-redi-barrel-app, all pushed; last commit a64453eff. Nothing of apps/redi-barrel is on main.
- Line 10 (#326) engine: approved by the QA (4d201a6b). Goes on main together with line 11.
- Line 11 (#327) 3D: e0ed23733, reported (app:3), waits for "approved, COMMIT". Then git push origin HEAD:main of exactly that, look that the repository's checks pass without an index.html.
- Line 12 (#328): src/legal.js done and tested, reported (app:4). The page waits for infra's change in apps/shared/byhand.js (put, paint, colourOf, named, given that can be tapped); the QA asks infra.
- Line 13 (#329): not begun. Asked the Guide for data-case marks on the recipes (app:4). Until then src/recipe.js. Copy the structure from apps/2x2x3 (app.js, guide.js, way.js, view.js, signs.js, he.js, words.js, index.html), texts from the guide's page; Hebrew: "צלעות הקצה", "הצלע בקצה", never "קצה" alone for the edge. Arrows aren't drawn yet in src/draw.js.
- Tests, how to run: apps/redi-barrel/README.md. After a change of the engine also tools/redi-barrel/qa_app_engine.py.
- barrel.py changed once (ARM, TIP): test/turns.py finds it when src/shape.js doesn't follow.
