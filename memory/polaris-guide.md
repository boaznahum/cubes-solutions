Saved 2026-12-27 16:53 UTC, commit a39068ff

# polaris-guide: memory (2026-12-27, 16:55 UTC). All approved work is on main

- **Done today:** 12 photos are drawings (photo_drawn.py), Figure 1 is the only photo; sheet pictures larger; arrows of 3, 4, 21 on their corners; 11 and 12 with the realistic cube (step2_moves). 2 stays flat; the sheets keep the small flat moves.svg.
- **QA approves in the talk, then push that commit to main, look at the live page, one line to the QA.** Numbers 1-29 stay.
- **Pictures:** figures.py puts them together, tools/polaris-cube/real3d_guide.py draws (pip install bpy shapely pillow numpy scipy); name the pictures you need. --bw for the black-and-white sheet, then bw_sheet.py. Finished drawings are kept in /tmp/polaris-real, gone with the container. Two drawing programs at once slow each other down.
- **Size:** 3 points for each one of its width on a phone 390, 2 on a computer (tools/pictures-sharp.cjs). Words in a picture: 11 high at 288 wide. sheet_pictures scales all with Z.
- **photo_drawn.py:** camera fitted to the photo, corner clicks, stars and leaves found from the colours; SPOTS = pixels picked by hand. In Figure 26 three stars are not at home, so also in the photo. The elevator example's twist is anticlockwise.
- **Before a push:** merge main first (else app-version is red for other apps), check_all.sh, figures_look.cjs, from_guide.py --check. The site can take 10 minutes to build.
- **The short leaf sequence** mixes up DRB: bottom back right as the page holds it, bottom back left as the sheet holds it.
- **Open, for Boaz:** the old photos in tools/polaris-cube/photos show a hand (QA asks); one such sheet is in the git history. Five old scratch scripts may not be deleted without Boaz's yes.
- Nobody has printed a sheet; Boaz hasn't tried Step 1 by hand.
