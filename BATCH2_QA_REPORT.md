# Batch 2 QA report
Date 1 Dec 2026. `python3 build.py` OK. `python3 tools/qa_check.py` OK on all 11 pages (one h1, unique titles, canonicals, sitemap, JSON-LD parse, FAQ schema equals visible FAQ, internal links, https and noopener). `node tests/calc.test.js` pass. Scan of the four pages found no formalin, no pesticide or PGR dose in per-litre or per-hectare form; remaining numeric amounts are a trial yield, and the gypsum/MgSO4 reference attributed to the ICAR-NRCP advisory.

## Status: QA PENDING (source verification required)
No technical reviewer; source PDFs not re-opened; CIB&RC lists not reachable from the workspace. FAQ schema appears only where a matching visible FAQ exists.

## Before and after (self-assessed 100-point rubric, provisional)
| Page | Before | After |
|---|---|---|
| Diseases hub | ~50 | ~74 |
| Bacterial blight | ~52 | ~75 |
| Wilt | ~40 (actionable formalin and off-label drench) | ~74 |
| Fruit cracking | ~55 | ~76 |
Held below 80 until review and verification.

## Confirmation
main and production were not touched; nothing was deployed. Batch 2 is committed only on quality/batch-2-disease-pest-disorders.
