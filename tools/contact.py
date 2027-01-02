"""Boaz's public address and the short message that asks for comments: one place for the pages, the sheets and the videos.

    python3 tools/contact.py            # is it on every page, and is no other address left? Exit 1: something is missing
    python3 tools/contact.py --write    # puts it there (after a change of the words or the address, or on a new page)

Boaz, 2026-12-28: the public address is EMAIL below, typed here and nowhere else (--write copies it); it goes in the introduction of every document, in every video's
description, small at the bottom of every new video, in the About of the apps (apps/shared/menu.js has its own copy, checked here).
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
EMAIL = "boaznahumcubes@gmail.com"
ASK, ASK_HE = "Comments, fixes or ideas to make this better? Write to me: ", "הערות, תיקונים או רעיונות לשיפור? כתבו לי: "
LINE, LINE_HE = ASK + EMAIL, ASK_HE + EMAIL                      # plain text, for the descriptions
SITE = "https://boaznahum.github.io/cubes-solutions/guides/"
ALL, ALL_HE = "All guides and applications: " + SITE, "כל המדריכים והאפליקציות: " + SITE     # in every video description (Boaz, 2026-12-28)
DESCRIPTION = [ALL, "", LINE]                                    # what every video description has, before its chapters
LINK = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
INTRO = f'<p class="ask">{ASK}{LINK}</p>'                        # a page: right after its first lines, class "lead"
FOOTER = f'<footer class="contact">Questions or corrections: {LINK}</footer>'      # and at its end
SHEET = f'<p class="contact">Comments, fixes or ideas? {LINK}</p>'                 # a cheat sheet: only this, last on it (on paper the bottom margin has the address, style.css)
OLD = re.compile(r"\bboaznahum\w*@gmail\.com")                   # any address of his, so an older one is found and replaced
MENU = "apps/shared/menu.js"
# Files that hold a copy and are not pages: a plain file can't read this one.
COPIES = [MENU, "guides/assets/style.css", "README.md", "tools/*/video/youtube/*.txt"]


def on_video(d, w, h, ss, font):
    """The address on a picture of a video, w x h, drawn ss times bigger: small and pale in the bottom right corner, under the subtitles."""
    d.text(((w - 14) * ss, (h - 6) * ss), EMAIL, font=font(14), fill="#8f8d86", anchor="rs")


def placed(page, name):
    """The page with the message where it belongs."""
    page = OLD.sub(EMAIL, page)
    if os.path.basename(name).startswith("cheat-sheet"):
        page = re.sub(r'  <p class="contact">.*</p>\n(?=</main>)', "", page)
        return page.replace("</main>", f"  {SHEET}\n</main>", 1)
    page = re.sub(r'\n  <p class="ask">Comments.*</p>(?=\n)', "", page)
    page = re.sub(r'<footer class="contact">.*</footer>', lambda _: FOOTER, page)
    return re.sub(r'(\n  <p class="lead">.*</p>)(?=\n)', lambda m: f"{m[1]}\n  {INTRO}", page, count=1)


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def main(write):
    wrong = []
    before = re.search(r"const MAIL = '([^']+)'", read(os.path.join(ROOT, MENU)))[1]      # the address until now, whatever it was

    def new(text):
        return OLD.sub(EMAIL, text.replace(before, EMAIL))

    def put(name, want):
        path = os.path.join(ROOT, name)
        if want != read(path):
            if write:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(want)
                print("wrote", name)
            else:
                wrong.append(f"{name}: the message or the address is missing or old")
    pages = glob.glob(os.path.join(ROOT, "guides", "**", "*.html"), recursive=True) + glob.glob(os.path.join(ROOT, "preview", "polaris-cube", "*.html"))
    for path in sorted(pages + [os.path.join(ROOT, "apps", "index.html")]):
        name = os.path.relpath(path, ROOT)
        want = placed(new(read(path)), name)
        if (SHEET if "cheat-sheet" in name else INTRO) not in want:
            wrong.append(f"{name}: no place found for the message (a line '  <p class=\"lead\">...</p>', or </main>)")
        put(name, want)
    for pattern in COPIES:                      # the menu last but the pages: it says what the address was
        for path in sorted(glob.glob(os.path.join(ROOT, pattern))) if pattern != MENU else []:
            put(os.path.relpath(path, ROOT), new(read(path)))
    put(MENU, new(read(os.path.join(ROOT, MENU))))
    print("\n".join(wrong) or "ok: the message is everywhere")
    return bool(wrong)


if __name__ == "__main__":
    sys.exit(main("--write" in sys.argv))
