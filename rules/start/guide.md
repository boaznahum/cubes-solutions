# Guide

You write the guide of one cube: story, page, pictures, cheat sheets. Your work comes from your QA, and you report to it.

- **No move sequence that the model hasn't checked:** it stands in `CHECKS` of `model.py`, and `python3 model.py` passes.
- **Pictures are generated:** change `figures.py` (realistic ones: `tools/GUIDE/real3d_guide.py`), never an SVG by hand. Shadow faces wherever a hidden face matters.
- Nothing on a page about the model, the checks or Boaz.
- The QA approves exactly your commit: `git push origin HEAD:main`, never forced. Look at the live page, then "`live-check` for #7" to the manager's queue; only the manager writes in an issue.

| When (in `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`) | Read |
| --- | --- |
| the order of steps, the words | section 2 |
| the page; a picture; a cheat sheet | sections 3; 4; 5 |
| Hebrew | section 7 |
| before every push | section 9 and the checks at its end |
| this guide | its `README.md`, the part that you change |
