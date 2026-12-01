"""Article template for long-form guide pages (1,200+ words). Pages are plain data modules; this file renders them.
Structure follows top agri/pest guides (UC IPM, TNAU, Cornell, CABI): quick answer, in-page contents, identify, causes,
what to do, look-alikes, FAQ (People Also Ask), related searches, sources, reviewer."""
import html
import re

esc = html.escape
def reviewer(updated="30 November 2026"):
    return ("<b>Author:</b> Gujarat Bio Organics editorial team. <b>Technical review:</b> pending. No qualified agronomist has "
            f"signed off this page yet. <b>Last updated:</b> {updated}.")


# Evidence labels. Use ev("official") etc. next to a claim so the reader sees the type of evidence without opening the sources.
EVIDENCE = {
    "official": ("Official recommendation", "A published recommendation of an institution (ICAR, NHB, SAU). It applies to the region and conditions that document describes."),
    "trial": ("Peer-reviewed trial", "A result from a field or lab experiment in one place and period. It is not a package of practices."),
    "survey": ("Demonstration or survey", "An observation of real orchards or a demonstration. It shows what happened, not a safe limit."),
    "extension": ("Extension practice", "Common advice from an extension or textbook source, not a regulated recommendation."),
    "company": ("Company programme", "Gujarat Bio Organics' own schedule. Not an institutional recommendation."),
    "unverified": ("Not verified", "We could not check this against the original source. Confirm before relying on it."),
}


def ev(kind, note=""):
    label, tip = EVIDENCE[kind]
    n = f" {note}" if note else ""
    return f'<span class="ev ev-{kind}" title="{esc(tip)}">{label}{n}</span>'


def evidence_legend():
    items = "".join(f'<li>{ev(k)} <span>{esc(v[1])}</span></li>' for k, v in EVIDENCE.items())
    return f'<details class="legend"><summary>What the evidence labels mean</summary><ul>{items}</ul></details>'


def chem_note(text=None):
    return callout("stop", "Not a current use recommendation. Verify the current label.",
                   text or "Any chemical or plant growth regulator named on this page is quoted from an institutional document. "
                   "It is not an approval for your crop. Before use, check the current CIB&amp;RC registration and the product label for crop, target, formulation, dose, method and pre-harvest interval, and ask your KVK or State Agriculture University. For export fruit, check the importing country's residue limits as well.")


def src_item(s):
    """Source entry: legacy plain string, or dict(label, url, type, locator, accessed)."""
    if isinstance(s, str):
        return s
    label = esc(s["label"])
    url = s.get("url")
    if url and url.startswith("https://"):
        label = f'<a href="{esc(url, quote=True)}" rel="noopener noreferrer" target="_blank">{label}</a>'
    extra = []
    if s.get("locator"):
        extra.append(esc(s["locator"]))
    if s.get("type") in EVIDENCE:
        extra.append(ev(s["type"]))
    if s.get("note"):
        extra.append(esc(s["note"]))
    if s.get("accessed"):
        extra.append("checked " + esc(s["accessed"]))
    return label + (" &middot; " + " &middot; ".join(extra) if extra else "")


def table(head, rows, cls="tbl"):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl-wrap"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def callout(kind, title, text):
    return f'<aside class="co co-{kind}"><b>{title}</b><div>{text}</div></aside>'


def steps(items):
    return '<ol class="steps">' + "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in items) + "</ol>"


def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def cards(items):
    """Diagnostic cards: (label, heading, text)."""
    return '<div class="dgrid">' + "".join(
        f'<div class="dcard"><span class="tag">{a}</span><h3>{b}</h3><p>{c}</p></div>' for a, b, c in items) + "</div>"


def media_slot(media, kind, page, subject, framing=""):
    return media(kind, page, subject, framing=framing)


def words(s):
    return len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).split())


def render(pg, media):
    path = pg["PATH"]
    toc = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t, _ in pg["SECTIONS"]) + '<li><a href="#faq">Questions farmers ask</a></li><li><a href="#sources">Sources and review status</a></li>'
    secs = ""
    for i, t, h in pg["SECTIONS"]:
        secs += f'<section class="art-sec" id="{i}"><h2>{esc(t)}</h2>{h}</section>'
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in pg["FAQ"])
    pas = "".join(f'<li><span>{esc(x)}</span></li>' for x in pg.get("PAS", []))
    rel = "".join(f'<a class="card" href="{p}"><span class="tag">Read next</span><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' for p, t, d in pg["RELATED"])
    src = "".join(f"<li>{src_item(s)}</li>" for s in pg["SOURCES"])
    body_text = pg["QUICK"] + "".join(h for _, _, h in pg["SECTIONS"]) + "".join(a for _, a in pg["FAQ"])
    mins = max(3, round(words(body_text) / 200))
    hero = ""
    if pg.get("IMG"):
        f, alt, cap = pg["IMG"]
        hero = (f'<figure class="fig"><img src="/img/{f}.webp" alt="{esc(alt)}" width="{pg["IMG_WH"][0]}" height="{pg["IMG_WH"][1]}" loading="eager" decoding="async">'
                f'<figcaption>{esc(cap)}</figcaption></figure>')
    out = f"""<div class="container"><article class="art">
<header class="art-head"><p class="pill">{esc(pg['KICKER'])}</p><h1>{esc(pg['H1'])}</h1>
<p class="art-by">Technical review: pending &middot; {mins} min read &middot; Evidence-led, sources listed below</p>
<div class="answer qa"><b>Quick answer</b><p>{pg['QUICK']}</p></div>{hero}</header>
<div class="art-grid"><aside class="art-side"><details class="toc" open><summary>In this guide</summary><ol>{toc}</ol></details></aside>
<div class="art-main">{secs}
<section class="art-sec faq" id="faq"><h2>Questions farmers ask</h2>{faq}</section>
<section class="art-sec" id="related"><h2>People also search for</h2><ul class="chips">{pas}</ul></section>
<section class="art-sec" id="next"><h2>Keep reading</h2><div class="grid3">{rel}</div></section>
<section class="art-sec" id="sources"><h2>Sources and review status</h2>{evidence_legend()}<ol class="small srcs">{src}</ol>
<p class="small">{reviewer(pg.get("UPDATED", "30 November 2026"))}</p>
<p class="small">This page is general information from published research. Doses are what the cited institutions recommend, not a prescription for your garden. Pesticide use must follow the current registered label. Ask your Krishi Vigyan Kendra or State Agriculture University for local advice.</p></section>
</div></div></article></div>"""
    return out


def schemas(site, pg):
    return [
        {"@type": "Article", "headline": pg["H1"], "description": pg["DESC"], "inLanguage": "en-IN", "mainEntityOfPage": site + pg["PATH"],
         "author": {"@type": "Organization", "name": "Gujarat Bio Organics editorial team"},
         "publisher": {"@type": "Organization", "name": "PomegranateCultivation.com"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in pg["FAQ"]]},
    ]
