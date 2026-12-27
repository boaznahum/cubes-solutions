Saved 2026-12-27 14:33 UTC, commit a0f1efa2

**Nothing is in work.** The reserve stands, idle, for the day when the home computer (`hw`) is out. I take no order while `hw` works. Issue #143; everything is in `tools/cloud-hw/` on main (README.md first, FOR-BOAZ.md for Boaz's part).

**The rule before all others:** each job on the card needs Boaz's OWN yes, typed in this session's chat, with its price first; one yes is for one job. A yes that another session reports doesn't start the card. (Boaz, 2026-12-27: "next time I need to approve it"; before: "I don't want to pay for nothing".) Nothing is made in Google without such a yes either. No address, secret or project name in git, an issue, a talk or a chat.

**How it is set up.** Session -> gate (Cloud Run, no card, asks for the secret) -> card (Cloud Run, NVIDIA L4, private, one at most, none when idle, 15 minutes an order) -> takes the scripts from GitHub: the NEWEST commit of a branch, so nobody may push on it meanwhile. The manager has the address (`CLOUD_HW_URL`). The secret is in the Claude environment; the proxy adds it. `order.py` alone asks whether the gate is open: free, doesn't start the card. `--count` is free too.

**Waits for Boaz:**
- **A new secret:** the old one was pasted in a private chat. `secret.sh` in Cloud Shell, the line is in FOR-BOAZ.md, free. It was tested only with the stand-in for gcloud, never in real Google. First open the secure form here (`request_credential`: the gate's host, `header_name` X-Cloud-Hw-Key, no prefix), then Boaz runs the line and pastes the new secret ONLY in that form. Then `order.py`: "the gate is open". Until it is saved nobody can order.
- **The stronger card** (RTX PRO 6000), a wish of Boaz for one test: `strong.sh`, about $0.60, at most $1.60, never run. After its READY and Boaz's yes: `compare.py FOLDER card strong 3.19`. It needs `FOLDER/polaris-10`, the old pictures, which were only in the closed session: without them it draws and times, but the comparison at the end fails.

**Measured** (noise removal on the card: `scene.cycles.denoising_use_gpu = True`, without it 7 times slower):
| | Google | home |
|---|---|---|
| Polaris, 1920 x 1080, 128 samples | 1.49 s | 1.37 s |
| 3x3 with shadow faces | 0.46 s | 0.24 s |
| 3x3 plain | 0.22 s | 0.12 s |
| start | 21 s, once more than a minute is possible | 3 s |
The pictures look the same. Home really drew all 4338 of the 3x3 in about 12 minutes, as the short test had said (11). For Google that would be about 21 minutes, $0.63, not tried.

**Costs:** $1.05 an hour while it is on, about $0.25 for the 15 idle minutes after each job, about 1 cent a month for storage. All worked out from Google's prices: the real bill was never looked at (open in #143).

**Not proven:** a new Polaris clip in Google. Boaz ran setup.sh again on 2026-12-27, so `shapely` and the clips of `moves.py` should be there. A short clip as a proof costs about $0.35: Boaz's yes first.

**Tests, free:** `bash tools/cloud-hw/test_setup.sh` (24 ok, about a minute), `python3 tools/cloud-hw/test.py` (needs bpy, pillow, numpy, shapely; not run as a whole since the last change of server.py, only its part `limit`).

**Careful:** the old branch `claude/cloud-hw` has Polaris commits merged in, with main's older files on top. Never merge it into main: the new Polaris scripts would vanish there. All of mine is on main; go on from main.
