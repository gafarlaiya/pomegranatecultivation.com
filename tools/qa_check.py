#!/usr/bin/env python3
"""QA over dist/: structure, JSON-LD, FAQ parity, internal links, sitemap, forbidden phrases. Usage: python3 tools/qa_check.py [--forbid-file path]"""
import glob, json, os, re, sys, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
pages = {}
for f in glob.glob(DIST + "/**/index.html", recursive=True):
    p = "/" + os.path.relpath(os.path.dirname(f), DIST).replace(".", "") + "/"
    p = p.replace("//", "/")
    pages[p] = open(f, encoding="utf-8").read()
fails = []
titles = {}
sitemap = open(DIST + "/sitemap.xml").read()
FORBID = [("sign-off pending", "reviewer wording"), ("Reviewer: Gafar", "reviewer wording")]
extra = os.environ.get("QA_FORBID", "")
for item in filter(None, extra.split("||")):
    page, pat = item.split("::", 1)
    FORBID.append((pat, "page:" + page))
for p, h in sorted(pages.items()):
    n1 = len(re.findall(r"<h1[ >]", h))
    if n1 != 1: fails.append(f"{p}: {n1} h1")
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1)
    if t in titles: fails.append(f"{p}: duplicate title with {titles[t]}")
    titles[t] = p
    can = re.search(r'rel="canonical" href="([^"]+)"', h)
    if not can or can.group(1) != "https://pomegranatecultivation.com" + p: fails.append(f"{p}: canonical {can and can.group(1)}")
    if ("https://pomegranatecultivation.com" + p) not in sitemap: fails.append(f"{p}: not in sitemap")
    lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    types = []
    for l in lds:
        try:
            j = json.loads(l); types.append(j.get("@type"))
            if j.get("@type") == "FAQPage":
                visible = len(re.findall(r"<details><summary>", h)) - h.count('class="legend"') * 0
                vis_q = re.findall(r"<details><summary>(.*?)</summary><p>", h, re.S)
                names = [html.unescape(q["name"]) for q in j["mainEntity"]]
                if [html.unescape(re.sub(r"<[^>]+>", "", q)) for q in vis_q] != names: fails.append(f"{p}: FAQ schema != visible FAQ")
        except Exception as e:
            fails.append(f"{p}: JSON-LD error {e}")
    for href in set(re.findall(r'href="(/[^"#?]*)', h)):
        if href.endswith("/") and href not in pages and href != "/": fails.append(f"{p}: broken internal link {href}")
        elif not href.endswith("/") and not os.path.exists(DIST + href): fails.append(f"{p}: missing asset {href}")
    for m in re.finditer(r'<a href="(http[^"]+)"([^>]*)>', h):
        if not m.group(1).startswith("https://"): fails.append(f"{p}: non-https link {m.group(1)}")
        if "noopener" not in m.group(2) and "pomegranatecultivation.com" not in m.group(1) and "gujaratbio.com" not in m.group(1) and "wa.me" not in m.group(1): fails.append(f"{p}: external link without noopener {m.group(1)}")
    for m in re.finditer(r"<img\b([^>]*)>", h):
        am = re.search(r'alt="([^"]*)"', m.group(1))
        if not am or not am.group(1).strip(): fails.append(f"{p}: image without alt text")
    for pat, why in FORBID:
        if why.startswith("page:") and why[5:] != p: continue
        if pat in h: fails.append(f"{p}: forbidden phrase '{pat}' ({why})")
    print(f"{p}: h1={n1} ld={types} words={len(re.sub(r'<[^>]+>',' ',h).split())}")
print("FAILS:" if fails else "QA OK")
for f in fails: print(" -", f)
sys.exit(1 if fails else 0)
