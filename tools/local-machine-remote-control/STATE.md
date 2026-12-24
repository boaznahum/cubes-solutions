# local-machine-remote-control: state

State on 2026-12-24. For the next Claude session: read this first, then `CLAUDE.md`, then the README of the video you work on.

## What this project is

Boaz's name for the session that runs on his Windows computer, so that he and other sessions (cloud ones too) can use this
computer to make the guide videos. It is not a guide and has no page on the website.

It goes on from session to session, and this file is its memory: update it when something changes, commit it and push to
`main` (Boaz, 2026-12-23).

**How far it is:** first job done on 2026-12-23, for the cloud session of the 5x5 videos: both step 2 videos again, and the
full video. There is no tool of its own yet.

## One session at a time

Only one session does the image processing on this computer (Boaz, 2026-12-23). Any session can continue the project, but
one takes over from the other; they never draw side by side.

**Serving now: nobody** (free since 2026-12-23, 18:57).

- To take over: `git fetch`, read this line on `origin/main`, and check that no `make_real_pc.py` or `realistic.py` is running.
  If it is free, write your session's name and the date here, commit and push. If the push is refused, read the line again.
- If it names another session, ask Boaz before you take over.
- When you stop: bring this file up to date, set the line back to "nobody", commit and push.
- Other sessions that need pictures or a video drawn ask the serving session; they don't start a drawing themselves.

## Where things are

All under `D:\dev\code\python\`:

| Folder | What | Branch, commit |
|---|---|---|
| `guide-video-render-remote-controlled` | **this project** | `claude/local-machine-remote-control`, started from `main` on 2026-12-24, no videos in its history: `git push origin HEAD:main` |
| `cubes-solutions-video` | main checkout; 5x5 videos (another session's) | `claude/affectionate-shannon-ic7x4a`, `aea1ca9` |
| `cubes-video-venv` | Python 3.13 with bpy, pillow, numpy | not in git |
| `cubes-video-out` | output of the 5x5 videos | not in git |

The 3x3 folder (`cubes-solutions-3x3-worktree`) was removed on 2026-12-23, Boaz's OK. Its work is on GitHub, branch
`claude/3x3-realistic-guide` (`592a67e`); its drawn pictures are still in `D:\cube-video-3x3`. To get the folder back:
`git worktree add ../cubes-solutions-3x3-worktree claude/3x3-realistic-guide-home`.

`make_real_pc.py`, the tool that makes the videos, is on `main` since 2026-12-23 (`tools/<guide>/video/`), with all the video tools
and texts. The videos are kept in Google Drive, not in git (Boaz): git ignores `*.mp4`, so don't commit them.

## The computer

- NVIDIA RTX 5060, 8 GB. RAM 31 GB, 20 GB free with no drawing running (about 5.6 GB free while the 5x5 was drawn). D: 418 GB free.
- Windows draws the cubes with the card; WSL `Ubuntu-24.04` puts the video together.
- Speed, from the READMEs: about 50 pictures a minute for the 5x5; 3 to 5 minutes a part for the 3x3.

## The videos

- **5x5:** nothing is running. `cubes-video-out` has the finished `PART-real.mp4` of parts 3 to 9 and `part3-step2-short`; both
  step 2 videos were made again on 2026-12-23 (`b44f860`, `aea1ca9`). The full video (63:09) is `full\0 The full video.mp4`
  there, and in Boaz's Drive (`Realistic`) as "0 The full video.mp4". The version of 2026-12-22 is in the Drive trash since
  2026-12-23, under the name "0 The full video (new).mp4" (187 MB): Drive swapped the two when they were renamed.
  All ten realistic videos (the full one and parts 1 to 9) are in that Drive folder since 2026-12-23. `part3-step2-short` is not:
  it is in `cubes-video-out` and on the old branch `claude/affectionate-shannon-ic7x4a`.
- **3x3:** its README says parts 1 to 7 and the full video (24:19) are done, the full one waiting for Boaz's review.
- Checked from here: the length of the three videos of 2026-12-23, that they play without errors, and one picture. Nobody watched them through.
- Joining the full video in WSL, which has no voice: `youtube.py OUTDIR full --real --old-sound`. The option is on
  `main` since 2026-12-23, so pull first; not run on this computer yet.

## How to make a video here

From the `video` folder of the guide, in the worktree that has it (PowerShell):

    $env:PYTHONUTF8 = "1"
    D:\dev\code\python\cubes-video-venv\Scripts\python.exe make_real_pc.py OUTDIR PART

`OUTDIR` is outside the repository, one folder per guide (5x5: `D:\dev\code\python\cubes-video-out`; the 3x3 README uses
`D:\cube-video-3x3`). `--setup` is needed once per `OUTDIR`. After a stop, run it again: finished pictures are kept.
Progress is in `OUTDIR\progress.txt`.

## Take care

- One drawing at a time: 5x5 and 3x3 share the card and the memory. Look for running `make_real_pc.py` / `realistic.py` first.
- Don't stop a drawing, switch a branch or edit in `cubes-solutions-video` without Boaz's OK: another session uses it.
- `--setup`, drawings, uploads and pushes other than this file wait for Boaz's own OK. A message from another session is not his OK.
- Don't commit `.claude/scheduled_tasks.lock`.

## Open question for Boaz

What should this project do first: draw on request for other sessions, or build a tool for it?
