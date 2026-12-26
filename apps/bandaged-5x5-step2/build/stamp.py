#!/usr/bin/env python3
"""Writes the number of app.css (the start of its SHA-1) into index.html, so that a new page never gets the old looks. Run it after each change of app.css; test/page.mjs says when it is old.
  python3 build/stamp.py"""
import hashlib, os, re
APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
page = os.path.join(APP, "index.html")
v = hashlib.sha1(open(os.path.join(APP, "app.css"), "rb").read()).hexdigest()[:8]
html = open(page, encoding="utf-8").read()
new, n = re.subn(r'href="app\.css(\?v=\w+)?"', f'href="app.css?v={v}"', html)
assert n == 1, "index.html has no link to app.css"
open(page, "w", encoding="utf-8").write(new)
print("app.css?v=" + v, "(as before)" if new == html else "(new)")
