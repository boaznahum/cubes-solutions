Saved 2027-01-02 16:32 UTC, commit 00fb146b2

# Redi Barrel QA, memory (2 Jan 2027, 18:45 Israel)
Talk blue-white-657, I am "qa" there. Plan: tools/redi-barrel/PLAN.md. Work until every line is done; questions to the manager; what I approve goes on main without Boaz. Opus medium is right for this QA (manager).
Sessions: Guide session_01YRgLpYkZPYLFBCNdaXvMCB (open, Boaz talks with it directly), manager session_01YRgLpbsPz4AqibcXk5y3jh (ring only with the exact line that wake.sh prints), infra session_01YRgLpYcaB3Vj7JjuNynimj. App and Video: archived and freed, their work is on main. Open one: create_session, opus, medium, source_url the repo, prompt only "You are the Redi Barrel app".
Name: Redi Barrel (חבית רדי), final. On the main page guide and app have the flag "Under construction".
My tests, tools/redi-barrel/: qa_engine.py, qa_model.py, qa_solve.py N, qa_page.py N (new, fits the new page, 1500 in 25 s), qa_leaflet.py, qa_sheet.cjs, qa_app_engine.py N, qa_app_legal.py N, qa_app_words.py N, qa_app_read.cjs, qa_video.py (the last four fit the OLD method).
**The new guide** (the maker's leaflet: first, middle, last layer; letters R L D): APPROVED, ddee4dd1, one text to change (qa:36: "or three" goes out). Preview, no page links to it: /preview/redi-barrel/ . NOT live: the live app reads its recipes from the live guide page, so guide and app go live together.
**App:** guide:19 says that Boaz wants it restarted to follow the new guide ("ask qa to restart app to follow the new guide"); in my chat he had said: no more work on app and video. I look for his own words in the Guide's record first. Found: open the App and give it: guide:19 (steps, marks, letters, place to fill at the top front, solved = by colours), the six points of qa:24, infra's 721396eb6 (word barrel in shared texts, app 1.1; test node apps/shared/test/thing.cjs redi-barrel, ring infra), the box in the guide. Voice 13,089 characters or more only after I approve the words (PAID_VOICE=redi-barrel:60000; tell the manager the characters after each run).
**Video:** stopped until Boaz's word. Its texts and sample show the OLD method: all must be made new; story about 3 minutes; the drawn story needs his yes before realistic film and voice.
Line 14 (#330) waits for Boaz's photos; line 16 (#332) links at the end. Then python3 tools/cube-check.py redi, tell the manager.
Live test: compare ALL files of the folder with the site, not only the html.
Private: no photos of Boaz or private links in git; only the manager writes to issues, only Boaz closes.
