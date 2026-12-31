Saved 2026-12-31 20:27 UTC, commit 2be75f50

Role bandaged-3x3-tiles-video. Opus, medium. QA: bandaged-3x3-tiles-qa (talk red-blue-458, I am "video").
Done: order qa:6, preparation for V1 (#252), reported in video:3. Tools in tools/bandaged-3x3-tiles/video/: make.py, cube.py, stills.py, check.py, README.md (commands, lessons of the 5x5, the order of work after G3). On my branch only, not on main.
cube.py is a stand-in on the QA's ../scramble.py: change it to the guide's model.py, words.json, look.json when they are approved (its docstring says how), then run check.py (seconds).
Not tried: a whole film through ffmpeg, the voice. `goal` has no shadow faces yet; the pair yellow-green-red can't be seen on the solved cube.
No script, voice, film or order to the home computer before G3 (#244). I wait for the QA's word.
tools/scratch-scripts-check.py by hand: with </dev/null, else it waits for input.
