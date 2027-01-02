Saved 2027-01-02 14:47 UTC, commit fe7b04eb5

# Redi Barrel QA, memory (2 Jan 2027)
Talk blue-white-657, I am "qa" there. Plan: tools/redi-barrel/PLAN.md. Start prompt: from the manager session, work until every line is done; questions to the manager; what I approve goes on main without Boaz. Model Opus medium: the manager confirmed it for this QA, keep it.
Sessions: Guide session_01YRgLpar56K4YpXEVyVKy4E, App session_01YRgLpYJmMSZSQmdoShM9ug, manager session_01YRgLpbsPz4AqibcXk5y3jh (ring only with the exact line that wake.sh --now prints), infra session_01YRgLpYcaB3Vj7JjuNynimj.
My tests, tools/redi-barrel/: qa_engine.py, qa_model.py, qa_solve.py N, qa_page.py N (300), qa_sheet.cjs, qa_app_engine.py N, qa_app_legal.py N.
Done and on main: lines 1 to 8, 10 (#326), 11 (#327), byhand.js (2c8c0c3c).
Line 9 (#325): live and tested, 9f89ac83 (compare ALL files of the folder with the site, not only the html). The Guide is archived and freed, 2 Jan 14:11 UTC; for line 16 open it again (title "Redi Barrel guide", prompt "You are the Redi Barrel guide", opus, medium).
SUSPENDED by Boaz, 2 Jan 16:30 ("I need the redi cube guide you can suspend video and app"): App and Video archived and freed, work on main unseen (d81130785, fdf6df648). Not started again before his word. App goes on: open it; six points in qa:24, two list entries back, box in the guide, voice 13089 characters after I approve the words, then menu.cjs passes again. Video goes on: look at the 29 s sample, story shorter (3:57 to about 3), Boaz yes. Asked Boaz in chat: does he mean this guide or one for the ordinary Redi Cube? "Never a worker without its QA": I stay open.
Line 14 (#330): waits for Boaz's photos. Line 15 (#331): Video open, session_01YRgLpazycZoztv9UgSyEvN, work in qa message to video; begins with the texts of the story. PAID_VOICE=redi-barrel:60000 for films, the same for app clips, only after I approved final texts; tell the manager the characters after each run. Line 16 (#332): open the Guide again.
Video: all texts approved (738612db with small changes, qa to video 14:30); it pushes them to main, next a drawn sample, then the drawn story without voice: needs Boaz yes (HOW-TO-MAKE-A-VIDEO, order of work 3) before realistic film and paid voice. My test qa_video.py.
At the end: python3 tools/cube-check.py CUBE, tell the manager.
Private: no photos of Boaz or private links in git; only the manager writes to issues, only Boaz closes.
**The name stays Redi Barrel (חבית רדי)**: Boaz first said "Redi Barrel Cylinder" in my chat (2 Jan 16:45), then chose "barrel" at the manager. The Guide takes the long name out again (qa:32), and the page says once near the top "a Redi Cube in the shape of a cylinder". Guide and app on the main page with the flag "Under construction" (app with link), 2bb3f6ada.
Boaz wants to FIX THE GUIDE: his comments go to the Guide, session session_01YRgLpYkZPYLFBCNdaXvMCB. No work on app and video. Next: test the live pages, then tell the manager with --now.
