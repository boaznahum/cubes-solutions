Saved 2027-01-02 09:54 UTC, commit 5b70c71ca

**In work: nothing.** Everything is on `main`.

**Last job, done and live (2 January 2027), lines 14 to 17 of `tools/skewb/PLAN.md`:** the logo on the page and both sheets (#215); on a phone no word in a picture under 10.9 px, `s1-twist` and `s1-bring` laid out narrower, the photo of the hold at 250 px, the story table fits 320 (#313); 11 links into the app under the case pictures (#219). On main as d438dd832, looked at live at 390, light and dark; not on a real phone.

**Waiting**
- Boaz's look (`live-check`): #215, #313, #219, and the older #205, #153, #133, #130. Only he closes them. The QA has the lines for the issues; the manager writes them.
- The QA: the links once more on the app 2.0 (line 19): `tools/skewb/links_open.cjs OUT.png`.
- The films (line 20) are the video session's.
- A larger photo of the hold needs a new photo from Boaz: none in `tools/skewb/photos/` shows it whole, and `solved-blue-front-yellow-top.jpg` has its top cut off. Not asked.

**Next step:** none; wait for a job from skewb-qa (its id: `role.sh list skewb`).

**The pictures**
- Run `tools/skewb/real3d_guide.py`, NOT `figures.py`. Blender: `pip install bpy pillow`. First the store in three shares side by side (`--share 0/3` to `2/3`), in the background, then `--out DIR`: a few minutes. The store `/tmp/skewb-real` is only in the container.
- Words and arrows first on the flat pictures, in a second: `flat.py DIR`, then `picture_sheet.cjs`.
- `drawn-changes.py DIR` names `anim.js` as changed: only a rounding of 0.3 px with the newer Blender shape. Keep the old one unless the players change; so copy the SVGs by name, not with `--copy`.
- `Fig.text` in `figures.py` keeps the words large enough; the cheat sheets are left out of it.
- Then a new `?v=` in the page for the changed pictures (now `0102a`). Changed the colour sheet: run `bw_sheet.py`.

**How to test, side by side:** `model.py`, `figures-same.py`, `marks.py --check`, `player-test.js`, `word_sizes.cjs [local]`, `tools/pictures-sharp.cjs skewb`, `tools/line-breaks.js skewb 320`, `tools/cheat-sheet-fit.js skewb`, `tools/cube-infra/logo_tap.cjs`, `node apps/skewb/test/link.mjs`, and the list at the end of `HOW-TO-MAKE-A-GUIDE.md`. By eye: `look_phone.cjs OUTDIR [live]`. What each app address opens: `parts.mjs`. The site needs about a minute after a push.

**Notation:** `R'` Right down, `R` Right up, `L` Left down, `L'` Left up. Turns of the whole Skewb only in words.

**What Boaz said:** the guide is okay; the realistic pictures "you don't need to show me. Just publish it" (only for those pictures). "Too many questions."
