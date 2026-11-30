"""Word count per built article page (visible text of <article>). Fails if an article is under MIN words."""
import re, sys, glob, os
MIN = 1200
root = os.path.join(os.path.dirname(__file__), "..", "dist")
bad = 0
for f in sorted(glob.glob(root + "/**/index.html", recursive=True)):
    t = open(f, encoding="utf-8").read()
    m = re.search(r"<article class=\"art\">(.*?)</article>", t, re.S)
    if not m:
        continue
    txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", m.group(1), flags=re.S)
    n = len(re.sub(r"<[^>]+>", " ", txt).split())
    flag = "" if n >= MIN else "  <-- UNDER"
    bad += n < MIN
    print(f"{n:6d}  {os.path.relpath(f, root)}{flag}")
sys.exit(1 if bad else 0)
