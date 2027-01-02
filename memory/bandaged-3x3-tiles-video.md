Saved 2027-01-02 09:55 UTC, commit 5b70c71ca

Role bandaged-3x3-tiles-video. Opus, medium. QA: bandaged-3x3-tiles-qa (talk red-blue-458, I am "video"). Shut down on the QA's message of 2 January 2027; nothing was running, all is on main.

V1 (#252): eight scripts and silent drawn films with the guide's new story of 1 January (b23ff5e5f). On main since 2f78051b4, approved in qa:95. Films made from 278dabee8, in Drive, My-Videos-ai / Bandaged 3x3 2x1 Tiles / Temp, not for YouTube (folder id 1h9_KN6Cs8hVc_75s2zhYlTG5t-WzQBee), names end with "new story"; the links are in video:9. The old films are in the folder "Old story (before the home gate)" there (id 1mjtYBACAXPjNEiPx-maloUcbqgIEb6kF).
FIRST at the start: git log 278dabee8.. -- guides/bandaged-3x3-tiles: did the story change again? Then the films are old. (db4550183, the loop with white on top is gone from model.py, changes nothing for the films.)
WAITING for: Boaz's comments on the films (through the QA), or Gate 2.
NEW: the command "times 2.1 = 1" draws the guide's numbers, from its figures.py. subtitle_width.py finds subtitles that reach the address. 2.1.1 is shown at the end of film 4 on a second cube.
TEST: check.py, subtitle_width.py, make.py --check for each script. Looked at: stills, and pictures of the films every 6 seconds; no film was watched in motion. The voice was never tried.
A COMMENT: change the script (README.md has the commands), make.py --check, stills.py, check.py, then drawn_films.sh OUTDIR NAME in the background (all eight: about 7 minutes). Upload with create_file (base64Content = sha256:HEX:PATH), move the old one away.
AFTER GATE 2: the voice (Umbriel), then V2 (#253, todo) as README.md says. Words: the page's.
RULE (qa:50; #216, #264): every video has the logo (the drawn films have it), and every description, English and Hebrew, has the public address and links to all guides and all apps (tools/contact.py). Do it when the descriptions are written, after the films are final.
ISSUES: #252 done as far as ordered, waits for Boaz's look. #253 todo. #240 todo (all the films). #216: the drawn films have the logo; thumbnails don't exist yet.
TRAP: tools/scratch-scripts-check.py run by hand in the Bash tool hangs: it waits for input. Add </dev/null.
