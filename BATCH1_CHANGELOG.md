# Batch 1 changelog (fertilizer, bahar, irrigation)
Branch: quality/batch-1-fertilizer-bahar-irrigation. Not merged, not deployed. main untouched.

## Shared
- article.py: structured sources (label, URL, type, locator, note, accessed) rendered as links with rel="noopener noreferrer"; evidence labels (official, trial, survey, extension, company, unverified) with legend; red "Not a current use recommendation. Verify the current label." callout for any chemical or PGR; byline and footer now say "Technical review: pending. No qualified agronomist has signed off this page yet."
- build.py: About page wording matches; calc scripts load only on pages with SCRIPTS; date 2026-12-01.
- src/styles.css: evidence badges, legend, source link wrapping, table scroll.
- sources.py (new): shared source records so the three pages cite identically.
- tools/qa_check.py (new): h1 count, duplicate titles, canonical, sitemap, JSON-LD parse, FAQ schema = visible FAQ, internal links, https and noopener, forbidden phrases.

## Fertilizer
- Neutral H1/title; "Four institutions" corrected; FYM stated per source; MPKV marked "source verification pending" and removed from calculator presets (3 presets: NRCP, CIAH, TNAU); units explained; calculator states grade assumptions, shows delivered vs target nutrient, warns on DAP oversupply; soil/leaf testing; fertigation arithmetic mismatch (MANAGE table vs target) shown; micronutrient table with source types; organics and biofertilizer handling; Immunity programme shown as a disclosed company programme, no guarantee, step 8 ambiguity flagged; salicylic acid dose removed.
## Bahar
- Source-specific timing table (FAQ Q18, IDIPM, Six-Step special protocol, CIAH hot-arid) with no merged schedule; ethephon removed from quick answer, FAQ and steps, left only in a boxed historical/unverified reference; decision questions; flower and fruit drop diagnosis; two crop-load sources kept separate; operating calendar.
## Irrigation
- Litres table labelled reference only, with limits; ICAR-NRCP calibration method (known run time, 24 h, check 15-20 cm); emitter x L/h run-time formula, worked illustrative example, working calculator plus unit tests; dripper distances labelled as context-specific design guidance; flushing/filter/clogging checklist labelled general practice; stage-wise decision table; FAO vs BIS vs pomegranate evidence vs action table; blanket "pH below 7" rule removed; Barmer survey framed as observational case study; leaching percentage removed (not traceable); ridge-slant kept as qualified; fruit-cracking link.

## Round 3 (1 Dec 2026)
- Wilt page ported from the safer Batch 2 version so Batch 1 is safe if merged alone: no formalin, no drench doses, no "cannot be saved"; two separate ICAR-NRCP removal statements (PDF p. 5 item 10; PDF p. 7 item 13) with cause-first caveat.
- Boron on Fertilizer harmonised (0.2% record vs advisory 2.5 g per litre; relationship not established; no spray schedule). ADVISORY locators: PDF pp. 3 to 4 boron, PDF p. 3 gypsum/MgSO4.
- build.py hero image optional; tools/qa_check.py alt check; new tools/regress_check.py (scope and exceptions documented in the file).
- docs/ETHEPHON_EVIDENCE_REGISTER.md added; research-run-b.md regulatory wording made dated.
