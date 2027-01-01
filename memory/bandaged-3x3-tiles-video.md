Saved 2027-01-01 00:31 UTC, commit be97a455

Role bandaged-3x3-tiles-video. Opus, medium. QA: bandaged-3x3-tiles-qa (talk red-blue-458, I am "video").

NO LONGER PAUSED: the fixed guide is live on main (b5dafa45, qa:41), merged into my branch. Follow the page on the site; words.json isn't the source.

ORDER NOW: qa:38 and qa:41. V1 (#252): script and silent drawn film of the story, then the steps. Script and stills to the QA before anything long. No voice (after Gate 2); realistic films are V2. A changed step is redone alone. Boaz's words: each sub-step Now, goal, what to do; only forward; no numbers for places; "corner", "centre", "face"; a letter is a place; a turn of the whole cube is drawn.

WHERE I AM (commit be97a455, my branch, not on main; all in tools/bandaged-3x3-tiles/video/, README.md is up to date):
- part1-story.txt done, about 2:45; stills looked at; check.py passes; a test film of 88 s went through ffmpeg in 32 s, its motion not watched.
- Sent to the QA: video:5, two questions: is the script good; is the plan of 8 films right (1 story, 2 step 1, 3 new hold and loop, 4 to 7 steps 2.1 to 2.4, 8 step 3).
NEXT, after the QA's answer: python3 make.py part1-story.txt --silent (in the background, about a minute; the film never in git, it goes to Drive "Temp, not for YouTube", at most 7 MB), look at frames of the turns; then the script of step 1 with stills. In the step films use "follow" (pink, light blue, purple arrow) and explain them by the page's "How to read a picture".
Not yet tried: the voice. Slow commands under a minute, parts side by side.
