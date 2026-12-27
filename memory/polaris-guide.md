Saved 2026-12-27 13:08 UTC, commit 18a08db

# polaris-guide: memory (2026-12-27, about 13:20 UTC)
- Everything the QA ordered is on the branch, commit 18a08db: realistic pictures, flat drawings, both cheat sheets, Step 1, rules checked. Waits for the QA's look; it goes on main only after that.
- Pictures: change figures.py (puts them together), then tools/polaris-cube/real3d_guide.py (draws them with Blender; pip install bpy shapely pillow numpy scipy) and the same with --bw. The finished drawings are in /tmp/polaris-real, lost with the container: about 15 minutes for all. Arrows and labels need no new drawing while the store is there. A change in real3d.py makes everything new.
- figures.py alone draws only the flat drawings and the photos. After a change of cheat-sheet.html: python3 bw_sheet.py.
- Two drawing programs together are no faster on 4 cores.
- Open: Boaz hasn't tried Step 1 by hand; the small print in moves.svg is tiny on the printed sheets.
- What Boaz approved (through the QA): the shape, the motion, Step 1 as in the draft with the half click first.
- real3d.py, what didn't work: one plate in the corner's half of a hairline (light passes in the leaf's half); plates up to the surface (pale lines); RIM 0.012 (overlap 0.0065; 0.006 is right). Blender dithers pictures: off for the number picture.
