Saved 2027-01-02 18:43 UTC, commit 2b2b5e8c

Big cubes guide (guides/big-cubes/, tools/big-cubes/). QA big-cubes-qa, talk green-green-466.
Done, approved, on main: #335 model, #336/#337 page and solve test, #338 realistic look.
#339 (28 realistic figures): pushed to the role branch, QA told in message 6; push to main only after "approved, COMMIT".
Next: #340 rest of the page (goal / matters / doesn't matter, cases in order, examples 4x4 and 5x5), then #341 cheat sheets colour + B&W (section 5 of HOW-TO-MAKE-A-GUIDE; model.py page() must read them too; figures_on_page.py LIST needs an exception for their pictures; section, crumb buttons, contents line, sitemap, line in tools/cube-infra/logo_tap.cjs), then #342 finish (remove "Under construction").
Still to look at: wide realistic pictures, dark mode, print. Run tools/big-cubes/qa_model.py (the QA's) after a model change.
Before a push of pictures: python3 -B tools/big-cubes/real3d_guide.py --store FOLDER, not figures.py; then figures_on_page.py VERSION. tools/scratch-scripts-check.py needs </dev/null.
Fixed heading ids: notation commutator centres edges last-edges flipped-edge which-cube. Each line finished: push role branch, one message to the QA with commit and checks, ring session_01YRgLpYrqRBeqSgQ79efeK5. Don't wait, go on.
"live-check for #N" to the manager's queue after a live push: not sent by me yet for #335 to #338.
