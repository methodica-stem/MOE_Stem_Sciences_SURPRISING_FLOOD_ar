#!/usr/bin/env python3
"""Reviewed hand fixes to the Arabic build, run by rebuild-ar.sh after the import.

    python index-ar-fixes.py <build>/index.html <build>/script.js

Each fix states how many places it must match; a different count stops the build (the Hebrew or the translation
moved under it, and that needs looking at).
"""
import os
import sys

APPLETS = ["channels-demo", "flood-lab", "rain-graph", "soil-test"]

# (file key, old, new, expected count). Keys: html, js, or an applet name.
FIXES = [
    # A Latin comma between an element and a line break (',<br>' after Q5 blanks 4 and 5, and after the 7% on the
    # screen 7 diagram, v9) is made the Arabic comma. The comma is a text node outside every translation unit.
    ("html", '</span>,<br>', '</span>،<br>', 3),
    # (Round 3 removed two line breaks inside the screen 9 bubble text; the v9 Hebrew rewrote that text as two sentences
    # with no breaks inside them, so those fixes were dropped on 2026-11-30.)
]
for a in APPLETS:
    # the applet is a separate document: Arabic language, then the Arabic typeface and line-height AFTER its own
    # inline @font-face (which re-declares Assistant): the later declaration wins.
    FIXES.append((a, '<html lang="he" dir="rtl">', '<html lang="ar" dir="rtl">', 1))
    FIXES.append((a, '</head>', '<link rel="stylesheet" href="../../fonts-ar.css">\n<link rel="stylesheet" href="../../applet-ar.css">\n</head>', 1))


def main():
    html_path, js_path = sys.argv[1], sys.argv[2]
    app_dir = os.path.join(os.path.dirname(html_path), "assets", "app")
    files = {"html": [html_path, open(html_path, encoding="utf-8").read()],
             "js": [js_path, open(js_path, encoding="utf-8").read()]}
    for a in APPLETS:
        p = os.path.join(app_dir, a + ".html")
        files[a] = [p, open(p, encoding="utf-8").read()]
    for key, old, new, n in FIXES:
        have = files[key][1].count(old)
        if have != n:
            sys.exit("FIX does not match %d place(s), found %d (%s): %r" % (n, have, key, old[:60]))
        files[key][1] = files[key][1].replace(old, new)
    for path, text in files.values():
        open(path, "w", encoding="utf-8", newline="").write(text)
    print("index-ar-fixes: %d fix(es) applied" % len(FIXES))


if __name__ == "__main__":
    main()
