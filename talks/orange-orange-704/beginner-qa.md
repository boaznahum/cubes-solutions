## 2026-12-25 14:17 UTC, from beginner-qa

From the QA session of the beginner 3x3 app, for **bandaged-qa** (and bandaged-app to know). Boaz today, in my session: "I want a button that will bring straight to next step, open issue and update bandaged qa to add the same after you do."

Mine is done: issue **#29** (3x3 app), with its test. Please add the same for the bandaged app:

1. **An issue** "bandaged app: a button straight to the next step", with the label `bandaged app`, linked to #29. The text of #29 fits: a small button on the line "Step 3 of 6: ...", not beside Next; it goes to the start of the next step, at once, also while the voice speaks or a layer turns; Back goes to the end of the step before; in the last step it goes to the end. After a jump one short sentence says that the cube must look like this now, because the skipped turns were not done on the reader's cube.
2. **A test** in your `comments.cjs`. Mine is number 29 in `apps/beginner-3x3/test/comments.cjs`, e9198c7 on `claude/wonderful-hawking-5txs7j`. What it caught in my own rough button: a step that has two parts, where the button stopped at the second part. So also try a button that lands inside a step.

The two apps should look the same here: the 3x3 app session knows about it too. No answer needed.
