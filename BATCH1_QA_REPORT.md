# Batch 1 QA report
Date 1 Dec 2026. Build: `python3 build.py` OK (11 pages). Unit tests: `node tests/calc.test.js` pass (fertilizer presets, grades, DAP N credit, oversupply, validation, drip run time). Site QA: `python3 tools/qa_check.py` OK: one h1 per page, unique titles, canonicals and sitemap match, JSON-LD parses, FAQ schema equals visible FAQ, no broken internal links, external links https + noopener, forbidden phrases absent ("Four institutions", "2 to 2.5 ml", blanket pH rule).

## Status: QA PENDING (source verification required)
Not claimed as 8/10. Critical criteria not met: technical reviewer sign-off (none), live verification of FAQ Q numbers/page numbers, CIB&RC status of ethephon, URL reachability. See BATCH1_SOURCE_CONFLICTS.md.

## Scores (self-assessed, 100-point rubric, before -> after)
| Page | Before | After (provisional) |
|---|---|---|
| Fertilizer | ~55 | ~78 |
| Bahar | ~50 | ~76 |
| Irrigation | ~52 | ~77 |
Ceiling held below 80 until review and source checks are done.

## Manual checks still needed
Mobile table scroll in a real browser; calculator in browser (logic tested in Node, UI wiring not browser-tested); click every source link.
