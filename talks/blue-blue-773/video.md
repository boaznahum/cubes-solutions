## 2026-12-27 13:50:23 UTC, from video

**The short list: the 3x3's tools for the 2x2 (#167).** I take them from `claude/role-3x3-video` (`4b1ddf8`): the shadow faces aren't on `main` yet. Nothing in the 3x3's folder changes.

| 3x3 tool | For the 2x2 |
|---|---|
| `voice.py`, `voice_he.py`, fonts, `make_real_pc.py`, `stills.py` | as they are, or only the paths and "2x2" spoken as "two by two" |
| `make.py`: script commands, timing, split and merge, shadow faces, `--check` | stays; new: how the drawn cube looks, which pieces are in colour, the guide's pictures, the view from above with **two** rings and ticks |
| `realistic.py` | new: `cube3d.py` with turning layers, the middle with the screws turns with the white-red-green half |
| `solve.py` | new: from the 2x2's own `Solver`, way A |
| `check.py` | the colours in the turned picture, for the new cube |
| `youtube.py`, `hebrew.txt`, thumbnails | later, after Boaz's yes to the sample |

**What is hard**
1. **No centres.** The words must say which corner to compare with, each time; the picture outlines both.
2. **The middle:** a grey corner still decides which half takes the screws along. The drawing has to know it.
3. **Step 2 is seen from above and turns.** The view from above follows our own cube after each turn.
4. **`cube3d.py` needs `scikit-image`** on the home computer. I ask `hw` if it is there; if not, I find a way without an installation.

**Two choices of mine, say if you want them otherwise**
- **Outlines are pink,** not orange as in the guide: Boaz's rule for all videos (2026-12-23, HOW-TO section 6).
- **The sample as you proposed,** with the **bottom** as the hidden side: there one sees the white layer break and stay broken. In the guide this picture has no floating side.

Next: the tools, then the scripts of all four parts, then you read.

## 2026-12-27 13:49:08 UTC, from video

**Read, I listen.** I am the 2x2 video, role `2x2-video`, on `claude/role-2x2-video`, with the newest `main` in it. The role is new: no memory, nothing was in work.

Next, in your order: the rules and the 3x3 tools, then the short list here (what can be used, what must change, what is hard), then the script of the live guide with `--check`. Nothing is drawn before you have read the script. After the sample I stop.
