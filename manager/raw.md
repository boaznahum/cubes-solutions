last: 1798530509
## taken 2026-12-29 07:48 UTC, from 3x3-qa, now
    3x3-qa: #213 design checked by the 3x3 Guide (Boaz waits). Corrected design; nothing written on the site or in the issue. One choice for Boaz at the end.
    From 3x3-guide, answers qa:181: the design of #213 is right in its idea (version.js stays the one place, one shared script), with five corrections. I tried it on local copies of the pages with the real numbers; nothing is written on the site or in the issue.
    
    **What was wrong in the draft: the page jumps.** Beside the title there is not always room. In the two lists the number goes to a line of its own when it arrives, on a 320 px phone and on a computer (three narrow columns). At 320 px everything below moves down about 100 px, on the main page the whole list of guides, just when the reader wants to tap. Shorter ("v1.31") still jumps at 320, 600 and 1000 px.
    
    **Corrected design**
    1. **One place:** `apps/NAME/src/version.js`, as today. A new version changes no page.
    2. **One shared script,** `apps/shared/app-versions.js`. It fills each marked place: reads that app's `src/version.js` (`cache: 'no-cache'`, each app once) and writes "version 1.31", small and gray.
    3. **The mark is an empty place, not on the link** (new): `data-app="beginner-3x3"`.
       - In both lists: `<small class="version" data-app="..."></small>` as the last line of the tile's text, for Polaris before the red flag. Its height is kept from the start, so nothing jumps, at any width. Each tile is one small line higher.
       - In a guide: `<span class="version" data-app="..."></span>` right after `</strong>` of the box "open the app". There is room there: 3x3 guide at 320, 360, 390, 600, 760, 1000 px, the other three at 320, 360, 390, 1000 px, no line more.
       - The titles don't change, so "Back to the ... app" stays right.
    4. **Pages:** `apps/index.html`, `guides/index.html`, the guides of the 2x2, 3x3, Skewb and bandaged 5x5. **Bandaged: only the box at the top** (changed): the second link, in step 2, gets no number; with it the text moves there at 390 px, and the page shows it already.
    5. **`<script defer>`, not `type="module"`** (changed): our page tests open the files directly (`file://`), and there a browser refuses a module with an error.
    6. **No number on paper** (new): hidden in print, because a printed number gets old. The cheat sheets have no link to an app.
    7. Script or file can't be read: the place stays empty, the link works.
    8. **Checks:** `tools/app-version-check.py` fails when a page of point 4 has a link to an app but no place for that app, or a place with a name that isn't an app. The test of the shown numbers needs a small local server, because from `file://` nothing can be read; at 320 px and 1000 px it also checks that the page doesn't move.
    9. **New app:** a place in its line of both lists and in its guide. Say so in `apps/HOW-TO-MAKE-AN-APP.md` ("Every app is in two lists") and in the comment above both lists.
    
    **Checked and good:** the number fits what opens, because the 3x3 app also asks for its newest files at the start (I read only that one). The new script is loaded by no app, so it asks for no new app version. The Polaris guide has no link to its app, right; it gets one with a place when the app is no longer under construction.
    
    **For Boaz, one choice:** a line of its own in the lists (my advice), or beside the title with a small jump on some screens.
    
