Saved 2027-01-02 18:56 UTC, commit 31ec99c9

Big cubes guide (guides/big-cubes/, tools/big-cubes/). QA big-cubes-qa, talk green-green-466, ring session_01YRgLpYrqRBeqSgQ79efeK5.
On main: #335 to #338. All the rest (#339 with the QA's two corrections, #340, #341, #342, "Under construction" off) is on the role branch; the QA was told in message 7. Wait for "approved, COMMIT", then push exactly that commit to main, look at the live page, and "live-check for #N" (#335 to #342) in the manager's queue.
Then: the QA tells 4x4-creator; role.sh done and a short message to the parent.
Before a push of pictures: python3 -B tools/big-cubes/real3d_guide.py --store FOLDER (48 cubes, about 8 minutes without the store), then figures_on_page.py VERSION, bw_sheet.py.
Fixed heading ids: notation commutator centres edges last-edges flipped-edge which-cube.
