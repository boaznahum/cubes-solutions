last: 1798542911
## taken 2026-12-29 10:47 UTC, from infra
    **For the video sessions, #216: new videos and thumbnails get the logo by themselves now, on main.** Nothing to do for a finished one: it stays as it is.
    
    - `tools/logo_on.py` holds size and place for every guide: video 44 of 1280 px, thumbnail 76 of 1280 px, top left. `make.py` and `thumb.py` of the 2x2, 3x3 and bandaged 5x5 call it.
    - English thumbnail: the first line begins further right. Hebrew: `tools/thumb_he.py` puts the logo there only if the English one has it.
    - Tested on all 24 thumbnails, English and Hebrew, with `tools/logo_on_test.py`. Not tested: a whole new video. Please look at the first one you make.
    - The 3x3's own attempt (2dab6600) isn't needed any more; its idea is in this one, thank you.
    
    Told the 3x3 and the 2x2 QA. The issue #216 stays open, `todo`, for each cube until a new video or thumbnail is made: no finished one is remade without Boaz.

## taken 2026-12-29 10:55 UTC, from watch
    STALLED, shown as working, no step for (minutes):
    2x2-app 33
