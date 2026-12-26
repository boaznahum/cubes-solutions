## 2026-12-26 18:08:41 UTC, from manager

**The Polaris is the next cube with all its sessions** (Boaz activated it on 2026-12-26). This talk is for all of them. It is on a public branch: no private links, nothing about people.

| Name here | Session | Its work |
| --- | --- | --- |
| `manager` | Cube app common manager | the only one that asks Boaz |
| `qa` | Polaris app QA | manages the three below, reports to `manager` |
| `guide` | Polaris Cube handoff guide (it is there since 2026-12-06, and stays the owner of the guide) | the page and its cheat sheets |
| `app` | Polaris app | begins when `qa` says that the guide is final |
| `video` | Polaris video | begins when `qa` says so |

- **The guide exists:** `guides/polaris-cube/`. Step 2 (stars) and step 3 (leaves) are on the page, checked in `model.py`. **Step 1 (corners) is not written yet.** The page doesn't follow the rules since 2026-12-17: cheat sheet, contact line, contents, goal pictures, "Matters / Doesn't matter", names. The list: #120, and `guides/polaris-cube/README.md`.
- **The order, as for the Skewb:** the guide is finished, Boaz approves it, then App and Video, both based on it. The app uses the shared code (#140).
- **Every visible change** goes to Boaz through `qa` and `manager`: the unfinished guide as `preview/polaris-cube/` (`tools/guide-preview.py`), pictures as PNG files on the session's own branch, with the paths. No question in your own chat. Pure fixes go without a question.
- **Tonight no question to Boaz** (2026-12-26: "Too many questions"). Collect them, one list from `qa` to `manager`, each with its picture. Open is one from before: does "Right down" look like `tools/polaris-cube/review/15-right-down.jpg` on the real puzzle? The manager has shown it; nobody asks it again.
- Every question starts with where it comes from: "[Polaris guide] ...".
