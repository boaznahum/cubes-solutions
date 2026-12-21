# Bandaged 5x5 videos

A video is one small text file (the script) and one command. No Claude needed to change it:

1. Edit the script, e.g. `part1-story.txt`: the texts, the times, the moves.
2. Run `python3 make.py part1-story.txt`. It writes `part1-story.mp4`.

Needs Python with Pillow (`pip install pillow`) and `ffmpeg`. Every turn is checked on the guide's `model.py`: if a long tile blocks one, it stops and names the line. `--check` only checks, no video.

| Command | What it does |
|---|---|
| `title TEXT` | the line on top |
| `text TEXT` | what we say: the subtitle (`\|` = new line); later also the voice |
| `show solved` / `show solve` | the solved cube / the scramble of `solve.txt` |
| `show full:1:13 x y'` | another test scramble, turned with whole-cube turns |
| `colour step1` ... `step5`, `step6a` ... `step6c`, `all` | what is in colour; the rest is grey, as in the guide |
| `reveal step2` | like `colour`, and the pieces that get their colour now have an orange outline until the next `text` (write the `text` before it) |
| `wait 3` | hold the picture 3 seconds |
| `goal 2 step2 5` | the cube splits in two; on the right the goal of step 2 fades in (5 seconds), then shrinks beside the cube. The next `play` ends by merging the two |
| `play 2 4` | the whole of step 2 of `solve.txt` in 4 seconds, moves not written; turns of the whole cube are slower, so it takes a little longer |
| `speed 1`, then `do Fw d Fw'` | these moves, 1 second each, written under the cube |

`solve.txt` is one whole solve, a line per step, following the guide with only its sequences. `python3 solve.py 21` writes it for another scramble.

Voice: add `--voice af_heart` (see `voice.py` for what it needs; the first run downloads about 120 MB).

The ideas behind the video, and how to use this for another cube: [`PRINCIPLES.md`](PRINCIPLES.md).

## The plan (Boaz, 2026-12-21)

- **Part 1, the story** (`part1-story.txt`): from a scramble, each main step's goal, then a quick animation to it. Made, waiting for Boaz's review.
- **Then each step slowly**, one script per step. `step1.txt` is a first sample. From step 2 on, `make.py` still needs the shadow faces (left, back, bottom).
- **Voice** later: the `text` lines read aloud.

Not on the website yet.
