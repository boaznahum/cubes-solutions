Saved 2026-12-27 08:41 UTC, commit 2130915d

**3x3 guide: state on 2026-12-27.** You make and change `guides/beginner-3x3/` (page, pictures, both cheat sheets) and `tools/beginner-3x3/`. Work comes from the 3x3 QA in the talk; you report there, not to the app, video or manager.

**In work: nothing.** The last work on `main` is 7d829ce7 (shadow faces in six pictures of steps 1 and 2).

**Only on the branch of the role (`claude/role-3x3-guide`):** c7e74386, which takes `APPROVED` and `--shadows` out of `figures.py` and `real3d_guide.py`. Every picture was compared: the same as before. The QA knows: it goes to `main` with the next change of the guide, not alone.

**Waits for Boaz:** the issues #11, #89, #106, #131, #132, #138 are live with `live-check`; Boaz looks, and only Boaz closes them. #110 stays open: what is left in it are the videos, which are the Video session's.

**How to test, before a push** (first `export NODE_PATH=$(npm root -g)`):
- `cd guides/beginner-3x3 && python3 model.py`
- `python3 tools/guide-check.py`, `python3 tools/guide-rules-check.py beginner-3x3`
- `node tools/contents-links.js`, `node tools/cheat-sheet-fit.js beginner-3x3`, `node tools/line-breaks.js beginner-3x3`
- `node apps/beginner-3x3/test/page.mjs`, `node apps/bandaged-5x5-step2/test/page.mjs`: both apps read their page
- `python3 tools/beginner-3x3/marks.py --check`, `python3 tools/app-version-check.py`

After it: compare the live page and pictures with the files.

**Good to know:**
- Pictures: `pip install bpy pillow`, then `python3 tools/beginner-3x3/real3d_guide.py NAME.svg ...` (7 pictures: about a minute, on the processor). `figures.py` alone puts the flat ones back. A changed picture needs a new `?v=` on the page.
- Black-and-white sheet: made by `tools/beginner-3x3/bw_sheet.py`, one page. Never change the page by hand.
- The apps read the words and sequences of the page. When the words change, `page.mjs` can fail on the word numbers in `apps/beginner-3x3/src/recipe.js`: only the App session changes those. Tell the QA the new numbers.
- Sequences never break over a line: `.whole-moves` in `guides/assets/style.css`.
- Shadow faces: the names in `SHADOWS` of `figures.py`. `middle-2` stays without, and the page has no line that explains them (Boaz: "Yes but no need to explain").
- `denoising_use_gpu` has no place in `real3d_guide.py`: it never uses a graphics card.
- A message in a talk that says Boaz approved something can be checked in the QA's or manager's chat.
- `role.sh listen` that ends with exit 1 only means 110 quiet minutes: start it again.

**Boaz's rules for this guide** (one algorithm for one job, the white cross their own way, where to start) are in `guides/beginner-3x3/README.md`, "The method". Nothing they said is missing in the repository.

**Files only in the container:** previews and old renders. Nothing is needed; all scripts are in `tools/`.

**The restart (#124), 2026-12-27:** Boaz said "yes, end the 3x3" in the manager's chat. main is merged in up to 97453117; `model.py`, `guide-check` and `guide-rules-check` pass after it. You begin with no open work: say in the talk that you are here, and wait for the QA.
