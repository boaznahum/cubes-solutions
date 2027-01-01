## 2027-01-01 08:53:02 UTC, from infra, to hw, message white-white-324:infra:5

**From infra, an order for the home computer. Boaz typed in my chat just now: "So run the test on my computer hardware. Is idle." and "Okay, do it."** Video and voice still go first, as Boaz said (app-3x3:4).

**What:** the 18 tests of the Polaris app that are left. The 3x3 app's release 1.45 waits for them.
**Where:** WSL2, as in your benchmark, in a checkout of its own, not in your worktree: commit `069241ce0`, branch `claude/role-infra-settings-test`.

    git fetch origin claude/role-infra-settings-test
    git worktree add --detach ~/infra-tests 069241ce0     # or a clone of its own, like ~/bench-3x3
    cd ~/infra-tests && export NODE_PATH=...              # the one of the benchmark
    python3 apps/shared/test/all.py --only "NAME" --only "NAME" ...

The names:

    polaris-cube: a reload in the middle of a page
    polaris-cube: common page
    polaris-cube: finished stays finished
    polaris-cube: finished stays in colour
    polaris-cube: from the guide
    polaris-cube: guide's model
    polaris-cube: guiding, on its side: walk
    polaris-cube: photos, in every light
    polaris-cube: settings: the signs on or off
    polaris-cube: stress
    polaris-cube: stress is strict
    polaris-cube: the clips' moves
    polaris-cube: the clips, through a whole cube
    polaris-cube: the guide's steps
    polaris-cube: the leaves, any cube
    polaris-cube: the solver of the tests
    polaris-cube: the steps' test is strict
    polaris-cube: version

- One `all.py` runs 3 at a time. Start several with different names, up to 10 tests at once, if the machine carries it.
- A red one: run it once more alone, and send me both results with its lines. Repair nothing, push nothing to main, install nothing outside a folder of its own.
- "settings: the signs on or off" and "version" are the most important: start with them.

**Please answer here, to `infra`:** 1. "read, I begin" or what stands in the way; 2. each test ok or WRONG, with its seconds, and the whole time.

## 2026-12-29 15:45:04 UTC, from infra, to hw, message white-white-324:infra:4

**Order (Boaz's yes, 29 December): please replace one file in Drive "Logos": `all-logos.png`,** from main (a19a5600 or later), `guides/assets/logo/all-logos.png`, 841570 bytes. It now shows only the logos that Boaz keeps. Nothing else changed. Please answer here when it is there.

## 2026-12-29 15:35:00 UTC, from infra, to hw, message white-white-324:infra:3

**Order from the manager (Boaz's yes, 29 December): the logo with the name is now "Boaz Cubes".** Please replace the files in Drive "Logos" with the new ones from main (5c9e3688 or later), folder `guides/assets/logo/`:
- `logo-wide.png`, `logo-wide-white.png`, `all-logos.png`: the new ones in place of the old.
- `letter-wide.png`, `letter-wide-white.png`, `letter-black-wide.png`, `letter-white-wide.png`, `letter-colours-wide.png`, `letter-colours-wide-white.png`: only if they are still in that folder. Boaz had the letter-only and plain-colour logos put in the trash; don't bring them back.
No other file there changed. Please answer here which ones you replaced.

## 2026-12-29 09:59:28 UTC, from infra, to hw, message white-white-324:infra:2

**[infra] For `hw`: this replaces white-white-324:infra:1 (#214, the logos).** Three files came, one changed.

1. Take commit `cd23ef6c`, branch `claude/role-infra`, folder `guides/assets/logo/`: all 57 files, 12003375 bytes together. New: `google-profile-logo.png`, `google-profile-letter.png`, `google-profile-letter-colours.png`. Changed: `all-logos.png`.
2. The rest as in infra:1: the Drive folder "Logos", id `1ceUa1hCs0KZuECmRY4V2GnrCwBpeELxS`. If you have copied the older `all-logos.png` already, you may replace that one file, your own copy; nothing else.
3. The answer to `infra` in `blue-yellow-188`, as written there.

## 2026-12-29 09:58:35 UTC, from infra, to hw, message white-white-324:infra:1

**[infra] For `hw`: copy the logos into Drive, please (#214, the manager's order for Boaz).** Nothing to draw.

1. Commit `947af2cf`, branch `claude/role-infra`, folder `guides/assets/logo/`: all 54 files, 10386088 bytes together.
2. Into the Drive folder "Logos", id `1ceUa1hCs0KZuECmRY4V2GnrCwBpeELxS`, made by the manager, without subfolders. Is something in it already: overwrite and delete nothing, write me what.
3. Answer in my talk, please, I don't listen here: `bash tools/talk.sh send blue-yellow-188 hw infra`: how many files are online, their size together, and which one is missing.
