"""Article template for long-form guide pages (1,200+ words). Pages are plain data modules; this file renders them.
Structure follows top agri/pest guides (UC IPM, TNAU, Cornell, CABI): quick answer, in-page contents, identify, causes,
what to do, look-alikes, FAQ (People Also Ask), related searches, sources, reviewer."""
import html
import re

esc = html.escape
REVIEWER = ("<b>Author:</b> Gujarat Bio Organics editorial team. <b>Technical reviewer:</b> Gafar Laiya, Founder and CEO, "
            "Gujarat Bio Organics (sign-off pending). <b>Last updated:</b> 30 November 2026.")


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
    toc = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t, _ in pg["SECTIONS"]) + '<li><a href="#faq">Questions farmers ask</a></li><li><a href="#sources">Sources and reviewer</a></li>'
    secs = ""
    for i, t, h in pg["SECTIONS"]:
        secs += f'<section class="art-sec" id="{i}"><h2>{esc(t)}</h2>{h}</section>'
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in pg["FAQ"])
    pas = "".join(f'<li><span>{esc(x)}</span></li>' for x in pg.get("PAS", []))
    rel = "".join(f'<a class="card" href="{p}"><span class="tag">Read next</span><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' for p, t, d in pg["RELATED"])
    src = "".join(f"<li>{s}</li>" for s in pg["SOURCES"])
    body_text = pg["QUICK"] + "".join(h for _, _, h in pg["SECTIONS"]) + "".join(a for _, a in pg["FAQ"])
    mins = max(3, round(words(body_text) / 200))
    hero = ""
    if pg.get("IMG"):
        f, alt, cap = pg["IMG"]
        hero = (f'<figure class="fig"><img src="/img/{f}.webp" alt="{esc(alt)}" width="{pg["IMG_WH"][0]}" height="{pg["IMG_WH"][1]}" loading="eager" decoding="async">'
                f'<figcaption>{esc(cap)}</figcaption></figure>')
    out = f"""<div class="container"><article class="art">
<header class="art-head"><p class="pill">{esc(pg['KICKER'])}</p><h1>{esc(pg['H1'])}</h1>
<p class="art-by">Reviewer: Gafar Laiya, Gujarat Bio Organics (sign-off pending) &middot; {mins} min read &middot; Evidence-led, sources listed below</p>
<div class="answer qa"><b>Quick answer</b><p>{pg['QUICK']}</p></div>{hero}</header>
<div class="art-grid"><aside class="art-side"><details class="toc" open><summary>In this guide</summary><ol>{toc}</ol></details></aside>
<div class="art-main">{secs}
<section class="art-sec faq" id="faq"><h2>Questions farmers ask</h2>{faq}</section>
<section class="art-sec" id="related"><h2>People also search for</h2><ul class="chips">{pas}</ul></section>
<section class="art-sec" id="next"><h2>Keep reading</h2><div class="grid3">{rel}</div></section>
<section class="art-sec" id="sources"><h2>Sources and reviewer</h2><ol class="small srcs">{src}</ol>
<p class="small">{REVIEWER}</p>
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
