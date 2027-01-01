"""Does every link between our documents (*.md) lead to a file, and its "#..." to a heading there?   python3 tools/links-check.py
Only links inside the repository. Exit 1: one leads nowhere. For a document that was moved or a heading that was renamed."""
import os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
files = [f for f in subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "*.md"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n") if f and os.path.isfile(os.path.join(ROOT, f))]
read = lambda f: open(os.path.join(ROOT, f), encoding="utf-8").read()


def anchors(text):
    """The names that GitHub gives the headings."""
    got = set(re.findall(r'(?:id|name)="([^"]+)"', text))
    for h in re.findall(r"^#+ +(.+?) *$", re.sub(r"^```.*?^```", "", text, flags=re.M | re.S), re.M):
        name = re.sub(r"[^\w\- ]", "", re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", h).lower()).replace(" ", "-")
        got.add(name if name not in got else name + "-1")
    return got


bad = []
for f in files:
    text = re.sub(r"`[^`\n]*`", lambda m: m[0] if "](" not in m[0] else "", re.sub(r"^```.*?^```", "", read(f), flags=re.M | re.S))
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"[a-z]+:", link):
            continue
        path, _, name = link.partition("#")
        to = os.path.normpath(os.path.join(os.path.dirname(f), path)) if path else f
        if not os.path.exists(os.path.join(ROOT, to)):
            bad.append(f"{f}: {link}: no such file")
        elif name and to.endswith(".md") and name not in anchors(read(to)):
            bad.append(f"{f}: {link}: no such heading")
print("\n".join(bad) or f"{len(files)} documents, every link leads somewhere")
sys.exit(bool(bad))
