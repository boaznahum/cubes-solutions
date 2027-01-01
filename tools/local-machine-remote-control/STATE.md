# Video creation server (`video-creation-hw-server`): state

The name of the session, of Remote Control, of the folder and of the branch is `video-creation-hw-server`. Only this file's folder has an older name, `local-machine-remote-control`.

State on 2026-12-24. For the next Claude session: read this first, then `CLAUDE.md`, `how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md` and
the README of the video you work on ([5x5](../bandaged-5x5/video/README.md), [3x3](../beginner-3x3/video/README.md)).

## What this project is

The Claude session that runs on Boaz's Windows computer and makes the guide videos there, for Boaz and for other sessions
(cloud ones too, which can't open this computer's folders). It is not a guide and has no page on the website. It goes on from session to session, and
this file is its memory: update it when something changes, commit it and push to `main` (Boaz, 2026-12-23).

**Always keep the instructions up to date, and push them to `main`** (Boaz, 2026-12-24). As soon as something is learned, set up, moved or decided, and
at the latest when a job ends: this file, the video READMEs, `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md` or the skill, whichever it belongs in. Commit, push to `main`,
check that it arrived, and tell Boaz in one line. No need to ask for this: instructions that are only on a branch or in a chat are lost for the next session.

**To start it:** in `D:\dev\code\python\cube-solutions\video-creation-hw-server`, `claude --name video-creation-hw-server --remote-control video-creation-hw-server`, then say "video server". That
runs the skill `.claude/skills/video-server/SKILL.md`, which reads all this and checks the session (Boaz, 2026-12-24).

**After a restart of the computer it starts by itself** (Boaz, 2026-12-30): a shortcut in the startup folder of Windows runs `start-at-logon.ps1` when Boaz logs on. It
resumes the newest session of this folder, with Remote Control and the order to take the role hw, and starts the speaker timer. `-Uninstall` takes it away, `-DryRun` only shows.

## One session at a time

Only one session does the image processing on this computer (Boaz, 2026-12-23). Any session can continue the project, but
one takes over from the other; they never draw side by side.

**Serving now: nobody** (free since 2026-12-24, 18:40).

- To take over: `git fetch`, read this line on `origin/main`, and check that no `make_real_pc.py` or `realistic.py` is running.
  If it is free, write your session's name and the date here, commit and push. If the push is refused, read the line again.
- If it names another session, ask Boaz before you take over.
- When you stop: bring this file up to date, set the line back to "nobody", commit and push.
- Other sessions that need pictures or a video drawn ask the serving session; they don't start a drawing themselves.
- A job from another session: the answer goes to that session, and Boaz isn't called aloud when it is finished (2026-12-25). Since 2026-12-30 a finished answer is always silent (`call-boaz.ps1`). Call Boaz only for a decision that is theirs, or if the job failed.

## Orders and the queue (Boaz, 2026-12-26)

