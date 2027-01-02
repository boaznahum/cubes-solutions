#!/usr/bin/env python3
"""Tests capabilities.py on a small list of its own, and reads the real one.    python3 tools/capabilities_test.py"""
import pathlib, subprocess, sys, tempfile
tool = pathlib.Path(__file__).with_name("capabilities.py"); bad = 0
LIST = """# List

| Feature | 3x3 app | Bandaged 3x3 app | bandaged app |
| --- | --- | --- | --- |
| **The guiding** | | | |
| Click (#27) | yes | todo | no: it has none |
| Icons (#275) | yes | yes | #14 |
| **The voice** (Boaz) | | | |
| Voice (#1) | yes | yes | yes |

## The videos

| a | b |
"""
def ok(what, good):
    global bad
    print("ok   " if good else "FAIL ", what); bad += not good
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d, "C.md"); f.write_text(LIST)
    def t(*a, real=False):
        r = subprocess.run([sys.executable, tool, *a, *([] if real else ["--file", str(f)])], capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
    ok("open: all, without yes and no", "2 of 3 features open" in t("open")[1] and "none" not in t("open")[1])
    ok("open: the two bandaged apps are not mixed up", "Click" in t("open", "bandaged-3x3-tiles")[1] and "Click" not in t("open", "bandaged")[1])
    ok("open: an unknown app is refused, with the names", t("open", "4x4")[0] == 1 and "bandaged" in t("open", "4x4")[1])
    ok("show: #27 is not #275", "Click" in t("show", "#27")[1] and "Icons" not in t("show", "#27")[1])
    ok("set: two rows, nothing changed", t("set", "c", "3x3", "yes")[0] == 1 and f.read_text() == LIST)
    ok("set: a wrong value, nothing changed", t("set", "#27", "3x3", "maybe")[0] == 1 and f.read_text() == LIST)
    ok("set: only that cell", t("set", "#27", "bandaged 3x3", "yes")[0] == 0 and f.read_text() == LIST.replace("| yes | todo |", "| yes | yes |"))
    ok("add: at the end of its part", t("add", "The guiding", "Lock (#9)")[0] == 0 and "#14 |\n| Lock (#9) | todo | todo | todo |\n| **The voice** (Boaz)" in f.read_text())
    ok("add: an unknown part is refused", t("add", "Sound", "x")[0] == 1)
    ok("add: a part with more than its bold words", t("add", "The voice (Boaz)", "Loud (#8)")[0] == 0)
    ok("the real list can be read", t("open", real=True)[0] == 0 and "features open" in t("open", real=True)[1])
print("all passed" if not bad else f"{bad} failed"); sys.exit(bool(bad))
