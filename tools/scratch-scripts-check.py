#!/usr/bin/env python3
"""No session leaves a script behind (Boaz, 2026-12-21: "make sure any session, any cube guide,
will never leave scripts behind").

Lists the script files (.py .js .mjs .cjs .ts .sh) in Claude's scratch folders (any `scratchpad`
folder under /tmp/claude-* or the system temp folder's claude-*) that have no identical copy
committed in this repository, on this branch or on any pushed one (a QA has the App's branch checked
out in its scratch folder). Every script written for the work belongs in `tools/<guide>/`
(shared ones in `tools/`), committed and pushed; see how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md.

By hand:   python3 tools/scratch-scripts-check.py      (exit 1 and the list if any is left)
Stop hook: .claude/settings.json runs it when a session is about to stop. If a script is left, it
           blocks the stop once (exit 2, the list goes to Claude); if Claude stops again straight
           after (stop_hook_active), it lets the stop through and only warns, so it never loops.
"""
import glob
import hashlib
import json
import os
import subprocess
import sys
import tempfile

EXTS = (".py", ".js", ".mjs", ".cjs", ".ts", ".sh")
SKIP_DIRS = {"__pycache__", "node_modules", "site-packages", ".git"}


def repo_root():
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        return subprocess.run(["git", "-C", here, "rev-parse", "--show-toplevel"],
                              capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return None


def committed_blobs(root, ref="HEAD"):
    out = subprocess.run(["git", "-C", root, "ls-tree", "-r", ref],
                         capture_output=True, text=True, check=True).stdout
    return {line.split()[2] for line in out.splitlines() if line.split()[1] == "blob"}


def pushed_blobs(root, wanted):
    """Those of the wanted blobs that are in some commit of a pushed branch, as far as it is fetched here."""
    out = subprocess.run(["git", "-C", root, "rev-list", "--objects", "--remotes=origin"],
                         capture_output=True, text=True, check=True, timeout=20).stdout
    return wanted & {line.split(" ", 1)[0] for line in out.splitlines()}


def blob_sha(path):
    data = open(path, "rb").read()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def scratch_scripts():
    tops = set(glob.glob("/tmp/claude-*")) | set(glob.glob(os.path.join(tempfile.gettempdir(), "claude-*")))
    found = []
    for top in sorted(tops):
        for dirpath, dirnames, filenames in os.walk(top):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            if "scratchpad" not in dirpath.split(os.sep):
                continue
            for name in filenames:
                if name.endswith(EXTS):
                    found.append(os.path.join(dirpath, name))
    return sorted(set(found))


def main():
    hook_input = {}
    if not sys.stdin.isatty():
        try:
            hook_input = json.loads(sys.stdin.read() or "{}")
        except ValueError:
            hook_input = {}
    as_hook = bool(hook_input)
    root = repo_root()
    if root is None:
        return 0
    try:
        blobs = committed_blobs(root)
    except Exception:
        return 0
    left = [p for p in scratch_scripts() if blob_sha(p) not in blobs]
    if left:
        try:
            pushed = pushed_blobs(root, {blob_sha(p) for p in left})
        except Exception:
            pushed = set()
        left = [p for p in left if blob_sha(p) not in pushed]
    if not left:
        if not as_hook:
            print("ok: no script left in the scratch folders")
        return 0
    shown = left[:40] + ([f"... and {len(left) - 40} more"] if len(left) > 40 else [])
    msg = ("Scripts in the scratch folder that are not committed in this repository:\n  "
           + "\n  ".join(shown) +
           "\nBoaz's rule (how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md): no session leaves a script behind. Move each one you wrote for "
           "this repository into tools/<guide>/ (shared ones in tools/): import the guide's model.py "
           "rather than a copy, give it a docstring (what it is for, how to run it), commit and push, "
           "then delete the scratch copy. A file written for another project is not ours: leave it.")
    if not as_hook:
        print(msg)
        return 1
    if hook_input.get("stop_hook_active"):
        print(json.dumps({"systemMessage": f"{len(left)} script(s) still only in the scratch folder, "
                                           "not in the repository (tools/scratch-scripts-check.py)."}))
        return 0
    print(msg, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
