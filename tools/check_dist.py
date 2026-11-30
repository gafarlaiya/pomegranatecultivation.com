#!/usr/bin/env python3
"""Post-build checks for dist/: valid JSON-LD, zero broken internal links/anchors, CSP hash matches the inline script, and
that no inline event handlers or inline styles (which the CSP would block) sneak in. Run: python3 tools/check_dist.py"""
import json, os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

DIST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dist")
SITE = "https://pomegranatecultivation.com"
errors = []


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.ld, self.inline, self.bad, self._cur, self._buf = [], set(), [], [], [], None, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a: self.ids.add(a["id"])
        for k in ("href", "src"):
            if k in a and a[k] is not None: self.links.append((tag, a[k]))
        for k in a:
            if k.startswith("on"): self.bad.append(f"inline handler {k} on <{tag}>")
        if "style" in a: self.bad.append(f"inline style on <{tag}>")
        if tag == "script":
            self._cur = a.get("type", "text/javascript") if "src" not in a else None
            self._buf = []

    def handle_data(self, d):
        if self._cur is not None: self._buf.append(d)

    def handle_endtag(self, tag):
        if tag == "script" and self._cur is not None:
            (self.ld if self._cur == "application/ld+json" else self.inline).append("".join(self._buf))
        if tag == "script": self._cur = None


def target(path):
    p = os.path.join(DIST, path.lstrip("/"))
    for c in (p, os.path.join(p, "index.html")):
        if os.path.isfile(c): return c
    return None


files = [os.path.join(r, f) for r, _, fs in os.walk(DIST) for f in fs if f.endswith(".html")]
parsed = {}
for f in files:
    p = P(); p.feed(open(f, encoding="utf-8").read()); parsed[f] = p

headers = open(os.path.join(DIST, "_headers"), encoding="utf-8").read()
csp = re.search(r"Content-Security-Policy: (.+)", headers).group(1)
hashes = set(re.findall(r"'(sha256-[^']+)'", csp))
import hashlib, base64
n_ld = n_links = 0
for f, p in parsed.items():
    rel = os.path.relpath(f, DIST)
    for raw in p.ld:
        n_ld += 1
        try:
            d = json.loads(raw); assert d.get("@context") and d.get("@type")
        except Exception as e:
            errors.append(f"{rel}: invalid JSON-LD ({e})")
    for s in p.inline:
        h = "sha256-" + base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()
        if h not in hashes: errors.append(f"{rel}: inline script hash {h} not in CSP")
    errors += [f"{rel}: {b}" for b in p.bad]
    for tag, href in p.links:
        u = urlsplit(href)
        if u.scheme in ("mailto", "tel", "data", "javascript") or (u.scheme in ("http", "https") and not href.startswith(SITE)): continue
        if href.startswith(SITE): u = urlsplit(href[len(SITE):] or "/")
        n_links += 1
        path = u.path or "/"
        if not u.path:   # same-page anchor
            tf = f
        else:
            tf = target(unquote(path))
            if tf is None: errors.append(f"{rel}: broken link {href}"); continue
        if u.fragment and tf.endswith(".html"):
            ids = parsed[tf].ids if tf in parsed else set()
            if u.fragment not in ids: errors.append(f"{rel}: missing anchor #{u.fragment} in {os.path.relpath(tf, DIST)}")
    if not any("canonical" in l for l in [open(f, encoding="utf-8").read()]): errors.append(f"{rel}: no canonical")

print(f"{len(files)} HTML files, {n_ld} JSON-LD blocks, {n_links} internal links checked")
if errors:
    print("\n".join(sorted(set(errors)))); sys.exit(1)
print("OK: JSON-LD valid, no broken internal links/anchors, CSP hash matches inline script, no inline handlers/styles")
