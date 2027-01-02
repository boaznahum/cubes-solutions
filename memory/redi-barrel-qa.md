Saved 2027-01-02 16:35 UTC, commit cfbed5f8c

# Redi Barrel QA, memory (2 Jan 2027, 18:45 Israel)
Talk blue-white-657, I am "qa" there. Plan: tools/redi-barrel/PLAN.md. Work until every line is done; questions to the manager; what I approve goes on main without Boaz. Opus medium is right for this QA (manager).
Sessions: Guide session_01YRgLpYkZPYLFBCNdaXvMCB (open, Boaz talks with it directly), manager session_01YRgLpbsPz4AqibcXk5y3jh (ring only with the exact line that wake.sh prints), infra session_01YRgLpYcaB3Vj7JjuNynimj. App session_01YRgLpZ7vX5PAwk7YC7MGZD (opened 18:35). Video: archived and freed, its work is on main. Open one: create_session, opus, medium, source_url the repo, prompt only "You are the Redi Barrel app".
Name: Redi Barrel (חבית רדי), final. On the main page guide and app have the flag "Under construction".
My tests, tools/redi-barrel/: qa_engine.py, qa_model.py, qa_solve.py N, qa_page.py N (new, fits the new page, 1500 in 25 s), qa_leaflet.py, qa_sheet.cjs, qa_app_engine.py N, qa_app_legal.py N, qa_app_words.py N, qa_app_read.cjs, qa_video.py (the last four fit the OLD method).
**The new guide** (the maker's leaflet: first, middle, last layer; letters R L D): APPROVED, e7bc90e8, text fix done. Preview, no page links to it: /preview/redi-barrel/ . NOT live: the live app reads its recipes from the live guide page, so guide and app go live together.
**App:** opened again 18:35 Israel, Boaz's own words found ("ask qa to restart app to follow the new guide", Guide's chat, 18:16). Its work: qa:37 (seven changes, and what is left of qa:24). I wait for its one commit. Meanwhile or then: fit qa_app_words.py, qa_app_read.cjs, qa_app_legal.py to the new method; test infra's 721396eb6 (node apps/shared/test/thing.cjs redi-barrel), ring infra. Voice only after I approve the words (PAID_VOICE=redi-barrel:60000; tell the manager the characters after each run).
**Video:** stopped until Boaz's word. Its texts and sample show the OLD method: all must be made new; story about 3 minutes; the drawn story needs his yes before realistic film and voice.
Line 14 (#330) waits for Boaz's photos; line 16 (#332) links at the end. Then python3 tools/cube-check.py redi, tell the manager.
Live test: compare ALL files of the folder with the site, not only the html.
Private: no photos of Boaz or private links in git; only the manager writes to issues, only Boaz closes.
