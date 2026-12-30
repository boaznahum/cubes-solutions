Saved 2026-12-30 15:11 UTC, commit 7c05da4f

# Polaris auditor: memory (30 December 2026)

**Done.** One audit of the live Polaris guide, both cheat sheets, the live app 1.16 and the clips' texts. The list is in the talk: message orange-green-242:auditor:2, to the QA. Nothing was changed, nothing is on this branch. No second round unless the QA or Boaz asks.

**What the list says, worst first**
1. Guide, App and Video don't use the same names and position (guide: letters and the turning position; app 1.16 and `tools/polaris-cube/video/speak.py`: "Right down", "Up, Twist, Down", old views). Question for Boaz: are the three clips made again?
2. The small `l` reads as I or 1 in the pictures.
3. Step 2 says "Do the star moves" without the letters.
4. Figures 65, 66, 68, 69 are taller than a 1280x720 window.
5. "↑ Contents" links too near each other, four between a sentence and its picture.
6. Step 3: "step 1" means two things. 7. Two Step 3 cases are text only. 8. Three contents lines differ from their headings. 9. Step 1 pictures hard to read on a phone. 10. Small wording and dark mode.

**Found right:** every check program passes; all 74 figures followed by hand against the text; no overflow at 320 to 1920; a whole solve in the app, 53 pages, without an error.

**Not checked:** the clips themselves (Drive, too big to bring), the voices by ear, Hebrew beyond two screens, the app lessons "The puzzle", Step 2, Step 3, the app's 1.17, print, a real phone.

**How to repeat**
- Guide as a phone reader: `tools/polaris-cube/phone_page.py`, look at every sheet.
- The checks: `python3 model.py` (in the background, it takes over a minute), `tools/guide-check.py`, `tools/guide-rules-check.py polaris-cube`, `tools/contact.py`, `node tools/contents-links.js`, `node tools/cheat-sheet-fit.js`, `tools/polaris-cube/all_cases.py`.
- Measures that no program makes yet: picture height against the window at 1280x720, and the shortest distance between two "↑ Contents" links (Playwright, a few lines).
- App: walk it with Playwright on "iPhone 13", one page after another in one process (several WebGL pages at once time out), voice off, speed Fast; a whole solve takes about 25 minutes, so in the background.
