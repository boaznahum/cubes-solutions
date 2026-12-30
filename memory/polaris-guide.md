Saved 2026-12-30 09:51 UTC, commit cfa2b76d

# polaris-guide: memory (2026-12-30, 09:40 Israel time)

**The whole new guide is live (#222), Step 2 new by Boaz's plan (#221): cfa2b76d on main, 30 December 11:51, Boaz: "Clear, go live".** Boaz reads it now and will come back with comments. The App builds its Step 2 from it (Boaz: "i want the app to continue and go live"). In work here: nothing. Private page: slug 33a53220-a326-42a0-a520-59c68bafa2de, version 1798621367-9f16.
Boaz writes in this chat himself; often on a voice call too, that record is background only. Each thing Boaz types: to the manager (`wake.sh add polaris-guide --boaz`) and the QA. Times in Israel time, links as markdown.

## How the guide is made
- Text: guides/polaris-cube/index.html, 75 figures. README there says what the tools do (all_cases.py, phone_page.py, outlines pink/cyan).
- Pictures: hw draws them (talk white-white-324, me = guide-polaris): merge my commit, `python3 -B tools/polaris-cube/real3d_guide.py --gpu --samples 32 --store SAME --out guides/polaris-cube/img NAMES`, push to claude/polaris-pictures; I merge that. A new layout costs seconds, a new drawing about 9 s. Raise ?v= (now 1230e) for a changed picture.
- Black and white sheet: `real3d_guide.py --bw --store DIR --out DIR` here, about 2 minutes, in the background, copy to img/bw, then `python3 bw_sheet.py`.
- `bash tools/polaris-cube/check_all.sh`: 1 to 4 minutes, in the background, all exit 0 before a push.

## Open
- Boaz's question "How we make sure video app has the same wauility ?": answered with one model and one view for all; the App measured 5.7 to 7.8 of 255 difference between its picture and the model's (app:73).
- #217 and #221: the app's part, for the App. The Video starts its script from the live guide (told through the QA). #218 (arrows), #120, #194, #155 wait for Boaz or the QA.