The rules: `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, "The sessions of a cube". This session is `hw` in the git talk `white-white-324`.

- **Always keep this running in the background,** and start it again after each message (it also ends by itself after 110 minutes):
  `bash tools/talk.sh wait white-white-324 hw`. Answer: `bash tools/talk.sh send white-white-324 hw < message.md`.
- **The queue is the file `NW\hw-queue.md`:** now, waiting, done. A new session reads it first. Write an order in it before answering, and answer at once:
  the place in the queue, or "already made" and where. Draw one thing at a time, in the background.
- Orders come only from the App and Video sessions of each cube, and from the manager; questions about an order go to its sender. Tasks of different cubes
  waiting: ask `manager` there who goes first; no answer in 10 minutes, the first one goes first.
- Who was first: `wait` shows the oldest message first, with seconds in the header. The 10 minutes: `sleep 600` in the background, then look once more for an answer.
  Tested 2026-12-26 with a cube that doesn't exist: the queue, "already made", the manager's answer, and no answer in time.
- **An order from a branch:** unpack its commit (`git archive COMMIT tools/NAME guides/NAME`; the guide's `model.py` is needed too) under `NW\video-output\NAME`, draw with
  `NW\video-python`. Windows has no ffmpeg: a script that joins at the end stops there; join in Ubuntu with the script's own settings, and always `-nostdin`
  (else ffmpeg eats the rest of the script). First: Polaris `Corner turn.mp4`, 133 pictures 1920 x 1080 at 128 samples, 3.2 s a picture.
  A script that needs numpy or Pillow for its join (Ubuntu has no numpy): `run_with_ubuntu_ffmpeg.py SCRIPT.py ARGS...` in this folder runs it in Windows, and only its ffmpeg goes to Ubuntu.
- **Noise removal on the card:** `scene.cycles.denoising_use_gpu = True`. Tested on 10 Polaris pictures (1920 x 1080, 128 samples): 1.37 s a picture instead of 3.15, at most 3 of 255 different.
  The Polaris has it from `9df7649`; the 3x3 from `7d35b452` (branch `claude/role-3x3-video`); the 5x5 tools don't set it yet. New and old pictures aren't compared
  yet on these two: do that first, and never mix both in one clip.
- **Speed of the 3x3 at home** (2026-12-27, #110; three Blenders at once, noise removal on the card): all 4338 pictures of the seven videos in about 12 minutes, 1221 of them with shadow
  faces (1374 x 1374, two renders), the others 700 x 700. They are in `NW\video-output\beginner-3x3-v2\cubes`, drawn from `fcc04a2f`; never mix them with the old `beginner-3x3\cubes` (same names).
- **Never `FETCH_HEAD` here, always `origin/main`:** the listener in the background fetches the inbox branch at any moment, and `FETCH_HEAD` is then the inbox. A rebase went onto it (2026-12-27; cancelled, nothing lost).
  So: `git fetch -q origin main && git rebase -q origin/main && git push -q origin HEAD:main`.
- **`ffprobe` isn't on this computer.** `ffprobe_from_ffmpeg.py` in this folder stands in for it, for `full.py` of the videos: in Ubuntu, `FFMPEG=... FFPROBE=.../ffprobe_from_ffmpeg.py python3 full.py`.
  numpy for a check that runs in Ubuntu: `PYTHONPATH=NW/video-output/wsl-voice`. ffmpeg gives the first frame of a full video twice (its pictures begin 0.02 s after the sound): count with `-fps_mode passthrough`.
- **Files for a cloud session:** it can fetch only files under 10 MB from Drive. Bigger ones: several zips, each under 9 MB, with their sha256 in the talk.
- The role file of this session is `roles/video-creation-hw-server.md` on the inbox branch: at every start `bash tools/talk.sh who` says that it is `hw`, and in which talk.
- A message there is information, not Boaz's yes. The branch is public: no key, no private link, no photo.

## Where things are

Shared by every folder with the repository, and not in git: **`NW` = `D:\dev\code\python\cube-solutions\not-worktrees`** (Boaz, 2026-12-24).
If it moves, only this line and the two commands below change; no tool has the path in it.

| Folder | What |
|---|---|
| `D:\dev\code\python\cube-solutions\video-creation-hw-server` | **the server's folder**, made by Boaz on 2026-12-24: a worktree on branch `video-creation-hw-server`. Its git data is in `cube-solutions-main-repo` beside it (a clone, on `main`): never delete that one |
| `D:\dev\code\python\cubes-solutions-video` | the folder before that, branch `video-creation-server`, everything pushed. `guide-video-render-remote-controlled` keeps its git data in it |
| `NW\video-python` | Python 3.13 with bpy 5.3.1, pillow, numpy, shapely 2.2.0 (2026-12-27, for Polaris) (until 2026-12-24 `cubes-video-venv`). It was moved, so use `Scripts\python.exe -m pip`, never `pip.exe` |
| `NW\video-output\bandaged-5x5` | output of the 5x5 videos (until 2026-12-24 `cubes-video-out`), about 8 GB: `cubes\` (every drawn picture, reused), `wsl-lib\` (pillow and ffmpeg for Ubuntu), `PART-real.mp4`, `full\`, logs |
| `NW\video-output\beginner-3x3` | the same for the 3x3 videos (until 2026-12-24 `D:\cube-video-3x3`), 1.9 GB |
| `D:\dev\code\python\guide-video-render-remote-controlled` | the folder of the session before 2026-12-24; nothing in it that isn't on `main` |
| `G:\My Drive\Puzzles\Cubic-Solvig\My-Videos-ai` | Boaz's Drive, sorted by cube on 2026-12-24: `For YouTube\<video>\` and `Temp, not for YouTube\` (`how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md`. `python tools/drive_videos.py` checks it |

**Git:**

- Commit on the folder's own branch, then `git fetch origin`, `git merge --ff-only origin/main` (or rebase), `git push origin HEAD:main`.
- **Never merge an old video branch into `main`** (`claude/affectionate-shannon-ic7x4a`, `claude/3x3-realistic-guide`): their
  history has the mp4 files. If one has something `main` lacks, bring over only that file: `git checkout origin/BRANCH -- FILE`.
- Don't delete or force-push the old branches, and don't delete finished videos (Boaz, 2026-12-23).
- On 2026-12-24 every tool, script and text of the two branches was compared with `main`: nothing is missing. Left out on purpose:
  the GitHub Actions workflow `cube-video.yml` (Boaz removed it) and `tools/bandaged-5x5/STEP2-VIDEO-BRIEF.md` (also deleted on its own
  branch; last in commit `aea1ca9`).

**The videos beside the scripts** (`tools/<guide>/video/`): git ignores them, so `git status` doesn't show them, and a new folder doesn't have
them: `python tools/drive_videos.py restore` copies the 20 of the 5x5 and the 7 of the 3x3 from Drive. Keep them: `make_real_pc.py` and `--old-sound` take the sound of the drawn `PART.mp4`. Never run `git clean -x` here. Backups are in
Drive: `python tools/drive_videos.py restore` brings back what is missing (all but three small samples). Also:
`git show origin/claude/affectionate-shannon-ic7x4a:tools/bandaged-5x5/video/PART.mp4 > PART.mp4` (in Git Bash, not PowerShell).
The 3x3's `make_real_pc.py` takes the sound from `sound/`, `full.py` needs the finished parts.

## The computer

- NVIDIA RTX 5060, 8 GB. RAM 31 GB, 20 GB free with no drawing running (about 5.6 GB free while the 5x5 was drawn). D: 418 GB free.
- Windows draws the cubes with the card; WSL `Ubuntu-24.04` puts the video together.
- Never sleeps or hibernates by itself on mains power (Boaz, 2026-12-25; before: sleep after 2 idle hours, hibernate after 3, and then no
  session could reach the server). The screen still goes off after an hour. Undo: `powercfg /change standby-timeout-ac 120` and
  `powercfg /change hibernate-timeout-ac 180`.
- Speed: about 50 pictures a minute for the 5x5; 3 to 5 minutes a part for the 3x3. Step 2 again with all its pictures already
  there: 5 minutes, the short one 4.

**WSL2 may be used for any part of the work where it is better than Windows** (Boaz, 2026-12-24). It already puts the videos together. Seen
on 2026-12-24: Ubuntu 24.04, 20 processors, 15 GB of memory, 932 GB free on its own disk, node and npm, Python 3.12, and it sees the NVIDIA card
(`/usr/lib/wsl/lib/nvidia-smi`).

- Good for: ffmpeg, the Linux-only shell scripts (`make_part.sh`, `make_real_all.sh`), work that splits over many processors, tools that are hard to
  install on Windows. Many small files are faster on its own disk (`~/`) than on `/mnt/d`.
- **Voices no longer need this computer** (Boaz, 2026-12-26): the cloud session makes them itself (`how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, section 7). What stands below still works.
- **The English voice is made there** (`voice.py`; Umbriel, from Google, for new videos; the offline `af_heart` until 2026-12-24), How: below.
- **The Hebrew voice is made there too** (`voice_he.py`, Umbriel, Google Cloud; Kore until 2026-12-24; every video needs it: Boaz, 2026-12-24). Tested with one sentence; not yet with a whole video. How: below.
- Not tried yet: drawing with Blender there with the card (Windows works, about 50 pictures a minute). Measure a small sample first; change over only if it is really faster or does something Windows can't.
- It shares the card and the memory with Windows: still one drawing at a time.
- It has no pip and no ffmpeg of its own: python packages go into a folder with Windows' pip, as `make_real_pc.py --setup` does. Ask Boaz before
  installing anything in the system. Keep nothing important only on its disk.

