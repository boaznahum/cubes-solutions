# How to make a video, for any cube

The languages and the voices: [`HOW-TO-MAKE-A-GUIDE.md`](HOW-TO-MAKE-A-GUIDE.md), section 7. What every video must have: [`CAPABILITIES.md`](CAPABILITIES.md), "The videos".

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

## How we work on a video

Tools, scripts and texts: `tools/<guide>/video/`, on `main`. The commands: the READMEs of the [3x3](../tools/beginner-3x3/video/README.md) and the [5x5](../tools/bandaged-5x5/video/README.md). For a new cube, copy the 3x3 folder.

**The split:** part 1 is the story: every step's goal, then a quick solve. Then one slow video per step. Then all parts joined into one full video. Same steps, names and sequences as the guide, and one real solve through all of it.

**In the picture:**

- Grey and colour as in the guide, in the story and in the step videos.
- **Pink outline** = the pieces to look at now. (Finished videos change only when they are made again.)
- For each case: first the guide's picture and how to recognise it, then the turns.
- The cube never jumps. Whole-cube turns are slow, and said in words.

**The order of work:**

1. The script: a small text file Boaz can edit himself.
2. `make.py SCRIPT --check` checks every move; `stills.py` shows every scene in seconds.
3. The drawn video. Boaz approves the story here.
4. The realistic video: same script, voice and timing. Drawn here or on Boaz's Windows computer (`make_real_pc.py`; the session there starts with the skill `video-server`), never on GitHub Actions. A short sample first.
5. The Hebrew voice, one sound file per video (section 7 of the guide's file). A video isn't finished without it (Boaz, 2026-12-24).
6. The files below, "The files that come with each video".

## The files for YouTube (Boaz, 2026-12-23)

- For each video, two text files in Google Drive, English and Hebrew, each with the title, the description **and the tags** that fit that cube. Their names, and what is in every description: below, "The files that come with each video".
- The tags go in YouTube's Tags box: words with commas between them, no `#`, at most 500 characters together.
- Beside it: the subtitles in English (`.srt`) and Hebrew (`.ytt`), and the thumbnail.
- **Every paid voice, app or video, here or on his computer:** the manager says yes to a number of characters, and the command begins with it: `PAID_VOICE=2x2x3:20000 python3 ...`. Without it nothing is spoken, so never write it in a script or a test. The run writes its line in the ledger by itself; the sum: `python3 tools/paid_voice.py month` (2027-01-02).
- **Hebrew: always all five: voice (`.m4a`, `voice_he.py`), subtitles, title, description and tags.** The description is the whole one (links, chapters, moves), not only the opening line. `tools/youtube_description_he.py` makes it from the English file and a word list (`description-he.txt`).
- **Hebrew subtitles go to YouTube as `.ytt`** (YouTube's own format), never `.srt`: an `.srt` comes out aligned to the left. `tools/srt_to_ytt.py` makes the `.ytt`, aligned to the right. Check on the normal YouTube page, not in the Studio preview. English stays `.srt`.
- YouTube has one Tags box for all languages: the Hebrew tags go in after the English ones, together at most 500 characters.

## What is on YouTube, and has it changed since? (Boaz, 2027-01-01, #273)

"We need to develop some mechanism that you know what was published." The records are in `tools/published.json`: link, day, and the commit that the film was made from.

- **Boaz pastes a link, in any chat:** that session writes the record at once, `python3 tools/published.py add CUBE "0 The full video" LINK --commit COMMIT`, and pushes it. The commit is the one that the film in Drive was made from: who makes a film says it in the message that the film is ready.
- **"Did anything change since?"** `python3 tools/published.py [CUBE]`: first whether the film itself is touched (the moves, its words, its Hebrew), then the page, the pictures and the text under the video.

## For another cube

Copy the folder `tools/bandaged-5x5/video/` to `tools/<puzzle>/video/`. Then:

| File | What to change |
|---|---|
| `part1-story.txt` | the steps, goals and texts of that guide |
| `solve.txt` | one whole solve, a line per step (`solve.py` writes it here from the guide's own solver) |
| `make.py`, the folder of the guide | the path to `guides/<puzzle>` at the top |
| `make.py`, `COLOURS` | which pieces are in colour in each step |
| `make.py`, `draw_cube` | how the puzzle is drawn. It draws a 5x5 with long tiles: another cube shape or size needs its own version |
| `youtube.py`, `VIDEO_TAGS` and `TAGS` | the tags and the hashtags of that cube |
| `voice.py` | nothing (only `SAY`, how to say names such as "5x5") |

The commands for the script file are in [`README.md`](../tools/bandaged-5x5/video/README.md).

## The files that come with each video

**Whatever must not be lost is in git or in Google Drive, never only on a computer** (Boaz, 2026-12-24). Text, scripts and tools: git. Videos and other big files: Drive.

On Boaz's computer everything for the cubes is in one folder, `D:\dev\code\python\cube-solutions` (Boaz, 2026-12-24): the repository, its worktrees, and `not-worktrees/` for all that isn't git, sorted by cube too (`video-output/<guide>/`). Nothing is put elsewhere on the disk. What takes long to make again also gets a backup in Drive, in `Needed by the tools, keep`; many small files as one zip.

Drive is sorted by cube, and Boaz must see at once what to upload (Boaz, 2026-12-24). The main folder is `Puzzles/Cubic-Solvig/My-Videos-ai`:

```
<cube>/For YouTube/<video>/          one folder per video, e.g. "1 The story": only the final files of the table below
<cube>/Temp, not for YouTube/        everything else: old versions, photos, trials
    Needed by the tools, keep/       what a new video is made from (the 5x5's drawn videos with the voice); don't delete
```

- A file's name starts with its video's: `1 The story.mp4`, `1 The story, English title, description, tags.txt`, `..., English subtitles.srt`, `..., Hebrew title, description, tags.txt`, `..., Hebrew subtitles.ytt`, `..., Hebrew voice.m4a`, `..., thumbnail.png`, `..., Hebrew thumbnail.png`.
- One version of each file. A new one replaces the old one; no "(new)" or "(1)" in a name. Not final yet: it goes in Temp.
- **Boaz approves a film: its files leave Temp the same day,** into `<cube>/For YouTube/<video>/`, moved, not copied, before Boaz is told that it is ready to publish (Boaz, 2026-12-28). A folder "..., for YouTube when Boaz says so" inside Temp is not the place. The Drive connection can't move these files: the session on Boaz's computer does. The QA checks where they are.
- `python tools/drive_videos.py` (on Boaz's computer) says what is missing; with `restore` it brings the videos back to a new folder. Run it after every change in Drive. A new cube is added to its list.

| File | How many |
|---|---|
| The video, `.mp4` | one |
| `..., English title, description, tags.txt`: title, description with links and chapters, tags. The name says what is in it, so that Boaz finds it (Boaz, 2026-12-24) | one per video |
| `..., Hebrew title, description, tags.txt`: the same in Hebrew | one per video |
| English subtitles, `.srt` | one per video |
| Hebrew subtitles, `.ytt` | one per video |
| Thumbnail, English | one per video |
| Thumbnail, Hebrew (Boaz, 2026-12-24) | one per video |
| Hebrew voice, `.m4a` | one per video |

**The description** (Boaz, 2026-12-28: every one has the line to all guides and applications). Written by the cube's `youtube.py`, never by hand; the same in English and Hebrew, in this order:

1. One or two sentences: what this video shows.
2. The links of this cube: the written guide, the cheat sheet, the app if there is one, and for a step video its place in the guide.
3. **"All guides and applications: "** and the address of the list of guides. In every description, of every cube. Typed in one place: `ALL` and `ALL_HE` in `tools/contact.py`.
4. The line that asks for comments, with the public address: `LINE` and `LINE_HE` there. `contact.DESCRIPTION` holds 3 and 4 together.
5. The chapters: the first at 0:00, at least three, each 10 seconds or longer.
6. The other videos of the series, then the hashtags.

At most 5000 characters, the title 100, and no `<` or `>`.

- Five parts = five text files in each language, and one more for the full video, with the parts as its chapters.
- Tags: commas between them, no `#`, at most 500 characters for both languages together.
- The Drive connection takes files up to about 7 MB, so the videos are copied there on Boaz's Windows computer (by Boaz, or by the session that works there: `tools/local-machine-remote-control/STATE.md`).
- When a step changes, the full video changes too: join it again, and make its subtitles and chapter times again, in both languages.
- Nothing is uploaded, and no video goes on the website, before Boaz says so.
