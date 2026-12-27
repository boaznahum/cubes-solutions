Saved 2026-12-27 13:26 UTC, commit f45e997

# polaris-guide: live on main at f45e997 (2026-12-27). Boaz, in this session's chat: "You may always push to main after the QA has approved, without asking me." main moves often: merge and push in one command.
- Pictures: change figures.py (puts them together), then tools/polaris-cube/real3d_guide.py (draws them with Blender; pip install bpy shapely pillow numpy scipy) and the same with --bw. The finished drawings are in /tmp/polaris-real, lost with the container: about 15 minutes for all. Arrows and labels need no new drawing while the store is there. A change in real3d.py makes everything new.
- figures.py alone draws only the flat drawings and the photos. After a change of cheat-sheet.html: python3 bw_sheet.py.
- Two drawing programs together are no faster on 4 cores.
- Open: Boaz hasn't tried Step 1 by hand; the small print in moves.svg is tiny on the printed sheets.
- What Boaz approved (through the QA): the shape, the motion, Step 1 as in the draft with the half click first.
- real3d.py, what didn't work: one plate in the corner's half of a hairline (light passes in the leaf's half); plates up to the surface (pale lines); RIM 0.012 (overlap 0.0065; 0.006 is right). Blender dithers pictures: off for the number picture.
