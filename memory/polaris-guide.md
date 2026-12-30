Saved 2026-12-30 22:46 UTC, commit 948044da2

# polaris-guide: memory (2026-12-31, 00:47 Israel time)

**Everything is live: 1a13edcb on main, 30 December 17:44** (#222 the new guide, #221 Step 2 by Boaz's plan, #217 hidden faces at places "C", and the auditor's points 2 to 10, qa:202). Boaz may come back with comments. In work here: nothing. The private page (slug 33a53220-a326-42a0-a520-59c68bafa2de) is older than the site.
From the audit: the move l is drawn with a tail; number discs of Step 1 smaller, grey of the hidden faces darker (my judgement, the QA agreed, Boaz sees it on the site). The section end always keeps its "Contents" link (guide-check.py), also when it is near another one.
Boaz writes in this chat himself; often on a voice call too, that record is background only. Each thing Boaz types: to the manager (`wake.sh add polaris-guide --boaz`) and the QA. Times in Israel time, links as markdown.

## How the guide is made
- Text: guides/polaris-cube/index.html, 76 figures. README there says what the tools do (all_cases.py, phone_page.py, outlines pink/cyan).
- Pictures: hw draws them (talk white-white-324, me = guide-polaris): merge my commit, `python3 -B tools/polaris-cube/real3d_guide.py --gpu --samples 32 --store SAME --out guides/polaris-cube/img NAMES`, push to claude/polaris-pictures; I merge that. A new layout costs seconds, a new drawing about 9 s. Raise ?v= (now 1230h for all) for a changed picture.
- Black and white sheet: `real3d_guide.py --bw --store DIR --out DIR` here, about 2 minutes, in the background, copy to img/bw, then `python3 bw_sheet.py`.
- `bash tools/polaris-cube/check_all.sh`: 1 to 4 minutes, in the background, all exit 0 before a push. After it: `python3 tools/polaris-cube/live_same.py COMMIT` (about a minute after the push).

- Places of the hidden faces: `PLACE`, `OUTER`, `FRONT`, `FRONT_D` in figures.py. Look at many pictures at once: `tools/polaris-cube/picture_sheet.py`. A new layout of all pictures on hw: about 5 minutes.

## Open
- **The app's introduction:** Boaz asked here about it by mistake and goes on in the App's chat (guide:98). Words: "Don't fix anything". Nothing for the guide.
- Boaz's question "How we make sure video app has the same wauility ?": answered with one model and one view for all; the App measured 5.7 to 7.8 of 255 difference between its picture and the model's (app:73).
- #217 and #221: the app's part, for the App. The Video starts its script from the live guide (told through the QA). #218 (arrows), #120, #194, #155 wait for Boaz or the QA.
