#!/usr/bin/env python3
"""The paid Google voice: one guard for all tools, and a ledger of what it cost (Boaz, 2 January 2027: "Stop ask me about cost just do it").

    PAID_VOICE=CUBE:CHARACTERS python3 THE-TOOL ...     # may speak, at most so many characters: what the manager said yes to, for example PAID_VOICE=2x2x3:20000
    python3 tools/paid_voice.py month [2027-01]         # the sum of a month, for each cube, and what is left of Google's free part
    python3 tools/paid_voice.py last [N]                # the newest lines
    python3 tools/paid_voice.py send                    # lines that could not be sent at once (no network, no right to push)

Without PAID_VOICE nothing is spoken: so no test speaks by mistake (it happened twice). Never write PAID_VOICE in a script or a test.
A sentence that is kept already costs nothing and needs no PAID_VOICE.

Each run of a tool writes its own line, for each voice: time (UTC), cube, characters, voice, price at list price, note. The ledger is
money/voice.tsv on the inbox branch. Nothing private is in it, no sentence and no key.
For a new tool that speaks: allow(text) before the call to Google, spoke(text, voice) after it. paid_voice_test.py finds a tool that doesn't.
"""
import atexit
import os
import pathlib
import subprocess
import sys
import tempfile
import threading
import time

PRICE, FREE = 30 / 1e6, 1_000_000      # dollars for a character of Chirp 3 HD, and the characters that are free each month: cloud.google.com/text-to-speech/pricing, 2 January 2027
BRANCH, FILE = os.environ.get("TALK_BRANCH", "claude/step2-video-inbox"), "money/voice.tsv"
HEAD = "time\tcube\tcharacters\tvoice\tdollars at list price\tnote\n"
REPO = pathlib.Path(__file__).resolve().parent.parent
UNSENT = pathlib.Path(os.environ.get("PAID_VOICE_UNSENT") or pathlib.Path.home() / ".cache/cube-solutions/voice-unsent.tsv")
lock, asked, done, closing = threading.Lock(), 0, {}, None


def permit():
    cube, _, most = os.environ.get("PAID_VOICE", "").partition(":")
    return (cube, int(most)) if cube and most.isdigit() else sys.exit(
        "NOT SPOKEN: this would call the paid Google voice. In a test: it must not. In a real job, after the manager's yes: PAID_VOICE=CUBE:CHARACTERS before the command (tools/paid_voice.py)")


def allow(text):
    """Before the call: stops the program when nobody allowed it, or when it would be more than allowed."""
    global asked
    _, most = permit()
    with lock:
        if asked + len(text) > most:
            sys.exit(f"NOT SPOKEN: {asked:,} characters are spoken, {len(text):,} more would pass the {most:,} of PAID_VOICE. What is made so far is kept.")
        asked += len(text)


def spoke(text, voice):
    """After the call. Written down at once, so that a program that is killed, or a part of it that runs beside it, loses nothing."""
    global closing
    with lock:
        note(permit()[0], len(text), voice)
        done[voice] = done.get(voice, 0) + len(text)
        if not closing:
            closing = atexit.register(close)


def note(cube, n, voice, why=""):
    UNSENT.parent.mkdir(parents=True, exist_ok=True)
    with open(UNSENT, "a", encoding="utf-8") as f:
        f.write(line(time.strftime("%Y-%m-%d %H:%M", time.gmtime()), cube, n, voice, why))


def line(when, cube, n, voice, why):
    return f"{when}\t{cube}\t{n}\t{voice}\t{n * PRICE:.3f}\t{why}\n"


def summed(text):
    """One line for each cube and voice of a day, with the time of the first sentence."""
    sums = {}
    for r in text.splitlines():
        when, cube, n, voice, _, why = r.split("\t")
        one = sums.setdefault((when[:10], cube, voice, why), [when, 0])
        one[1] += int(n)
    return "".join(line(when, cube, n, voice, why) for (_, cube, voice, why), (when, n) in sums.items())


def close():
    n = sum(done.values())
    print(f"Google voice: {n:,} characters, ${n * PRICE:.2f} at list price")
    send()


def git(*args, **more):
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", **more.pop("env", {})}
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, encoding="utf-8", env=env, timeout=60, **more)


def ledger():
    git("fetch", "-q", "origin", f"+{BRANCH}:refs/remotes/origin/{BRANCH}")
    return git("show", f"origin/{BRANCH}:{FILE}").stdout


def send():
    """The waiting lines to the branch; again when another session pushed in between."""
    mine = UNSENT.with_name(f"{UNSENT.name}.{os.getpid()}")
    try:
        os.replace(UNSENT, mine)                              # two programs never send the same line
    except FileNotFoundError:
        return True
    new, ok = summed(mine.read_text(encoding="utf-8")), False
    try:
        for wait in (0, 1, 2, 4, 6):
            time.sleep(wait)
            old = ledger() or HEAD
            tip = git("rev-parse", "--verify", "-q", f"origin/{BRANCH}").stdout.strip()
            if not tip:
                break
            with tempfile.TemporaryDirectory() as d:
                env = {"GIT_INDEX_FILE": os.path.join(d, "index")}
                blob = git("hash-object", "-w", "--stdin", input=old + new).stdout.strip()
                git("read-tree", tip, env=env)
                git("update-index", "--add", "--cacheinfo", f"100644,{blob},{FILE}", env=env)
                tree = git("write-tree", env=env).stdout.strip()
            commit = git("commit-tree", tree, "-p", tip, "-m", "money: the Google voice").stdout.strip()
            if commit and git("push", "-q", "origin", f"{commit}:refs/heads/{BRANCH}").returncode == 0:
                ok = True
                break
    except (OSError, subprocess.SubprocessError):
        pass
    if not ok:
        with open(UNSENT, "a", encoding="utf-8") as f:
            f.write(new)
        print("The ledger line is kept here, not sent yet: python3 tools/paid_voice.py send")
    mine.unlink()
    return ok


def month(which):
    rows = [r.split("\t") for r in ledger().splitlines()[1:] if r.startswith(which)]
    cubes = {}
    for r in rows:
        cubes[r[1]] = cubes.get(r[1], 0) + int(r[2])
    n = sum(cubes.values())
    print(f"{which}: {n:,} characters, ${n * PRICE:.2f} at list price. Free each month: {FREE:,}; left: {max(0, FREE - n):,}. To pay, by the ledger: ${max(0, n - FREE) * PRICE:.2f}")
    print("\n".join(f"  {c}: {k:,}" for c, k in sorted(cubes.items(), key=lambda x: -x[1])))
    if UNSENT.exists():
        print("  and lines on this computer that are not sent yet: paid_voice.py send")


if __name__ == "__main__":
    what, more = (sys.argv[1:] + [""])[0], sys.argv[2:]
    if what == "month":
        month(more[0] if more else time.strftime("%Y-%m", time.gmtime()))
    elif what == "last":
        print("\n".join(ledger().splitlines()[1:][-int(more[0] if more else 10):]))
    elif what == "send":
        sys.exit(0 if send() else 1)
    else:
        print(__doc__)
