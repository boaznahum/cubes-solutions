Saved 2026-12-27 14:17 UTC, commit 6c55c07

# polaris-guide: memory (2026-12-27, 14:20 UTC). Nothing in work: the guide is live and waits for Boaz's review

- **Live on main since f45e997,** QA checked it on the site. The next work is Boaz's notes, through the QA (issue #120).
- **Pushing to main:** Boaz in this session's chat: "You may always push to main after the QA has approved, without asking me." main moves often: merge and push in one command. A pure fix goes to the QA first too.
- **Pictures:** figures.py puts them together, tools/polaris-cube/real3d_guide.py draws them with Blender (pip install bpy shapely pillow numpy scipy); the same with --bw for the black-and-white sheet. Finished drawings are kept in /tmp/polaris-real, gone with the container: about 15 minutes for all 35. Give the names of the pictures you need, then only those are drawn. A change of arrows or labels needs no new drawing while the store is there; a change of real3d.py makes everything new.
- figures.py alone: only the flat drawings and the photos. After a change of cheat-sheet.html: python3 bw_sheet.py.
- **Before a push:** bash tools/polaris-cube/check_all.sh in the background (up to 2 minutes), look.cjs for pictures of the page. And the app's check, `python3 apps/polaris-cube/build/from_guide.py --check`: the app's texts and shape are made from the guide's files. "Not up to date" = tell the App.
- **Open:** Boaz hasn't tried Step 1 by hand; nobody has printed a sheet; the small print in moves.svg is about 4 points on paper.
- Two drawing programs together are no faster on 4 cores.
- real3d.py, what didn't work: one plate in the corner's half of a hairline (light passes in the leaf's half); plates up to the surface (pale lines); RIM 0.012 (overlap 0.0065; 0.006 is right). Blender dithers pictures: off for the number picture. Video's through.py runs on this shape now; so far at most 0.0035.
