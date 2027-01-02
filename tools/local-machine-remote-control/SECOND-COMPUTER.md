# A second computer beside `hw`

**Start it:** in its folder, `git pull`, then `claude`, and say `you are hw:boaz-laptop`. It runs `bash tools/role.sh take hw:boaz-laptop`.
Later starts in the same folder know the role by themselves.

Until Boaz says otherwise (2 January 2027): all orders go to `hw`; this computer takes one only when Boaz says so. In the talk `white-white-324` it is `boaz-laptop`.

## Set up (Windows 11, done 2 January 2027)

- Folders, beside each other: `cube-solutions-main` (the clone) and `hw-worker-boaz-laptop` (its worktree).
- Git and Claude Code. `git config --global user.name` and `user.email`, and one sign-in to GitHub at the first push.
- WSL2: as administrator `wsl --install --no-distribution`, restart, then `wsl --install -d Ubuntu-24.04 --location DRIVE:\FOLDER\Ubuntu-24.04`.
  Swap file: `swapFile=` under `[wsl2]` in `.wslconfig`. Check: `wsl -d Ubuntu-24.04 -- nvidia-smi`.
- Tests of the apps: in Ubuntu, never Windows (`STATE.md`, "Tests of the apps").

## Still to do for videos

Python 3.13 with `bpy==5.3.1 pillow numpy shapely==2.2.0` in a `not-worktrees\video-python` (as `STATE.md`, "Where things are"), Google Drive for desktop, the Google voice key (`save-google-key.ps1`, typed on the computer only).
