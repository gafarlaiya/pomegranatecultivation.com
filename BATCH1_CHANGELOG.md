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
- Wilt page ported from the safer Batch 2 version so Batch 1 is safe if merged alone: no formalin, no drench doses, no "cannot be saved"; two separate ICAR-NRCP removal statements (PDF p. 6 item 10; PDF p. 7 item 13; item 10 corrected from p. 5 after independent review) with cause-first caveat.
- Boron on Fertilizer: public 0.2% figure removed (no traceable source); only the advisory 2.5 g per litre statement remains, attributed, with no spray schedule. ADVISORY locators: PDF pp. 3 to 4 boron, PDF p. 3 gypsum/MgSO4.
- build.py hero image optional; tools/qa_check.py alt check; new tools/regress_check.py (scope and exceptions documented in the file).
- docs/ETHEPHON_EVIDENCE_REGISTER.md added; research-run-b.md regulatory wording made dated.

## Round 3 independent-review corrections (1 Dec 2026)
- Wilt item 10 locator PDF p. 5 -> PDF p. 6 (item 13 stays p. 7); regression positive check updated.
- Public 0.2% boric-acid figure removed from Fertilizer; regression rule added blocking an unverified 0.2% boron rate.
- Ethephon advisory locator narrowed to PDF p. 5 (internal register only; public Bahar page stays rate-free).
- Morwal citation unchanged: printed pagination 270 to 276 is correct; the URL filename suffix 280-286 is not article pagination.

## Round 3B corrections (1 Dec 2026, after the independent R3B review)
- C3 had NOT been complete on Batch 1: the Fruit Cracking page still showed 'foliar boric acid 0.2 to 0.25%' and 'chelated micronutrient mix at 3 g per litre'. Now fixed: that table row, the boron paragraph, the FAQ, the timeline lines and the Pavhane source entry were replaced with the source-qualified wording (advisory 2.5 g/L, PDF pp. 3 to 4, no spray count, not shown to be a cracking treatment; gypsum/MgSO4 PDF p. 3). Fertilizer cracking FAQ softened.
- Scanner false negative fixed: new rules for boric acid/boron percentage rates and ranges (0.2 to 0.25%, en-dash, spaced, 'per cent') and for chelated-mix doses; tools/regress_selftest.py fixture test (11 must-fail incl. the exact old row, 3 must-pass); positive check that the cracking page carries the attributed 2.5 g/L statement and PDF pp. 3 to 4.
- Negative test: the new scanner run on the pre-fix Batch 1 commit c737f4c fails on the old row in both dist and content_cracking.py (log: negtest-pre-fix-batch1.txt).
