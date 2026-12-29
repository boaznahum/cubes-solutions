#!/usr/bin/env python3
"""Checks that the page "Cube sessions" builds, and that every question in ASKS shows as "Blocked by you"
and stands in Boaz's queue (QUESTIONS.md, Blocks others).

    python3 tools/manager/sessions_page_test.py

Run it after a change of sessions_page.py. It needs no private links and writes nothing.
"""
import collections, pathlib, runpy

g = runpy.run_path(str(pathlib.Path(__file__).with_name("sessions_page.py")), run_name="test")
class Links(collections.defaultdict):                          # every name is there, also for the buttons of a DO card
    def __contains__(self, name):
        return True


html = g["page"](Links(lambda: "https://example.com"))
queue = pathlib.Path(__file__).with_name("QUESTIONS.md").read_text()
blocking = queue.split("## Blocks others")[1].split("\n## ")[0]
for sid, (who, _) in g["ASKS"].items():
    assert f'class="s blocked" href="#do-{sid}"' in html or f'class="tag blocked" href="#do-{sid}"' in html, f"{who}: not shown as blocked"
    assert f'id="do-{sid}"' in html, f"{who}: no card that says what to do"
    assert sid in blocking, f"{who}: blocked by Boaz, but not in his queue (QUESTIONS.md, Blocks others)"
print(f"ok: the page builds, {len(g['ASKS'])} open question(s) shown")