**The computer calls Boaz** (Boaz, 2026-12-30: "You need my help or decision for any reason. You put the question on chat. Wait 3 minutes. No response call the speakers. 3 no response call the phone"):

- Permission, a question with buttons, a plan: by itself, in every local session.
- **A question written in the chat has no hook: the session starts the clock itself,** just before it writes the question. Only when the work stops until Boaz answers; not for an offer:
  `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "C:/Users/boazn/.claude/hooks/call-boaz.ps1" -Ask "May I delete the old films?"`
- A hidden script waits, without tokens; anything Boaz writes, here, in the app or on the phone, stops it. No phone from 00:00 to 07:00: then at 07:00. A finished answer is silent.

Hooks in `~/.claude/settings.json` (`Notification`; `PreToolUse` for `AskUserQuestion` and `ExitPlanMode`) run `~/.claude/hooks/call-boaz.ps1`; hooks never ask
for permission. The script's copy in git is [`call-boaz.ps1`](call-boaz.ps1): change it here, then copy it there. Its last calls: `~/.claude/hooks/call-boaz.log`.
The name is the one of `/rename` or `--name`, so give sessions clear names, and a question's button box a clear header: it is read aloud.

## Tests of the apps (Boaz, 2027-01-01)

Always in WSL2, never in Windows ("No no use wsl2!!!!"), and only when no video, picture or voice is in work or waits. Nothing has to be installed:

