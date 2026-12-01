#!/usr/bin/env python3
"""Fixture test: proves the regress_check rules catch the patterns they are meant to prohibit and do not flag the approved wording.
Usage: python3 tools/regress_selftest.py"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ns = {"__file__": ROOT + "/tools/regress_check.py"}
exec(open(ROOT + "/tools/regress_check.py", encoding="utf-8").read().split("fails = []")[0], ns)
RULES = ns["RULES"]
def hits(t, label="x"):
    return [n for n, rx, only in RULES if (not only or only in label) and re.search(rx, t, re.I)]
MUST_FAIL = [
 "Calcium and boron: soil gypsum 1.14 kg per tree with magnesium sulphate 300 g per tree; foliar boric acid 0.2 to 0.25%, calcium, or a chelated micronutrient mix at 3 g per litre",
 "foliar boric acid 0.2 to 0.25%", "foliar boric acid 0.2\u20130.25%", "boric acid 0.2 - 0.25 %", "boric acid at 0.2%", "0.2% boric acid", "boron spray at 0.3 per cent",
 "a chelated micronutrient mix at 3 g per litre", "Boric acid 2.5 g per litre, three sprays: before bud and twice at 30-day gaps",
 "ICAR-NRCP says a tree with more than 25% of its canopy wilting cannot be saved.", "What is the formalin dose for a wilt pit?",
]
MUST_PASS = [
 "The ICAR-NRCP advisory records boric acid at 2.5 g per litre in its flowering and fruit-setting section (PDF pp. 3 to 4).",
 "ICAR-CIAH reports fruit cracking costing 25 to 60% of the crop in arid and semi-arid orchards.",
 "Boron has a narrow margin between enough and toxic, so test first.",
]
bad = 0
for t in MUST_FAIL:
    if not hits(t, "dist/fruit-cracking/index.html"): print("SCANNER MISSED:", t[:90]); bad += 1
for t in MUST_PASS:
    h = hits(t, "dist/fruit-cracking/index.html")
    if h: print("FALSE POSITIVE:", h, t[:90]); bad += 1
print(f"regress_selftest: {len(MUST_FAIL)} must-fail and {len(MUST_PASS)} must-pass fixtures, {bad} problems")
sys.exit(1 if bad else 0)
