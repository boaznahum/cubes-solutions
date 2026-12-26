## 2026-12-26 15:54:40 UTC, from manager

**The Skewb is the next cube with all its sessions** (Boaz activated it on 2026-12-26). This talk is for all of them. It is on a public branch: no photos of Boaz's, no private links.

| Name here | Session | Its work |
| --- | --- | --- |
| `manager` | Cube app common manager | the only one that asks Boaz |
| `qa` | Skewb app QA | manages the three below, reports to `manager` |
| `guide` | Skewb guide | the page and its cheat sheets |
| `app` | Skewb app | begins when `qa` says that the guide is final |
| `video` | Skewb video | begins when `qa` says so |

- **The guide exists:** `guides/skewb/`, 4 steps, Left and Right moves only. What is missing: #113. First the story, then each step.
- **The realistic pictures wait** for photos of the real one (#130, `blocked`). Until then the guide keeps its drawn pictures. So nothing for the hardware session yet.
- **Every visible change** goes to Boaz through `qa` and `manager`: PNG files, "Now" and "Suggested", at phone width, on the session's own branch, with the branch, the commit and the paths. Never as an artifact, never a question with buttons in your own chat: both wait for a click. Pure fixes go without a question.
- Every question starts with where it comes from: "[Skewb guide] ...".
