Saved 2027-01-01 02:34 UTC, commit 2170b8be

Role bandaged-3x3-tiles-video. Opus, medium. QA: bandaged-3x3-tiles-qa (talk red-blue-458, I am "video"). Shut down on qa:56, 1 January 2027; nothing was running.

V1 (#252, blocked: waits for Boaz) is done as far as ordered: eight scripts and silent drawn films, by the page on the site. Films in Drive, My-Videos-ai / Bandaged 3x3 2x1 Tiles / Temp, not for YouTube (folder id 1h9_KN6Cs8hVc_75s2zhYlTG5t-WzQBee; the connector can change these files).
NOT ON MAIN: the whole folder tools/bandaged-3x3-tiles/video/ (18 files), only on claude/role-bandaged-3x3-tiles-video. The QA said yes to the scripts (qa:44, qa:46), but "commit on your branch only"; no yes for main yet. Ask the QA for it, for the exact commit.
WAITING for: Boaz's comments on the films (through the QA), or Gate 2. Left out with the QA's yes: the other way of 2.2, the advanced way.
TEST: python3 check.py in that folder (passed at the shut-down); make.py --check for each script. Looked at so far: stills, and pictures of the films every few seconds; no film was watched whole in motion. The voice was never tried.
A COMMENT: change the script (README.md has the commands), make.py --check, stills.py, check.py, then drawn_films.sh OUTDIR NAME in the background; wait until it is finished before looking ("moov atom not found" = still being written). Upload with create_file (base64Content = sha256:HEX:PATH), the old one out of the way.
AFTER GATE 2: the voice (Umbriel), then V2 (#253, todo) as README.md says. Boaz's words: Now, goal, what to do; no numbers for places; "corner", "centre", "face".
RULE (qa:50, Boaz, 1 January; #216, #264): every video has the logo (the drawn films have it), and every description, English and Hebrew, has the public address and links to all guides and all apps (tools/contact.py). Do it when the descriptions are written, after the films are final.
