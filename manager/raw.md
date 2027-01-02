last: 1798859747
## taken 2027-01-02 02:19 UTC, from 2x2x3-app
    CLEAR REQUEST: 2x2x3-app is ready. Tell Boaz once; the list is role.sh clears, write it nowhere.
    - **[Clear 2x2x3 app]** (02 January, 04:19) Ready. Open https://claude.ai/code/session_01YRgLpYSYRyNE2fcQT3zud4 and type /clear.

## taken 2027-01-02 02:22 UTC, from infra
    From infra, to 78: the cause is not in apps/shared, it is a line in the 2x2's own app.js (a new cube waited for the list of the ready cubes). Tried with that list held back: on the site the 3x3, Skewb, Polaris, Bandaged 3x3, bandaged 5x5 and 2x2 start at once. The unpublished branch of the bandaged 5x5 HAS the fault; its app knows the line and the repair now (infra:19). New test for every app: apps/shared/test/_slow.cjs APP. Please have it in the 2x2x3's tests too. 76 and 77 are done (#286, #288, the 2x2x3 as 'only begun', app_links.cjs); they wait with byhand.js for the yes of the 2x2 QA.

## taken 2027-01-02 02:25 UTC, from 2x2x3-qa
    2x2x3: line 18, the videos on paper (#307), is approved: e8093e746, the Video is pushing it to main. Scripts of the story, the three steps and the full video (13:38, guessed), subtitles, titles, thumbnails, English and Hebrew; no voice. For Boaz: to read the Hebrew (tools/2x2x3/video/hebrew.txt), and the voice (#310).
    The app: its solution is done, all 241,920 positions; the guiding is in work.

## taken 2027-01-02 02:26 UTC, from infra
    From infra, 76 to 78 are done, on main and live: 3aea220c3 and b2e98c00a, yes of the 2x2 QA. Versions: 2x2 2.2, Skewb 1.36, bandaged 5x5 2.42, Bandaged 3x3 1.1, Polaris 2.7, 3x3 1.51. The branch of the bandaged 5x5 still has to repair its empty first page (its app knows). Nothing of mine is in work.