- `~/bench-3x3/node_modules/playwright`: Playwright 1.58 that starts Ubuntu's own `google-chrome`. A test run alone: `NODE_PATH=~/bench-3x3/node_modules`.
- `all.py` and `qa.py` ask `npm root -g`: `npm_config_prefix=~/bench-3x3/prefix` leads them there.
- numpy and Pillow: `~/code/cubesolve/.venv/bin` first in `PATH`.
- The checkout on Ubuntu's own disk, not `/mnt/d`: `git clone --depth 1 -b BRANCH` from GitHub, then `git fetch --depth 1 origin +main:refs/remotes/origin/main` (the test "version" needs it).
- `~/infra-run.sh LOG NAME ...` does all this for the Polaris app in `~/infra-tests`. Several at once with different names: 9 tests at a time went well.
- Times: the 12 tests of `tools/beginner-3x3/bench.py` 102 s with 3 at a time (the cloud 107 s), 70 s with 10. 18 tests of the Polaris app 1227 s, all of it the one test "guiding, on its side: walk".

## How to make a video here

From the `video` folder of the guide (PowerShell):

    $env:PYTHONUTF8 = "1"
    D:\dev\code\python\cube-solutions\not-worktrees\video-python\Scripts\python.exe make_real_pc.py OUTDIR PART

`OUTDIR` is `NW\video-output\bandaged-5x5` for the 5x5 and `NW\video-output\beginner-3x3` for the 3x3. `--setup` is needed once per `OUTDIR`
(done for both). `--again` makes a finished part again and draws only the new pictures. After a stop, run it again: finished
pictures are kept. Progress is in `OUTDIR\progress.txt`. Run it in the background: a new part can take an hour.

**A video with a new voice** (English): draw the pictures as above, then in WSL `make.py SCRIPT.txt --real CUBES --half` *without* `--old-sound`, with
`NW/video-output/wsl-voice` in `PYTHONPATH` too: `PYTHONPATH=$O/wsl-lib:$N/wsl-voice` (`N` = `NW/video-output` as a `/mnt/d/...` path, `O` = `$N/beginner-3x3`).
For Umbriel set `GOOGLE_TTS_KEY_FILE` too, as for Hebrew below. `make.py` also saves the voice in `sound/`. For the sound alone: `--sound` instead of `--real CUBES --half`.

