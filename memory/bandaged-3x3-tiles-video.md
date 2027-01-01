Saved 2027-01-01 00:40 UTC, commit c2fbb974

Role bandaged-3x3-tiles-video. Opus, medium. QA: bandaged-3x3-tiles-qa (talk red-blue-458, I am "video").

ORDER: qa:38, qa:41, qa:44. V1 (#252): silent drawn films, story then steps, by the page on the site (not words.json). Commit only on my branch. No voice (after Gate 2); realistic films are V2. Boaz's words: each sub-step Now, goal, what to do; no numbers for places; "corner", "centre", "face".

WHERE I AM (commit ae80f018, tools/bandaged-3x3-tiles/video/, README.md up to date):
- Story: QA said yes. Silent film in Drive, My-Videos-ai / Bandaged 3x3 2x1 Tiles / Temp, not for YouTube (folder id 1h9_KN6Cs8hVc_75s2zhYlTG5t-WzQBee).
- Plan of 8 films: yes. Scripts part2 to part8 written, stills looked at, check.py passes. Sent to the QA (video:6): are they good? Left out: the other way of 2.2, the advanced way.
NEXT, after the QA's yes: the 7 silent films. Copy the scripts and solve.txt to the scratch folder, python3 make.py SCRIPT --silent there in the background (about 75 s for 164 s of film, uses all 4 cores: one at a time). Then ffmpeg -crf 30 -preset medium for a copy under 7 MB, look at frames of the turns, upload with create_file (base64Content = sha256:HEX:PATH), names "2 Step 1, the shape, drawn, silent.mp4" and so on.
Not yet tried: the voice.
