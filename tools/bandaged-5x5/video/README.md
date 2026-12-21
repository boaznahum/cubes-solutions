# Bandaged 5x5 videos

A video is one small text file (the script) and one command. No Claude needed to change it:

1. Edit `step1.txt`: the texts, the times, the moves. The commands are listed at its top.
2. Run `python3 make.py step1.txt` (about 10 seconds). It writes `step1.mp4`.

Needs Python with Pillow (`pip install pillow`) and `ffmpeg`. Every turn is checked on the guide's `model.py`: if a long tile blocks one, it stops and names the line. `--check` only checks.

A new step is a new text file, e.g. `step2.txt`.

State (2026-12-21): a short sample of step 1, waiting for Boaz's review; not on the website. Later, if Boaz wants: voice (a `say` line in the script), the other steps. For step 2 on, `make.py` still needs more colour sets than `yellow` and the shadow faces.
