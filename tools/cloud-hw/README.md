# Cloud hardware: the reserve for the computer at home (#143)

If the computer at home fails, a machine with an NVIDIA L4 in Google Cloud draws the cube pictures of the videos. While the home computer works, it does the work.

**State, 2026-12-26: it exists in Google, and it works.** Boaz set it up that evening ([FOR-BOAZ.md](FOR-BOAZ.md)). With the noise removal on the card it is about as fast as home; without it, 3 times slower. Boaz's decision: "we'll use the cloud only in case the machine go to sleep or something."

| The speed test, 2026-12-26 | Google, L4 | Home, RTX 5060 |
| --- | --- | --- |
| A Polaris picture, 1920 x 1080, 128 samples | **1.5 s with the noise removal on the card**; 10.6 s without | **1.4 s with it** (measured on other pictures of the same puzzle); 3.2 s without |
| A clip of 750 such pictures | about 19 minutes, about $0.60; without about 2 hours, about $2.35 | about 17 minutes; without 40 |
| From zero to the first picture (3x3) | 23 s | |
| The test itself, 4.3 minutes of work | about $0.34, estimated with 15 idle minutes | |

The same picture from Google and from a processor look the same (largest difference 14 of 255).

**The setting: `scene.cycles.denoising_use_gpu = True`.** After drawing, Blender takes the noise out of each picture, by default with the processors, and the cloud machine has only 4. On the card that goes from 10.6 to 1.5 seconds a picture, and the look is the same: the largest difference in 10 pictures is 2 of 255. The Polaris has this line since 2026-12-27 (`real3d.py`, `graphics_card()`, on the branch `claude/polaris-video`). The new 3x3 videos have it too (`claude/role-3x3-video`), and `bandaged-5x5/video/real3d.py`.

## How it works

    Claude session  --secret-->  gate (Cloud Run, no card)  --Google's own pass-->  card (Cloud Run, L4, private)  -->  GitHub

- **The order** has a branch, its newest commit, a guide, a script and names of pictures. The card takes the scripts from GitHub, so a new script needs no new setup. It draws with the guide's own `realistic.py`, three Blenders at once.
- **The answer** is a tar file that grows with each picture. A line that is cut loses nothing: `order.py` asks again for what is missing.
- **Why a gate:** the card's address alone would be enough for any robot on the internet to start it, and each start costs. The gate costs nothing to speak of, and nobody else can reach the card.
- **Only the pictures are made there.** The rest (`make.py`, ffmpeg) needs no card and runs in the Claude session, free. The guides' pictures (`real3d_guide.py`) never used the card.
- **No key that can make machines is outside Google.** The secret can only order pictures. The machine that runs the scripts has no rights in Google.

| File | What |
| --- | --- |
| `setup.sh`, `remove.sh` | Boaz runs them in Google Cloud Shell: make everything, take everything away |
| `order.py` | the session orders pictures |
| `gate.py`, `server.py`, `pictures.py`, `Dockerfile`, `build.yaml` | what runs in Google |
| `vm.sh` | the second way, a normal machine that deletes itself: only if the card doesn't work in Cloud Run |
| `strong.sh` | one test of a stronger card, RTX PRO 6000 (about $3.19 an hour), through the same gate; it takes the card away again by itself. `strong.sh off`: takes it away now. Not run yet |
| `compare.py`, `video/` | the speed test, cloud against home; only on the branch `claude/cloud-hw`, because it needs the Polaris clips |
| `test.py`, `test_setup.sh` | the tests, without a card and without Google |

## When the home computer doesn't answer

1. **The manager says that it is out,** and gives the order to the session "Cloud hardware (reserve)" (`cloud` in the talk `white-white-324`; role file `roles/claude/cloud-hw.md`). Nobody else starts the card.
2. That session has the branch pushed, Python with pillow, and `CLOUD_HW_URL`. The address is not in git: the manager has it. The secret is in the Claude environment already.
3. `--count` (free) says how many pictures are missing. **The price:** pictures x seconds a picture, at $1.05 an hour, and about 25 cents for the idle minutes after it. A Polaris picture takes 1.5 seconds with `denoising_use_gpu`, 10.6 without. The 3x3 with it (2026-12-27, 27 pictures, a rough number): 0.46 seconds with shadow faces, 0.22 without, at home 0.24 and 0.12; the pictures look the same. The 5x5 is not measured.
4. **Boaz says yes to that price in that session's own chat.** A yes that comes through the manager is not enough: the session's safety check blocks the start (seen 2026-12-26).
5. Draw, then put the video together in the session:

```
python3 tools/cloud-hw/order.py                                          # "the gate is open"
python3 tools/cloud-hw/order.py bandaged-5x5 part3-step2 CUBES --count   # how many are missing; costs nothing
python3 tools/cloud-hw/order.py bandaged-5x5 part3-step2 CUBES           # draws them, at most 60 minutes at a time
cd tools/bandaged-5x5/video && python3 make.py part3-step2.txt --real CUBES --half --old-sound
```

A clip of the Polaris, from its `moves.py`: the clip's name, a new, empty folder, the width and the samples. The branch needs both the clip and `tools/cloud-hw/` of `main`. The clip is checked against `model.py` before anything is ordered, and a folder with pictures of another clip, size or script is refused.

```
python3 tools/cloud-hw/order.py polaris-cube stars FRAMES_DIR --size 1920 128 --count
python3 tools/cloud-hw/order.py polaris-cube stars FRAMES_DIR --size 1920 128
python3 tools/polaris-cube/video/moves.py stars FRAMES_DIR --join OUT.mp4
```

First unpack the pictures that are already drawn (`cubes.zip` in Drive, `how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md`), or everything is drawn again. `--old-sound` needs the drawn video or `sound/`, as at home.

## After a new setup

Only if `setup.sh` was run again for a new project: the address goes to the manager in a direct message, never in git, an issue or a talk. The secret is saved with `request_credential` for that address, `header_name` `X-Cloud-Hw-Key`, no prefix. Then `order.py` alone must say "the gate is open". Somebody saw the secret: `secret.sh` makes a new one (FOR-BOAZ.md), then the same form.

## Limits, all in `setup.sh`

One machine at most, none when idle. An order draws for 15 minutes and is cut at 20. `order.py` stops after 60 minutes. The budget alarm (20 a month) comes before the machine; it warns and stops nothing. The worst case, a session that orders all day: about $25 a day.

## What is known, and what isn't (2026-12-26; docs.cloud.google.com can't be opened from the cloud session)

- **From Google's price page:** L4 $0.0001867, a processor $0.000018, a GB of memory $0.000002, each a second. With 4 processors and 16 GB: **$1.05 an hour** (the $0.67 is the card alone).
- **From gcloud itself:** the card needs at least 4 processors and 16 GB. Every flag of the scripts exists.
- **From search results that quote Google:** an order may last 60 minutes at most; NVIDIA driver 580 in Cloud Run (Blender 5.3 needs 575 for OptiX); 3 cards of quota by itself at the first setup in a region.
- **Seen in the test:** Blender finds the L4 in Cloud Run, with OptiX; Google gave the new project a card at once, in the first region.
- **NOT confirmed:**
  - How long the idle machine is still paid: 10 to 15 minutes, by others' measurements.
  - The real cost of the test: on Google's billing page, about a day later.
  - The speed for the 5x5 and 3x3 videos, whose pictures are smaller.
  - Storage: the image is 0.63 GB; from memory, 0.5 GB is free and the rest $0.10 a GB a month.
  - `vm.sh` was never run in Google. It also needs a quota that is 0 in a new project.

## Not yet

- **Not proven yet:** a new Polaris picture in Google. Boaz ran `setup.sh` again on 2026-12-27, so the Python package `shapely` and the clips of `moves.py` should be there.
- **Whole Polaris clips** (`moves.py`) can be ordered since 2026-12-27, tried here without a card: a clip of 145 tiny pictures, from the order to the mp4. Google needs the new program for them, the same `setup.sh` run as above. `clip.py` can't be ordered; its clip is `corner` in `moves.py`.

## Tests

    pip install bpy==5.3.1 pillow numpy                # Python 3.13
    python3 tools/cloud-hw/test.py                     # about a minute; the branch must be pushed
    bash tools/cloud-hw/test_setup.sh                  # half a minute; needs gcloud, reaches no network

Tried on 2026-12-26: both; the image, built on Ubuntu instead of Debian because Debian's packages can't be reached from here, drew a picture; a 3-second clip from drawing to `make.py`.