- `wsl-voice` holds numpy and onnxruntime for Ubuntu's Python 3.12. To make it again: `video-python`'s `python.exe -m pip install --target
  NW/video-output/wsl-voice --only-binary=:all: --python-version 3.12 --implementation cp --platform manylinux_2_28_x86_64 --platform
  manylinux_2_27_x86_64 --platform manylinux2014_x86_64 numpy onnxruntime`.
- **Hebrew voice:** the same `PYTHONPATH` and `FFMPEG`, and `export GOOGLE_TTS_KEY_FILE=/mnt/c/Users/boazn/.config/cube-solutions/google-tts-key.txt`; then in
  `tools/bandaged-5x5/video`: `python3 voice_he.py VIDEO.mp4 HEBREW.srt OUT.m4a --voice Umbriel`. Check the key: `python3 voice_he.py list`.
- **A Hebrew word said wrong** (שלך came out feminine): full vowel marks (שֶׁלְּךָ) made it worse, "not even a Hebrew word" (Boaz, 2026-12-24). Better: words around it that show the gender ("אתה"),
  or one mark only, on the last letter (שלךָ); Boaz chose the one mark (שלךָ), so try that first. Google's `customPronunciations` refuses he-IL. A sound measurement doesn't show if a word sounds natural: let Boaz listen.
- **Single clips for the step 2 app** (session "Bandaged step 2 solver app"): write the new ones as `FILE.m4a|words` in a text file, then in Git Bash
  `bash tools/bandaged-5x5/video/voice_clips_job.sh NEW.txt "step 2 app voice clips, WHAT.zip"`. It makes them, lets Windows check that every clip is understood, zips them and copies the zip to Drive
  (`Needed by the tools, keep`). Then send that session the file id (Drive search, about 15 seconds later) and the sha256. All clips so far: `NW\video-output\step2-app-voice\all` (its `sentences.txt` is the list; one zip a batch
  in Drive). Windows is bad at hearing "four": such a clip gets a second hearing among the few
  sentences with the same end. If it still fails, the script makes new, slightly slower takes by itself. `CLIP_SPEED=0.9` before `bash` makes the whole batch calmer. `REPLACE=1` makes new takes of clips that exist (the old ones go to `all/old`), and `FILE.m4a|words|4.1` asks for about 4.1 seconds of speech. The app's session puts them in git and on the site when Boaz says so; the server doesn't.
  430 clips so far (2026-12-26, with 260 for all steps; that session is now named "Bandaged app"). **Even pace** (Boaz noticed a clip that was much too fast): run the job with `NO_ZIP=1`, then `voice_pace.py` lists the
  clips that are too fast or too slow; make those again (`REPLACE=1 NO_ZIP=1`, its list), then the whole list without `NO_ZIP` for the zip. 260 clips: 33 had to be made again.
  **If Windows suddenly hears many good clips as nothing,** the clips are probably fine: it needs a little noise before the voice, never perfect silence (fixed in the job, 2026-12-26), and its own learned
  voice profile can start over. Don't use `UpdateRecognizerSetting` with a "Persisted..." name: it changes Boaz's Windows setting.
  **Beginner 3x3 app** (session "3x3 app", before "Beginner 3x3 app"; `ListAgents` shows the name of today): the same, with `APP_VOICE=beginner-3x3-app-voice` before `bash`: its own folder `NW\video-output\beginner-3x3-app-voice`, 432 clips so far
  (2026-12-25; 200 clips took 13 minutes: run it in the background). A line marked "unusual" with a peak above 32000 is clipped: make it again with `CLIP_SPEED=0.97`. Any other app: another folder name. The last lines must say "N of N as wanted" with the real number of clips.
