# How we make a solution video (for any cube)

Boaz's principles, worked out on the bandaged 5x5 (2026-12-21). Look at `part1-story.mp4` for an example.

## The story

1. **Follow the guide.** Same steps, same order, same names, only its sequences. If the guide changes, the video changes.
2. **Part 1 is the story.** Say it at the start: "First we go quickly over the main steps. Then we go slowly through each one." Start from a scramble, end solved.
3. **Then one part per step**, slowly, with the moves written under the cube.
4. It is **one real solve** from start to end. The cube never jumps to another state.

## Each step

1. **Title:** the step's name. **Subtitle:** its goal, in one or two short lines.
2. **Split:** the cube becomes two. The left one is your cube, the right one is a copy.
3. **Goal:** on the right, the step's new pieces fade in slowly at their goal places, while we say the goal.
4. **Shrink:** the goal gets small and moves to the side. The same pieces get their colours on the left.
5. **Solve:** a quick animation, until the left cube looks like the goal.
6. **Merge:** the two become one. The next step starts from there.

## The picture

- **Grey** = the piece doesn't matter. **Colour** = it matters: it is already solved, or it is being worked on now (Boaz, 2026-12-23; the same in the story and in every step video, and in the guides). Example: for the cross on top, the corners are grey. Pieces get their colour only when their step starts.
- **Never change something without showing it.** When grey pieces suddenly got colours, it looked like the cube had jumped. Fade them in, outline them, and say it.
- **Pink outline** = the pieces to look at now. It stays on while they travel. (Boaz, 2026-12-23: pink in every video; the finished 5x5 videos are orange and change only when they are made again.)
- **Turning the whole cube** is slow enough to see (a full second when it is turned over), with a subtitle. Fast, it looks like a jump.
- The same view as in the guides: from the front and right, "front" marked.
- When a `y` is written, say what it turns.

## The words

- "We say" = the subtitle and the voice. **One text for both**: the voice reads the subtitles.
- Short, plain sentences. One idea at a time.
- If the voice needs longer than the picture, the picture waits.

## The work

- The script is a **small text file** that Boaz can edit himself: texts, times, moves. One command makes the video. No Claude needed.
- **Start small:** a short sample first, then the rest.
- Every turn is checked on the puzzle's model, and the cube must match the goal picture exactly before they merge.
- Everything is in the video's own folder. Nothing goes on the website before Boaz says so.

## The files for YouTube (Boaz, 2026-12-23)

- For each video, two text files in Google Drive, English and Hebrew, each with the title, the description **and the tags** that fit that cube. Their names, and what is in every description: `HOW-TO-MAKE-A-GUIDE.md`, section 8.
- The tags go in YouTube's Tags box: words with commas between them, no `#`, at most 500 characters together.
- Beside it: the subtitles in English (`.srt`) and Hebrew (`.ytt`), and the thumbnail.
- **Hebrew: always all five: voice (`.m4a`, `voice_he.py`), subtitles, title, description and tags.** The description is the whole one (links, chapters, moves), not only the opening line. `tools/youtube_description_he.py` makes it from the English file and a word list (`description-he.txt`).
- **Hebrew subtitles go to YouTube as `.ytt`** (YouTube's own format), never `.srt`: an `.srt` comes out aligned to the left. `tools/srt_to_ytt.py` makes the `.ytt`, aligned to the right. Check on the normal YouTube page, not in the Studio preview. English stays `.srt`.
- YouTube has one Tags box for all languages: the Hebrew tags go in after the English ones, together at most 500 characters.

## For another cube

Copy this folder to `tools/<puzzle>/video/`. Then:

| File | What to change |
|---|---|
| `part1-story.txt` | the steps, goals and texts of that guide |
| `solve.txt` | one whole solve, a line per step (`solve.py` writes it here from the guide's own solver) |
| `make.py`, the folder of the guide | the path to `guides/<puzzle>` at the top |
| `make.py`, `COLOURS` | which pieces are in colour in each step |
| `make.py`, `draw_cube` | how the puzzle is drawn. It draws a 5x5 with long tiles: another cube shape or size needs its own version |
| `youtube.py`, `VIDEO_TAGS` and `TAGS` | the tags and the hashtags of that cube |
| `voice.py` | nothing (only `SAY`, how to say names such as "5x5") |

The commands for the script file are in [`README.md`](README.md).
