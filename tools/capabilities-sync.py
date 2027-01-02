"""Bring how-to-create-a-cube/CAPABILITIES.md up to date with the commits since its last sync. One at a time: how-to-create-a-cube/SYNC-CAPABILITIES.md.

    python3 tools/capabilities-sync.py begin "WHO"     takes the lock, before a session is opened. Exit 1: another sync runs, open nothing
    python3 tools/capabilities-sync.py commits         every commit of main since the last one that was scanned, oldest first
    python3 tools/capabilities-sync.py mark COMMIT     writes COMMIT in the file as the last one scanned (then commit and push the file)
    python3 tools/capabilities-sync.py end             frees the lock, when the file is on main, or when the sync is given up
    python3 tools/capabilities-sync.py state           who has the lock, and since when

The lock is the file locks/capabilities.md on the inbox branch. A push that isn't on top of the newest one is refused by GitHub, so two can't both get it."""
import os, re, subprocess, sys, tempfile, time

ROOT, FILE, LOCK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")), "how-to-create-a-cube/CAPABILITIES.md", "locks/capabilities.md"
BRANCH = os.environ.get("LOCK_BRANCH", "claude/step2-video-inbox")      # another one only for a test
LINE = re.compile(r"^\*\*Last commit scanned:\*\* `([0-9a-f]{7,40})`.*$", re.M)


def git(*a, text=None, env=None, check=True):
    r = subprocess.run(["git", *a], cwd=ROOT, input=text, capture_output=True, text=True, env={**os.environ, **(env or {})})
    if check and r.returncode:
        sys.exit(f"git {a[0]}: {r.stderr.strip()}")
    return r.stdout.strip() if check else r


def lock():
    """The newest commit of the inbox branch, and what the lock says there: '' when it is free."""
    git("fetch", "-q", "origin", f"+refs/heads/{BRANCH}:refs/remotes/origin/{BRANCH}")
    top, r = git("rev-parse", f"refs/remotes/origin/{BRANCH}"), git("show", f"refs/remotes/origin/{BRANCH}:{LOCK}", check=False)
    held = r.stdout.strip() if not r.returncode else ""
    return top, "" if held == "free" else held


def put(top, words, title):
    """One commit on top of `top` with the lock. False: somebody was faster."""
    with tempfile.TemporaryDirectory() as d:
        env = {"GIT_INDEX_FILE": os.path.join(d, "index")}
        git("read-tree", top, env=env)
        git("update-index", "--add", "--cacheinfo", f"100644,{git('hash-object', '-w', '--stdin', text=words + chr(10))},{LOCK}", env=env)
        new = git("commit-tree", git("write-tree", env=env), "-p", top, "-m", title)
    return not git("push", "-q", "origin", f"{new}:refs/heads/{BRANCH}", check=False).returncode


def change(want, words, title):
    for n in range(8):
        top, held = lock()
        if not want(held):
            return held
        if put(top, words, title):
            return None
        time.sleep(n + 1)
    sys.exit("The inbox branch could not be written. Nothing was changed; try again.")


what, *rest = sys.argv[1:] or [""]
if what == "begin" and rest:
    held = change(lambda h: not h, f"{rest[0]}, since {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}", "Lock: a sync of CAPABILITIES.md begins")
    if held:
        sys.exit(f"ANOTHER SYNC RUNS: {held}. Open nothing. Is its session gone? Ask Boaz, then: python3 tools/capabilities-sync.py end")
    print("The lock is yours. Now open the session.")
elif what == "end":
    held = change(bool, "free", "Lock: the sync of CAPABILITIES.md is over")
    print("It was free already." if held == "" else "The lock is free.")
elif what == "state":
    print(lock()[1] or "free")
elif what == "commits":
    git("fetch", "-q", "origin", "main")
    last = LINE.search(git("show", f"origin/main:{FILE}"))
    if not last:
        sys.exit(f"{FILE} on main has no line \"Last commit scanned\"")
    print(git("log", "--reverse", "--no-merges", "--date=format:%d %b %H:%M", "--format=%h  %ad  %s", f"{last[1]}..origin/main") or "nothing new")
    print(f"\nUp to: {git('rev-parse', '--short=8', 'origin/main')}   (this one goes in `mark`, also when main has newer ones by then)")
elif what == "mark" and rest:
    git("merge-base", "--is-ancestor", rest[0], "origin/main")
    path = os.path.join(ROOT, FILE)
    text = open(path, encoding="utf-8").read()
    new, n = LINE.subn(f"**Last commit scanned:** `{git('rev-parse', '--short=8', rest[0])}`, {time.strftime('%Y-%m-%d')}", text)
    if n != 1:
        sys.exit(f"{FILE} must have exactly one line \"Last commit scanned\", it has {n}")
    open(path, "w", encoding="utf-8").write(new)
    print("Marked.")
else:
    sys.exit(__doc__)