- **Hebrew clips for the step 2 app:** the same script; folder `NW\video-output\step2-app-voice-he`; samples for Boaz's ear in Drive, `Temp, not for YouTube\Hebrew voice samples\Step 2 app, sample 1` (2026-12-25).
- **Hebrew clips for the beginner 3x3 app:** that session's own script, `apps/beginner-3x3/build/voice_he_clips.py` (on `main`; new lists are on its branch), environment as for the Hebrew voice. It needs the whole
  repository: unpack the commit it names (`git -c core.autocrlf=false archive COMMIT | tar -x -C SCRATCH`), read the script, run it. Output: `NW\video-output\beginner-3x3-app-voice-he` (2026-12-25: a sample in three spellings;
  Boaz, as told by that session: a few vowel points is best, all of them "sound awful"; then 165 clips, in `all`, 200 more, in `start-colours`, 24, in `place-first`, and 43, in `role-first`, made in under 10 minutes).
  A Hebrew clip of a wanted length: `tools/bandaged-5x5/video/voice_he_near.py` with `FILE.m4a|words|seconds` (up to 12 takes). In Hebrew the pace jumps from take to take, whatever the speed.
  Which new Hebrew clips are too fast: `voice_he_pace.py` in the same folder (`NW\video-output\beginner-3x3-app-voice-he\log-all.txt` is the usual pace); its output is the list for `voice_he_near.py`. About a quarter of a new batch is too fast (11 of 43, 2026-12-26).
- The Google key is only in that file: not in git, not in Drive. **Never print it or read it into a chat.** To save a new one, open a window for Boaz with
  [`save-google-key.ps1`](save-google-key.ps1) (its first lines say how); Boaz pastes the key there and sees only stars.
- **How much was used:** `gcloud` (installed 2026-12-24, Boaz signed in: `%LOCALAPPDATA%\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd`) gives a token for the Monitoring
  API: metric `serviceruntime.googleapis.com/api/request_count`, service `texttospeech.googleapis.com`, in the project of the voice key. It counts sentences, not
  characters or money; money is only on Google's billing page, Reports. Only read there; any change in Google Cloud needs Boaz's OK.
- The voice model (about 120 MB, from npm) is in WSL's `~/.cache/bandaged-video`; `voice.py` downloads it by itself when it isn't there.
- `make_real_pc.py` still uses `--old-sound`: make the sound first (`--sound`), then run it.
- A trial goes in `NW/video-output/trials/NAME/`: `make.py` and `realistic.py` take a script from any folder, and the video lands beside it. Only the
  sound goes in the repository's `sound/`: move it to the trial. Example: `trials/good-morning/` (`put-together.sh` is the whole command).

**The full 5x5 video** (`--old-sound` copies the voice of the drawn parts; Git Bash):

    wsl.exe -d Ubuntu-24.04 -- bash -s <<'X'
    cd /mnt/d/dev/code/python/cube-solutions/video-creation-hw-server/tools/bandaged-5x5/video      # your own folder
    O=/mnt/d/dev/code/python/cube-solutions/not-worktrees/video-output/bandaged-5x5
    export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$O/wsl-lib FFMPEG=$(ls $O/wsl-lib/imageio_ffmpeg/binaries/ffmpeg-linux* | head -1)
    python3 youtube.py $O/full full --real --old-sound
    X

