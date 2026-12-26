# Cloud hardware: the reserve for the computer at home (#143)

If the computer at home fails, a machine with an NVIDIA L4 in Google Cloud draws the cube pictures of the videos. While the home computer works, it does the work.

**State, 2026-12-26: it works.** Boaz has set it up ([FOR-BOAZ.md](FOR-BOAZ.md)), and the first 23 pictures came. It is about 3 times slower than home, so it is only for the day when the home computer is out. Each use needs Boaz's yes in the session's own chat, because it costs.

| The speed test, 2026-12-26 | Google, L4 | Home, RTX 5060 |
| --- | --- | --- |
| A Polaris picture, 1920 x 1080, 128 samples | 10.6 s with one Blender; three at once gain almost nothing | 3.2 s |
| A clip of 750 such pictures | about 2 hours, about $2.35 | 40 minutes |
| From zero to the first picture (3x3) | 23 s | |
| The test itself, 4.3 minutes of work | about $0.34, estimated with 15 idle minutes | |

The same picture from Google and from a processor look the same (largest difference 14 of 255).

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
| `compare.py`, `video/` | the speed test, cloud against home, with 22 pictures of the Polaris clip: about 35 cents |
| `test.py`, `test_setup.sh` | the tests, without a card and without Google |

## When the home computer is out

Only after the manager says so. Needs `CLOUD_HW_URL` and the network secret (below), Python with pillow, and the branch pushed.

    python3 tools/cloud-hw/order.py                                          # "the gate is open"
    python3 tools/cloud-hw/order.py bandaged-5x5 part3-step2 CUBES --count   # how many are missing; costs nothing
    python3 tools/cloud-hw/order.py bandaged-5x5 part3-step2 CUBES           # draws them, at most 60 minutes at a time
    cd tools/bandaged-5x5/video && python3 make.py part3-step2.txt --real CUBES --half --old-sound

First unpack the pictures that are already drawn (`cubes.zip` in Drive, `HOW-TO-MAKE-A-GUIDE.md`, section 8), or everything is drawn again. `--old-sound` needs the drawn video or `sound/`, as at home.

## After Boaz's setup

1. The address: `update_environment`, variable `CLOUD_HW_URL=https://ADDRESS`. Not in git and not in a talk.
2. The secret: `request_credential` for that address, `header_name` `X-Cloud-Hw-Key`, no prefix.
3. `order.py`, then `order.py beginner-3x3 sample-step2 CUBES --limit 1`: look at the picture beside one from home. Write the time and the real cost in #143.
4. A short clip.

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

- The Polaris clips have scripts of their own (`clip.py`, `moves.py`) and no `realistic.py`. `video/realistic.py` is a bridge for the speed test only; `order.py` can't draw a whole Polaris clip yet.

## Tests

    pip install bpy==5.3.1 pillow numpy                # Python 3.13
    python3 tools/cloud-hw/test.py                     # about a minute; the branch must be pushed
    bash tools/cloud-hw/test_setup.sh                  # half a minute; needs gcloud, reaches no network

Tried on 2026-12-26: both; the image, built on Ubuntu instead of Debian because Debian's packages can't be reached from here, drew a picture; a 3-second clip from drawing to `make.py`.
