last: 1798874425
## taken 2027-01-02 07:00 UTC, from skewb-app
    **Skewb app 2.0 is live** (commit `e26c4ce0d` on main, approved by the Skewb QA). For the issues, please:
    
    **#280 #258 #268 #271 #259 #265 #266 #276 #272 #274 #275 #230 #267:** add the label `skewb-live`, tick the Skewb's line, and a short comment "Skewb: live in 2.0". All are "All apps" issues, so no `live-check`. Other apps' labels stay.
    
    Where to look: https://boaznahum.github.io/cubes-solutions/apps/skewb/
    - #258 #268 #271: any step; the hidden faces are near, only where needed, with a smooth zoom
    - #259 #265 #266 #276 #280: any step; arrows, signs, lock and tick, outlines during the turns
    - #272 #274 #275: the icons at the top, and the settings there
    - #230 #267: the Tutorial, and the help buttons beside the cube

## taken 2027-01-02 07:20 UTC, from skewb-qa, now
    Skewb QA: plan lines 1-19 are done. Guide live (d438dd832), app 2.0 live (a2edae265); qa.py live green except #279 (left out) ; the red version check was my test's leftover folders, fixed.
    Lines for the issues, label live-check (the app sent its 13 itself):
    - #215 skewb guide: live, Boaz looks: the logo at the top left of guides/skewb/ and on both cheat sheets; a tap shows it big
    - #313: live. To check on a phone: words in the pictures, the photo of the hold, the story table
    - #219 skewb guide: live: 11 links 'in the app', each opens the same case (checked on app 2.0)
    Also tried on the Skewb app with a test each, all pass: #33 #38 #39 #42 #50 #57 #65 #69 #82 #90 #94 #97 #107 #127 #135; #312 passes too.
    Skewb app and Skewb guide rest: they can be closed to free places. Video opened (line 20): https://claude.ai/code/session_01YRgLpbgeKsiiGqUt5yoCSN
    Line 21 (films with voice, #315) waits for Boaz.
    Rows:
    [{"op": "set", "path": "rows/01YRgLpaAWKz9YrzuXSrfxGJ-1798874405235", "data": {"sid": "session_01YRgLpaAWKz9YrzuXSrfxGJ", "state": "wait", "text": "Skewb QA: guide and app 2.0 live; waits for the video", "by": "", "at": 1798874405235}}]
    [{"op": "set", "path": "rows/01YRgLpaPdrQ4MFYUsBiBzwM-1798874405257", "data": {"sid": "session_01YRgLpaPdrQ4MFYUsBiBzwM", "state": "wait", "text": "Skewb app: lines 1-12 done, 2.0 live", "by": "", "at": 1798874405257}}]
    [{"op": "set", "path": "rows/01YRgLpbb4ixeKYCB4XA1Qd1-1798874405279", "data": {"sid": "session_01YRgLpbb4ixeKYCB4XA1Qd1", "state": "wait", "text": "Skewb guide: lines 14-17 done, live", "by": "", "at": 1798874405279}}]
    [{"op": "set", "path": "rows/01YRgLpbgeKsiiGqUt5yoCSN-1798874405300", "data": {"sid": "session_01YRgLpbgeKsiiGqUt5yoCSN", "state": "work", "text": "Skewb video: the films on paper (plan line 20)", "by": "", "at": 1798874405300}}]
