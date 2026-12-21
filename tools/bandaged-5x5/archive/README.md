# Bandaged 5x5: archived design scripts (session determined-brown, 2026-12-19 to 2026-12-21)

Every script one design session wrote in its scratch folder, committed at Boaz's word (2026-12-21: "every script must be in repo"). They are a record of how the method was found, **not maintained**: many ran against older versions of `model.py` (the first 8-tile guess `BARS_GUESS`, `TOOLS`, `Solver`) and read or write pickle files that are not kept (outputs, rebuilt by the script that made them). Scratch paths were rewritten to repo-root paths (`tools/bandaged-5x5/archive/...`, `guides/bandaged-5x5`), so run them from the repository root; `file://` links in the `.js` helpers need the absolute path again.

The cleaned, working versions of the searches behind the page are one folder up: `yellow_centres_search.py`, `side_edges_search.py`, `white_edges_search.py`.

- `search*.py`, `explore1.py`, `cyc.py`, `recipes.py`, `vu*.py`, `xu*.py`, `x3.py`, `xtab.py`, `wtab.py`, `w2*.py`, `wvars.py`, `xvars.py`, `canon.py`, `comp.py`, `lift*.py`, `vert*.py`, `par.py`, `tab2.py`, `sim.py` (2026-12-19): the first guess, 8 long tiles; tool searches and solver simulations.
- `align/`, `align2/`, `auto_read.py`: reading Boaz's six photos into the model (`read.py` holds the photo grids; only one fit makes every piece real).
- `help3/`, `explain/`: pictures sent to Boaz while he solved his cube (the state from his photos, the 3x3 parts).
- `design/`: the searches and simulations of the current method. `y*.py`: step 1 (the yellow layer) and its solver; `wx*.py`, `s2*.py`, `boaz*.py`, `phase*.py`, `cases.py`, `greedy*.py`, `finish*.py`: step 2 (tiles up) and solving Boaz's real cube from his photos; `s5search*.py`, `s5pick.py`, `s5a_sim.py`: yellow centres; `s5b_*.py`: side edges; `s5c_*.py`: white edges (the greedy runs converged badly; the page's recipe was designed later by another session).
- `prev/`, `shot.js`, `page.js`, `pdfs.js`, `letter.js`, `zoom.js`: Playwright helpers that screenshot pictures and pages for previews.
