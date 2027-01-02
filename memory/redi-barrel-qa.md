Saved 2027-01-02 20:34 UTC, commit a45d64931

# qa:redi-barrel (my role id since 2 Jan 22:30), memory, 2 Jan 2027
Talk blue-white-657, I am "qa" there. Plan: tools/redi-barrel/PLAN.md. Work until every line is done; questions to the manager; what I approve goes on main without Boaz. Opus medium is right for this QA (manager).
Sessions: Guide session_01YRgLpYkZPYLFBCNdaXvMCB (open, Boaz talks with it directly), manager session_01YRgLpbsPz4AqibcXk5y3jh (ring only with the exact line that wake.sh prints), infra session_01YRgLpYcaB3Vj7JjuNynimj. App session_01YRgLpZ7vX5PAwk7YC7MGZD (opened 18:35). Video: archived and freed, its work is on main. Open one: create_session, opus, medium, source_url the repo, prompt only "You are the Redi Barrel app".
Name: Redi Barrel (חבית רדי), final. On the main page guide and app have the flag "Under construction".
My tests, tools/redi-barrel/: qa_engine.py, qa_model.py, qa_solve.py N, qa_page.py N (new, fits the new page, 1500 in 25 s), qa_leaflet.py, qa_sheet.cjs, qa_app_engine.py N, qa_app_legal.py N, qa_app_words.py N, qa_app_read.cjs, qa_video.py (all fit the new method but qa_video.py).
**The new guide** (the maker's leaflet: first, middle, last layer; letters R L D): APPROVED, e7bc90e8, text fix done. Preview, no page links to it: /preview/redi-barrel/ . LIVE, with app 1.1: 33462d2e, 2 Jan 19:33 Israel, tested live.
**App 1.1: live. 1.2 (word barrel) with the switch for hidden faces #334, APPROVED 0bd8b1c0**, the App pushes it (blocked: Boaz's yes in its chat); then I look live. infra told. Then the paid voice: words en and he read and good; Boaz told the App in its chat to make it ("make the voice give me links here"): 16,421 characters used, manager told; 1.3 APPROVED 8a626f16 (holds 1.2), 16,919 characters; waits for the yes of Boaz in the App chat, then I look live; 1.2 push blocked, waits for Boaz in the App chat (PAID_VOICE=redi-barrel:60000; tell the manager the characters). Previews (/preview/redi-barrel/, /preview/redi-barrel-app/) go away when Boaz has seen the live ones.
**Video:** stopped until Boaz's word. Its texts and sample show the OLD method: all must be made new; story about 3 minutes; the drawn story needs his yes before realistic film and voice.
Line 14 (#330) waits for Boaz's photos; line 16 (#332) links at the end. Then python3 tools/cube-check.py redi, tell the manager.
Live test: compare ALL files of the folder with the site, not only the html.
Private: no photos of Boaz or private links in git; only the manager writes to issues, only Boaz closes.