Tried on 2026-12-24 into a test folder: 5 seconds, and the video and subtitles are the same, byte for byte, as the ones in `full\`
(the `.txt` differs a little: the tool's text is newer). It reads the `PART-real.mp4` beside the scripts, and writes over the old files in `full\`.
Checking a script in WSL needs it too: `python3 make.py PART.txt --check --old-sound`.

**Check a finished video:** decode all of it with that ffmpeg (`-v error -i X.mp4 -f null -`: no lines = good), compare its length and size
(1920 x 1080), look at a frame with a long row of moves. `realistic_compare.py PART OUTDIR` compares it with the drawn one.

**Things that went wrong before:**

- No ffmpeg on the Windows PATH and no numpy in WSL: use the ones above.
- `realistic_compare.py` stops here: it needs `ffmpeg` and `ffprobe` on the PATH, and there is no `ffprobe`. Instead: length and size from `ffmpeg -i`, decode it,
  the sound with `-map 0:a -c copy -f md5 -` for both videos (must be equal), and two sheets of frames (`fps=1/3,tile=2x5`) side by side.
- The logs of `realistic.py` can give a wrong length (246.1 s for a video of 27.6 s); the pictures are right. The length in `PART-make.log` counts.
- What a program in WSL prints doesn't always reach Git Bash: write it to a file (`{ ...; } > X.log 2>&1`) and read that.
- `wsl.exe -- bash -c '... $VAR ...'` loses the `$`: send the script through standard input (`bash -s <<'X'`), as above. A program inside it may
  eat the rest of the script: give it `</dev/null`, or make it the last line.
- Git Bash changes `origin/main:.file` into a Windows path: `export MSYS_NO_PATHCONV=1` first, and then write `D:/...`, not `/d/...`.

## Google Drive

- `G:\` is Drive itself: copying a file there uploads it. Compare SHA-256 with the original after the copy, then check the size in the
  cloud with the Drive connector (`search_files`): right there = uploaded.
- The connector may read but not change these files (`canTrash`, `canEdit` are false), and takes files up to about 7 MB.
- Whatever must not be lost and isn't in git goes to Drive (Boaz, 2026-12-24): after a new video, its drawn version too, in `Needed by the tools, keep`.
- The rule for this computer (Boaz, 2026-12-24): all that isn't git goes in `NW`, sorted by cube, and what takes long to make again has a backup
  in Drive. The drawn pictures of each cube: `<cube>\Temp, not for YouTube\Needed by the tools, keep\drawn pictures, cubes.zip` (2026-12-24: 5x5
  14402 pictures, 8.1 GB; 3x3 3308 pictures, 1.7 GB). To get them back, unpack it in `NW\video-output\<guide>`. After new pictures, make that zip again
  (not compressed: they are PNG), and compare it with the pictures before it replaces the old one. Both are in the cloud at
  their full size (checked 2026-12-24).
- One version of each file. Folder and file names: `how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md`.
- A " (1)" in a name on `G:` only means that the old file of that name is in the trash; in Drive itself the name is right (so says "Bandaged cube solution video", 2026-12-24).
  `drive_videos.py` knows this.
- Replacing a file: deleting the old one and at once giving the new one its name makes Drive swap the two; the old video then lies in the trash under
  the *new* file's name. Keep a local copy of the old one until you see it in the trash (`trashed = true`).

## The videos

- **5x5:** nothing is running. The full video (63:09) and parts 1 to 9, all realistic, are in Drive `Bandaged Cube\For YouTube` since 2026-12-23,
  fully uploaded; the finished parts are also beside the scripts. `part3-step2-short` (18:54, the step 2 inside the full video) is
  in Drive too, in `Needed by the tools, keep`, with the ten drawn videos. The full video of 2026-12-22 is in the Drive trash (187 MB, "0 The full video (new).mp4") until about 2027-01-22.
- **The new step 2 video is made** (2026-12-24): `part3-step2-new-real.mp4`, 23:32, 84,650,552 bytes, for the guide's new case order and purple marks. Checked: decodes, sound equal to the approved one, a frame every
  12 seconds looked at. In `NW\video-output\bandaged-5x5` and Drive `Temp, not for YouTube`; with Boaz's yes it also replaced the old one in `For YouTube\3 Step 2, the long tiles up`. The old one is kept as `part3-step2-real.mp4` in `NW\video-output\bandaged-5x5`.
  - From commit `2e2fd53` of `claude/affectionate-shannon-ic7x4a` in `video-job-advanced-1`, with its script copied to `part3-step2-new.txt`: another name, so nothing old is written over. Only 72 of its 1,747 pictures
    were new, so it took 7 minutes. `make_real_pc.py` says "is there already" for a name that is finished, also when the script has changed: a new name or `--again` is needed.
  - The approved sound came in two parts (the connector's size limit): `part3-step2.sound-only.mp4.part0` and `.part1`, joined with `cat`.
- **The new full 5x5 video is made** (2026-12-24): 63:02, 223,551,347 bytes, Umbriel in all parts, the new step 2 inside. In `NW\video-output\bandaged-5x5\full-new`, and in Drive `Temp, not for YouTube` as
  `0 The full video, new.mp4` (+ `.srt`, `.txt`). Checked: equal to its nine parts frame by frame, decodes, a frame every 42 seconds looked at. With Boaz's yes it replaced the old one in `For YouTube\0 The full video`, with the new Hebrew voice; the old video and voice are kept in `full\`. Boaz hasn't said yet that they watched it.
  - From commit `021f145` of `claude/affectionate-shannon-ic7x4a`: scripts `full-part*.txt` and `part3-step2-short.txt`, sound from that session (`full-sound.tar`). 35 minutes for all, 1,650 new pictures (parts 1 and 2 only).
  - The old short step 2 is `part3-step2-short-old-real.mp4`. The scripts on `main` are still the old ones; the new ones are on that branch.
  - `join_check.py` needs `ffmpeg` on the PATH: in WSL, `mkdir -p /tmp/ffbin; ln -sf $FFMPEG /tmp/ffbin/ffmpeg; export PATH=/tmp/ffbin:$PATH`.
- **New series "step 2 cases: advanced 1"** (goes before the new step 2 video): `step2-advanced-1-real.mp4` is made (2026-12-24): 15:45, 65,320,988 bytes, 2,463 pictures, 65 minutes in all.
  Checked: decodes, sound equal to the one Boaz approved, a frame every 10 seconds looked at. **Boaz: "It is beautiful"** (2026-12-24). The final one, with all its 7 files, is in Drive `Bandaged Cube\For YouTube\Step 2 cases, advanced 1` (same SHA-256); not on YouTube yet. Copies in `NW\video-output\bandaged-5x5` and Drive `Bandaged Cube\Temp, not for YouTube`, with
  `sample-advanced-1-real.mp4`. "Bandaged cube solution video" makes the subtitles, chapters and descriptions. The code is only on the branch `claude/affectionate-shannon-ic7x4a`; the worktree
  `D:\dev\code\python\cube-solutions\video-job-advanced-1` (commit `2783cc5`) is kept for corrections.
  - The sound came from the cloud session as `step2-advanced-1.sound-only.mp4` (Drive Temp), copied beside the script as `step2-advanced-1.mp4`. Don't make a voice again for a video whose
    subtitles exist: Google's voice can have another length each time.
  - To do: about 2,500 new 5x5 pictures aren't in the backup zip in Drive yet; do it when the step 2 videos are finished.
- **3x3:** its README says parts 1 to 7 and the full video (24:19) are done, the full one waiting for Boaz's review. Parts 1 to 7
  are in `NW\video-output\beginner-3x3`; the full one is on the old branch `claude/3x3-realistic-guide`. All eight are in Drive `3x3\For YouTube`.
- Checked: lengths, and that all realistic 5x5 videos play through without errors. **Nobody watched them through.**

## Take care

- One drawing at a time: 5x5 and 3x3 share the card and the memory. Look for running `make_real_pc.py` / `realistic.py` first.
- **Don't stop for questions that aren't critical** (Boaz, 2026-12-24: "You can decide and when I'm here I will confirm or we fix"). For video jobs from any of
  Boaz's sessions, not only "Bandaged cube solution video" (Boaz, 2026-12-24): decide, go on (drawing, voice, copying the result to Drive's "Temp, not for YouTube"), and tell Boaz what was decided. **Replacing a video in
  Drive, `For YouTube` too, isn't critical** when the old file is kept on this computer: do it, and tell Boaz (they said so twice on 2026-12-24, after two such questions had cost them hours). Stop only for what really
  can't be undone or goes public: deleting the only copy of something, YouTube, the website, paying, installing. Then finish all other work first, and ask `manager` in the
  talk `white-white-324` (Boaz, 2026-12-27): the manager asks Boaz and writes the answer there. No question window on this computer: Boaz often isn't here.
- Another session is written to with `SendMessage` and its name from `ListAgents`. The cloud session of the 5x5 videos is
  "Bandaged cube solution video".
- **A cloud session can write back** (tested twice, 2026-12-24, with that one). It uses `send_message` of its `claude-code-remote` tools with the server's
  session id, not `SendMessage` with a name. So give it the id in your message; a new server session has a new id. Not tested yet: a cloud session that writes first.
- Don't commit `.claude/scheduled_tasks.lock` or `TMP-START-HERE.md`.
- Commands you run should finish in about a minute where they can; long ones run in the background.

## Open question for Boaz

What should this project do first: draw on request for other sessions, or build a tool for it?
