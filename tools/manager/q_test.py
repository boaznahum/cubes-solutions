#!/usr/bin/env python3
"""Tests q.py on a small queue of its own.    python3 tools/manager/q_test.py"""
import pathlib, subprocess, sys, tempfile
here = pathlib.Path(__file__).parent; bad = 0
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    (d / "QUESTIONS.md").write_text('# Queue\n\n## Blocks others\n\nNothing.\n\n## Pending\n\n**[Infra]** Q-1111 (1 January) The zoom? Yes or no.\n\n## The queue: all\n\n3z. *Notification.* **[App]** (1 January) Live.\n\n'
                                    '3w. *Question.* **[QA]** Q-2222 (1 January) Close it? See Q-1111.\nIts second line.\n\n## Long-term tasks\n\n- **[A]** one\nA rule between.\n- **[B]** two\n')
    (d / "ANSWERED.md").write_text("# Answered\n\nHow to use it.\n\nAnswered: (old)\n")
    def q(*a):
        r = subprocess.run([sys.executable, here / "q.py", *a, "--dir", str(d)], capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
    def ok(what, good):
        global bad
        print("ok   " if good else "FAIL ", what); bad += not good
    text = lambda: (d / "QUESTIONS.md").read_text()
    ok("list", [l.split(":")[0] for l in q("list")[1].splitlines()] == ["Q-1111 pending", "3z notification", "3w question", "long1 long", "long2 long"])
    ok("next: the pending one first", "The zoom?" in q("next")[1])
    ok("next question, whole", "Its second line." in q("next", "question")[1])
    ok("found by its Q id too", "Close it?" in q("show", "Q-2222")[1])
    ok("an id that another item only names is not that item", "The zoom?" in q("show", "Q-1111")[1])
    ok("unknown: nothing done", q("answered", "Q-9999", "yes")[0] == 1 and "Close it?" in text())
    ok("add, at the end of the queue", q("add", "task", "[App] Look: blue (A) or green (B)?", "--id", "Q-3333")[0] == 0 and text().index("Q-3333") < text().index("## Long-term") and text().index("Q-3333") > text().index("Close it?"))
    ok("the same id twice is refused", q("add", "task", "[App] x", "--id", "Q-3333")[0] == 1)
    ok("without [Who] refused", q("add", "task", "x")[0] == 1)
    q("add", "question", "[X] top?", "--id", "Q-4444", "--first"); ok("add on top", text().index("Q-4444") < text().index("3z."))
    ok("answered", q("answered", "Q-1111", '"Yes"; to infra')[0] == 0 and "The zoom?" not in text() and "## Pending\n\nNothing." in text())
    ok("add pending, into its section", q("add", "pending", "[Token saver] Read this.", "--id", "Q-5555")[0] == 0 and text().index("## Pending") < text().index("Q-5555") < text().index("## The queue") and "Nothing." not in text().split("## Pending")[1].split("## The queue")[0])
    q("answered", "Q-5555", "done"); ok("pending gone: Nothing again", "## Pending\n\nNothing." in text())
    done = (d / "ANSWERED.md").read_text()
    ok("it is in ANSWERED.md, whole, the newest on top", "The zoom? Yes or no." in done and '"Yes"; to infra' in done and done.index("Q-1111") < done.index("(old)") and done.index("How to use") < done.index("Q-1111"))
    q("answered", "3w", "no"); ok("an item of two lines goes out whole", "Its second line." not in text() and "3z." in text() and "## Long-term" in text())
    q("answered", "long1", "done"); ok("long-term: the line between stays", "A rule between." in text() and "**[B]** two" in text())
print("all passed" if not bad else f"{bad} failed"); sys.exit(bool(bad))
