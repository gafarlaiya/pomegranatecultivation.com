#!/usr/bin/env python3
"""Regression scan for content that must not return. Usage: python3 tools/regress_check.py
SCOPE (public output): every dist/**/*.html (body, meta, JSON-LD, FAQ) plus the public content sources content_*.py, sources.py, article.py, build.py.
EXCEPTIONS: internal registers (BATCH*.md, ROUND3_*.md, docs/**) are NOT scanned, because they must be able to quote historical source wording.
Each rule is (name, regex, applies-to page substring or None). A match in public output fails the run."""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(p): return open(p, encoding="utf-8").read()
def text(h): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))
files = {p: read(p) for p in glob.glob(ROOT + "/dist/**/*.html", recursive=True)}
srcs = {p: read(p) for p in [ROOT + "/" + n for n in ("sources.py", "article.py", "build.py")] + glob.glob(ROOT + "/content_*.py")}
DOSE = r"\d+(\.\d+)?\s*(ml|mL|g|kg|L|litres?)\s*(/|per)\s*(L|litre|liter|plant|tree|pit|ha|hectare|acre)\b"
RULES = [
 ("absolute 'cannot be saved' wording", r"cannot be (saved|recovered|cured)|can(not|'t) be saved|cannot recover|beyond saving", None),
 ("formalin anywhere in public output", r"formalin|formaldehyde", None),
 ("wilt page: pesticide names with doses", r"(propiconazole|chlorpyrifos|tebuconazole|tricyclazole|fluensulfone|fluopyram|carbendazim)[^.]{0,120}" + DOSE, "pomegranate-wilt"),
 ("any public page: drench/pit dose instruction", r"(drench|pit)[^.]{0,80}" + DOSE, None),
 ("bahar page: ethephon rate", r"(ethephon|ethrel)[^.]{0,200}" + DOSE, "pomegranate-bahar"),
 ("bahar page: ml per litre/ml/L at all", r"\bml(\s*per\s*litre|/L)\b", "pomegranate-bahar"),
 ("unsupported three-spray boron schedule", r"three sprays|twice at 30|30-day gaps?|before bud and twice", None),
 ("unverified 0.2% boric acid rate in public output", r"0\.2\s*%[^.]{0,60}boric|boric[^.]{0,80}0\.2\s*%|boron[^.]{0,80}0\.2\s*%", None),
 ("boric acid/boron/borax percentage rate or range", r"(boric acid|boron|borax)(?:[^.]|(?<=\d)\.(?=\d)){0,100}?(?<![\d.])(0?\.\d+|[01](\.\d+)?)\s*(%|per\s*cent)|(?<![\d.])(0?\.\d+|[01](\.\d+)?)\s*(to|-|\u2013|\u2014|and)\s*\d+(\.\d+)?\s*(%|per\s*cent)[^.]{0,60}(boric acid|boron|borax)|(?<![\d.])(0?\.\d+|[01](\.\d+)?)\s*(%|per\s*cent)[^.]{0,60}(boric acid|boron|borax)", None),
 ("chelated micronutrient mix dose", r"chelated[^.]{0,80}\d+(\.\d+)?\s*g\b", None),
 ("0.25% presented as equal to the advisory figure", r"2\.5 g per litre\s*\(0\.25%\)", None),
 ("wilt thresholds merged", r"25% canopy loss or dry branches|25% dry branches or canopy loss|more than 25% of (its|the) canopy (wilted|wilting)", None),
 ("stale 'did not re-open' sentence", r"We did not re-open the PDF", None),
]
fails = []
def scan(name, blob, label):
    for rn, rx, only in RULES:
        if only and only not in label: continue
        m = re.search(rx, blob, re.I)
        if m: fails.append(f"{label}: [{rn}] ...{blob[max(0,m.start()-40):m.end()+30]!r}")
for p, h in files.items():
    scan("dist", h if "pomegranate-bahar" in p else h, os.path.relpath(p, ROOT))
for p, s in srcs.items():
    scan("src", s, os.path.relpath(p, ROOT))
# positive checks (only if the page exists)
cr = None
def page(n):
    p = f"{ROOT}/dist/{n}/index.html"
    return text(read(p)) if os.path.exists(p) else None
w = page("pomegranate-wilt")
if w:
    for need, rx in [("item 10 statement", r"more than 25% dry branches, or completely dead plants, should be removed and burnt"),
                     ("item 13 statement with 'preferably'", r"more than 25% canopy loss should preferably be uprooted and burnt"),
                     ("cause-first caveat", r"nutrient (problems|deficienc)[^.]{0,80}(toxicit|irrigation)")]:
        if not re.search(rx, w, re.I): fails.append(f"wilt page missing: {need}")
sp = read(ROOT + "/sources.py")
m = re.search(r"ADVISORY = \{[^\n]*", sp)
if m and not ("PDF p. 3 (gypsum" in m.group(0) and "p. 1" not in m.group(0).replace("pp. 1", "")): fails.append("ADVISORY locator wrong (gypsum must be PDF p. 3)")
m = re.search(r"WILT = \{[^\n]*", sp)
if m and not all(k in m.group(0) for k in ("PDF p. 6, item 10", "PDF p. 7, item 13", "PDF pp. 1 to 2")): fails.append("WILT locators missing")
c = page("fruit-cracking")
if c:
    if not re.search(r"boric acid at 2\.5 g per litre", c): fails.append("cracking page missing attributed 2.5 g/L advisory statement")
    if not re.search(r"PDF pp\. 3 to 4", c): fails.append("cracking page missing advisory locator PDF pp. 3 to 4")
print(f"regress_check: {len(files)} html files, {len(srcs)} source files, {len(RULES)} rules, positive checks run: {bool(w)}")
for f in fails: print(" FAIL", f)
print("REGRESSION OK" if not fails else f"{len(fails)} FAILURES")
sys.exit(1 if fails else 0)
