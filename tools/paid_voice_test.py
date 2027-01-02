#!/usr/bin/env python3
"""paid_voice.py: the guard, the ledger, and that every tool that calls Google goes through it. Calls nobody: Google is played here.

    python3 tools/paid_voice_test.py
"""
import os
import pathlib
import re
import subprocess
import sys
import tempfile

TOOLS = pathlib.Path(__file__).resolve().parent
bad = 0


def ok(name, right, seen=""):
    global bad
    bad += not right
    print(f"{'ok' if right else 'FAIL'}  {name}" + ("" if right else f": {str(seen)[-400:]}"))


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    sh = lambda c: subprocess.run(c, shell=True, check=True, cwd=tmp, capture_output=True, text=True).stdout
    who = "-c user.name=t -c user.email=t@example.com"
    sh(f"git init -q --bare far && git init -q near && cd near && git remote add origin ../far && mkdir -p tools/a/video talks && echo x > talks/x && cp {TOOLS}/paid_voice.py tools/"
       f" && git add talks && git {who} commit -q -m 1 && git push -q origin HEAD:refs/heads/inbox && git config user.name t && git config user.email t@example.com")
    for f in ("bandaged-5x5", "beginner-3x3"):
        sh(f"mkdir -p near/tools/{f} && cp -r {TOOLS}/{f}/video near/tools/{f}/ 2>/dev/null; true")
    sh(f"cp {TOOLS}/*.py near/tools/")
    GOOGLE = """
import base64, io, json, os, sys, types, urllib.request, wave
sys.modules["youtube"] = types.SimpleNamespace(seconds=None)          # it would want a whole video
calls = []
def urlopen(r, timeout=0):
    calls.append(r.full_url); b = io.BytesIO()
    with wave.open(b, 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(24000); f.writeframes(b'aa' * 9000)
    return io.BytesIO(json.dumps({'audioContent': base64.b64encode(b.getvalue()).decode(), 'voices': []}).encode())
urllib.request.urlopen = urlopen
"""

    def run(code, allowed=None, far="inbox"):
        env = {k: v for k, v in os.environ.items() if k != "PAID_VOICE"} | {"HOME": str(tmp), "TALK_BRANCH": far, "PAID_VOICE_UNSENT": str(tmp / "unsent.tsv"), "GOOGLE_TTS_KEY_FILE": str(tmp / "none")}
        r = subprocess.run([sys.executable, "-c", GOOGLE + code + "\nprint('calls', len(calls))", "out.mp4"], cwd=tmp / "near", env=env | ({"PAID_VOICE": allowed} if allowed else {}), capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    rows = lambda: sh("git -C far show inbox:money/voice.tsv").splitlines()[1:]
    for folder in ("bandaged-5x5", "beginner-3x3"):
        en = f"sys.path.insert(0, 'tools/{folder}/video'); import voice; voice.google('Hello cube', 'Umbriel')"
        code, said = run(en)
        ok(f"{folder}, English: without PAID_VOICE nothing is spoken", code and "NOT SPOKEN" in said and "calls" not in said, said)
        code, said = run(en, f"{folder}:100")
        ok(f"{folder}, English: allowed, spoken, its line is in the ledger", not code and rows()[-1].split("\t")[1:4] == [folder, "10", "en Umbriel"], said)
    he = "sys.path.insert(0, 'tools/bandaged-5x5/video'); import voice_he as v; v.ask('voices'); v.speak('abcde', 'Umbriel'); v.speak('abcde', 'Umbriel'); v.speak('fghijk', 'Umbriel')"
    code, said = run("sys.path.insert(0, 'tools/bandaged-5x5/video'); import voice_he as v; v.ask('voices')")
    ok("Hebrew: to ask which voices there are is free", not code and "calls 1" in said, said)
    code, said = run(he)
    ok("Hebrew: without PAID_VOICE nothing is spoken", code and "NOT SPOKEN" in said, said)
    code, said = run(he, "2x2:100")
    ok("Hebrew: one line for a run, a kept sentence costs nothing", not code and rows()[-1].split("\t")[1:4] == ["2x2", "11", "he Umbriel"] and len(rows()) == 3, (said, rows()))
    code, said = run("sys.path.insert(0, 'tools'); import paid_voice as p; p.allow('a' * 60); p.spoke('a' * 60, 'en X'); p.allow('a' * 60)", "skewb:100")
    ok("more than allowed: it stops, and what was spoken is in the ledger", code and "would pass" in said and rows()[-1].split("\t")[1:3] == ["skewb", "60"], (said, rows()))
    code, said = run("sys.path.insert(0, 'tools'); import paid_voice as p; p.allow('abc'); p.spoke('abc', 'en X'); os._exit(0)", "polaris:9")
    ok("a program that is killed: the line is kept", "polaris" in (tmp / "unsent.tsv").read_text())
    code, said = run("sys.path.insert(0, 'tools'); import paid_voice as p; print(p.send())", far="nowhere")
    ok("no way to send: kept, and said", "kept here" in said and "polaris" in (tmp / "unsent.tsv").read_text(), said)
    code, said = run("sys.path.insert(0, 'tools'); import paid_voice as p; print(p.send()); import time; p.month(time.strftime('%Y-%m', time.gmtime()))")
    ok("sent later", rows()[-1].split("\t")[1] == "polaris" and not (tmp / "unsent.tsv").exists(), said)
    ok("the month", "94 characters, $0.00" in said and "left: 999,906" in said, said)
    ok("the other files of the branch stay", sh("git -C far show inbox:talks/x") == "x\n")

callers = [f for d in ("tools", "apps") for f in (TOOLS.parent / d).rglob("*") if f.suffix in (".py", ".sh", ".mjs", ".cjs", ".js", ".ps1") and "node_modules" not in f.parts and f != pathlib.Path(__file__).resolve()]
free = [str(f.relative_to(TOOLS.parent)) for f in callers if re.search(r"https://texttospeech", t := f.read_text(encoding="utf-8", errors="replace")) and not ("paid_voice.allow(" in t and "paid_voice.spoke(" in t)]
ok("every tool that calls Google's voice goes through paid_voice.py", not free, free)
print(f"{bad} failed" if bad else "all passed")
sys.exit(bool(bad))
