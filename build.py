#!/usr/bin/env python3
"""pomegranatecultivation.com static build: python3 build.py -> dist/.
Wave 1: home, about, nine long guides (two with calculators). Pages are indexable and in the sitemap (LIVE = True)."""
import html, json, os, shutil
from urllib.parse import quote

SITE = "https://pomegranatecultivation.com"
ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
WA = "919978791167"
PHONE = "+91 99787 91167"
TODAY = "2026-11-30"
LIVE = True
GTM_ID = "GTM-K8SZ739P"
esc = html.escape
SITEMAP = []

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="18" r="10" fill="#9B2335"/><path d="M11 9l2.5 3L16 8l2.5 4L21 9l-1 5H12z" fill="#5E1423"/>'
        '<path d="M16 28c-3-2-4-6-3-10M16 28c3-2 4-6 3-10" fill="none" stroke="#F9ECEE" stroke-width="1.4" stroke-linecap="round"/></svg>')
ICON = {"home": '<svg viewBox="0 0 24 24"><path d="M3 11l9-8 9 8M5 10v10h14V10"/></svg>', "diag": '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/></svg>',
        "calc": '<svg viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/></svg>',
        "farm": '<svg viewBox="0 0 24 24"><path d="M12 21V9M12 9c0-4 3-6 7-6 0 4-3 6-7 6zM12 13c0-3-2-5-6-5 0 3 2 5 6 5z"/></svg>', "ask": '<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/></svg>'}

from pages import NAV, BOTTOM, HOME_PROBLEMS, HOME_TOOLS, JOURNEY, BENTO
import article
import content_fertilizer, content_bahar, content_irrigation, content_blight, content_wilt, content_diseases, content_varieties, content_spacing, content_cracking
ARTICLES = [content_fertilizer, content_bahar, content_irrigation, content_blight, content_wilt, content_diseases, content_varieties, content_spacing, content_cracking]
PARENT = {m.PATH: ("/", "Home") for m in ARTICLES}


def wa(text):
    return f"https://wa.me/{WA}?text={quote(text)}"


def shell(path, title, desc, body, crumbs=None, live=True, schemas=None, scripts="", image=None):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == path else ""}>{esc(t)}</a>' for h, t in NAV)
    bot = "".join(f'<a href="{h}"{" aria-current=page" if h == path else ""}>{ICON[i]}<span>{esc(t)}</span></a>' for h, t, i in BOTTOM)
    sch = list(schemas or [])
    crumbh = ""
    if crumbs:
        crumbh = '<p class="crumb">' + " / ".join(f'<a href="{h}">{esc(t)}</a>' for h, t in crumbs) + f" / {esc(title.split('|')[0].strip())}</p>"
        items = [{"@type": "ListItem", "position": i + 1, "name": t, "item": SITE + h} for i, (h, t) in enumerate(crumbs)]
        items.append({"@type": "ListItem", "position": len(items) + 1, "name": title.split("|")[0].strip(), "item": SITE + path})
        sch.append({"@type": "BreadcrumbList", "itemListElement": items})
    ld = "".join(f'<script type="application/ld+json">{json.dumps(dict({"@context": "https://schema.org"}, **s), ensure_ascii=False)}</script>' for s in sch)
    robots = "" if live else '<meta name="robots" content="noindex,nofollow">'
    og_img = f'<meta property="og:image" content="{SITE}/img/{image}.webp">' if image else ""
    fonts = "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Manrope:wght@700;800&display=swap"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{SITE}{path}">{robots}
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:site_name" content="PomegranateCultivation.com"><meta property="og:locale" content="en_IN">{og_img}
<meta name="theme-color" content="#5E1423"><link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<script src="/gtm-init.js" async></script><script>window.GBO_CFG={{pageType:"",pixel:"",consentKey:"gbo_consent"}};</script><script src="/gbo-track.js?v={TODAY}" defer></script><link rel="stylesheet" href="{fonts}"><link rel="stylesheet" href="/styles.css?v={TODAY}">{ld}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="container"><a class="brand" href="/">{LOGO}PomegranateCultivation.com</a><nav class="nav" aria-label="Main">{nav}</nav></div></header>
<main id="main">{crumbh and '<div class="container">' + crumbh + '</div>'}{body}</main>
<footer class="foot"><div class="container"><div class="grid">
<div><b>PomegranateCultivation.com</b>A free pomegranate farming guide for Indian farmers, by <a href="https://www.gujaratbio.com/">Gujarat Bio Organics Pvt. Ltd.</a>, Bhavnagar, Gujarat. Working with farmers since 2006.</div>
<div><b>Grow</b><a href="/pomegranate-varieties/">Varieties</a><br><a href="/pomegranate-spacing/">Spacing and plants per acre</a><br><a href="/pomegranate-bahar/">Bahar</a><br><a href="/pomegranate-irrigation/">Irrigation</a></div>
<div><b>Feed and protect</b><a href="/pomegranate-fertilizer/">Fertilizer and calculator</a><br><a href="/pomegranate-diseases/">Diseases and pests</a><br><a href="/bacterial-blight/">Bacterial blight</a><br><a href="/pomegranate-wilt/">Wilt</a><br><a href="/fruit-cracking/">Fruit cracking</a></div>
<div><b>Help</b><a href="{wa('Hello, I grow pomegranate. I have a question:')}" rel="nofollow">WhatsApp {PHONE}</a><br><a href="/about/">About this site</a><br><a href="https://www.gujaratbio.com/products/immunity-pomegranate-special">Immunity Pomegranate Special</a><br><a href="mailto:sales@gujaratbio.com">sales@gujaratbio.com</a></div>
</div><p>General guidance from published research and official recommendations. Always follow the product label and your local KVK or state agriculture department. Results vary with soil, water, weather and care. No yield or income is guaranteed.</p></div></footer>
<nav class="bottom" aria-label="Quick">{bot}</nav>
{scripts}</body></html>"""


def write(path, text, live=True):
    out = os.path.join(DIST, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(DIST, path.strip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(text)
    if live and LIVE and path.endswith("/"):
        SITEMAP.append(path)


def gallery(items):
    return '<div class="gal">' + "".join(f'<figure><img src="/img/{f}.webp" alt="{esc(a)}" width="{w}" height="{h}" loading="lazy" decoding="async"><figcaption>{esc(c)}</figcaption></figure>' for f, a, c, w, h in items) + "</div>"


def home():
    problems = "".join(f'<a class="card problem" href="{h}"><span class="n">{i + 1}</span>{esc(t)}</a>' for i, (t, h) in enumerate(HOME_PROBLEMS))
    tools = "".join(f'<a class="card" href="{h}"><span class="tag">Free tool</span><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' for t, d, h in HOME_TOOLS)
    journey = "".join(f'<li><a href="{h}">{esc(s)}</a></li>' for s, h in JOURNEY)
    bento = "".join(f'<a class="card {w}" href="{h}"><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' for t, d, h, w in BENTO)
    gal = gallery([("pomegranate-fruit-cluster-immunity-programme", "Cluster of red pomegranate fruits on a branch", "Fruit on the tree", 512, 512),
                   ("pomegranate-orchard-fruit-immunity-programme", "Red pomegranates ripening on a tree", "Orchard fruit", 512, 512),
                   ("pomegranate-red-fruit-on-branch", "Red pomegranates on a leafy branch", "Fruit on a branch", 720, 960)])
    body = f"""<section class="hero"><div class="container"><div>
<h1>Everything You Need to Grow a Better Pomegranate Orchard.</h1>
<p class="lead">Fertilizer doses, bahar timing, irrigation, disease and pest identification, varieties and spacing, all from ICAR, NHB and state university sources, with free calculators.</p>
<div class="actions"><a class="btn btn-primary" href="/pomegranate-fertilizer/">Fertilizer calculator</a><a class="btn btn-ghost" href="/pomegranate-diseases/">Find the problem in my orchard</a></div></div>
<figure class="fig"><img src="/img/pomegranate-fruit-on-tree-immunity-programme-1.webp" alt="Large red pomegranate fruit hanging among green leaves" width="1280" height="830" loading="eager" decoding="async"><figcaption>Pomegranate fruit on the tree. Photo: Gujarat Bio Organics farm visit.</figcaption></figure></div></section>
<section class="section"><div class="container"><h2>What do you need help with today?</h2><div class="grid g6">{problems}</div></div></section>
<section class="section alt"><div class="container"><h2>Free farmer tools</h2><div class="grid g3">{tools}</div></div></section>
<section class="section"><div class="container"><h2>Your orchard journey</h2><ol class="journey">{journey}</ol></div></section>
<section class="section alt"><div class="container"><h2>Knowledge centre</h2><div class="bento">{bento}</div></div></section>
<section class="section"><div class="container"><h2>The Immunity pomegranate programme</h2>
<p>Gujarat Bio Organics makes Immunity Pomegranate Special, a crop-specific biostimulant and bio fertilizer, with Immunity Gold and Immunity Granules. The 13-step schedule, from 30 days before flowering to one month before harvest, is on the fertilizer page, shown apart from the institutional doses because it is a company programme.</p>
{gal}
<div class="actions"><a class="btn btn-primary" href="/pomegranate-fertilizer/#immunity">See the Immunity schedule</a><a class="btn btn-ghost" href="{wa('Hello, I grow pomegranate. Please send me the Immunity schedule for my farm.')}" rel="nofollow">WhatsApp {PHONE}</a></div>
<p class="small">Photos are from Gujarat Bio Organics farm visits. Fruit size and colour vary with variety, soil, water and care, and no result is guaranteed.</p></div></section>
<section class="section alt"><div class="container grid g2">
<div class="notice"><b>More guides are coming.</b> Harvest and post-harvest handling, economics, markets, export and government schemes are being prepared from sourced research and will be added here.</div>
<div class="notice"><b>Prices and schemes.</b> Shown only with a source and a date. We do not print stale or invented prices.</div></div></section>
<section class="section"><div class="container"><h2>Ask the pomegranate expert</h2><p>Questions about your orchard? Send photos and details to the Gujarat Bio Organics team on WhatsApp.</p>
<div class="actions"><a class="btn btn-primary" href="{wa('Hello, I grow pomegranate. I have a question:')}" rel="nofollow">WhatsApp {PHONE}</a></div></div></section>"""
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "PomegranateCultivation.com (by Gujarat Bio Organics)", "url": SITE + "/", "logo": SITE + "/icon.svg", "telephone": PHONE,
           "email": "sales@gujaratbio.com",
           "parentOrganization": {"@type": "Organization", "name": "Gujarat Bio Organics Pvt. Ltd.", "url": "https://www.gujaratbio.com/"},
           "sameAs": ["https://www.gujaratbio.com/", "https://www.gujaratbio.com/products/immunity-pomegranate-special", "https://bananafarming.in/", "https://mangofarming.in/", "https://coconutfertilizer.in/"]}
    site = {"@type": "WebSite", "name": "PomegranateCultivation.com", "url": SITE + "/", "inLanguage": "en-IN", "publisher": {"@id": SITE + "/#org"}}
    write("/", shell("/", "Pomegranate Farming in India: Guide, Fertilizer, Tools",
                     "Pomegranate fertilizer dose, bahar, irrigation, blight, wilt, varieties and spacing for Indian farmers from ICAR, NHB and university sources, with free calculators.",
                     body, None, schemas=[org, site], image="pomegranate-fruit-on-tree-immunity-programme-1"))


def about():
    body = f"""<div class="container reading section"><h1>About PomegranateCultivation.com</h1>
<p class="lead">A free pomegranate farming guide for Indian farmers, written from published research and official recommendations.</p>
<h2>Who runs this site</h2><p>The site is run by <a href="https://www.gujaratbio.com/">Gujarat Bio Organics Pvt. Ltd.</a>, a manufacturer of organic fertilizers and biostimulants in Bhavnagar, Gujarat, working with farmers since 2006. Gujarat Bio Organics makes the Immunity range, including Immunity Pomegranate Special. Because we sell products, the Immunity schedule on the fertilizer page is clearly marked as a company schedule and is kept apart from the institutional recommendations.</p>
<h2>How the guides are made</h2><p>Each guide draws on ICAR-NRCP Solapur, ICAR-CIAH Bikaner, NHB, MANAGE, TNAU, state agriculture department and peer-reviewed sources, and lists them at the foot of the page. Every statement is meant to be traceable. Where we could not verify something, such as a Gujarat or Karnataka university fertilizer table, or the current CIB&amp;RC pesticide lists, we say so instead of guessing. We name chemical molecules, never brands, in the agronomy guides.</p>
<h2>What we do not do</h2><p>We do not promise yields or income. Farmer experiences are individual and results vary with soil, water, weather and care. We do not give a pesticide dose as settled unless it is on the current label. Always follow the pack label and ask your Krishi Vigyan Kendra or state agriculture department for advice for your district.</p>
<h2>Technical review</h2><p>Technical reviewer: Gafar Laiya, Founder and CEO, Gujarat Bio Organics (sign-off pending). Pages show the date they were last updated.</p>
<h2>Contact</h2><p>WhatsApp <a href="{wa('Hello, I grow pomegranate. I have a question:')}" rel="nofollow">{PHONE}</a> or write to <a href="mailto:sales@gujaratbio.com">sales@gujaratbio.com</a>. Gujarat Bio Organics Pvt. Ltd., 110 Shopper's Plaza, Parimal Chowk, Waghawadi Road, Bhavnagar 364002.</p></div>"""
    write("/about/", shell("/about/", "About this site | PomegranateCultivation.com", "Who runs PomegranateCultivation.com, how the guides are sourced and what the site does not do.", body, [("/", "Home")]))


if __name__ == "__main__":
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "img"))
    shutil.copy(os.path.join(ROOT, "src", "styles.css"), DIST)
    for f in ("calc.js", "calc-ui.js"):
        shutil.copy(os.path.join(ROOT, "src", f), DIST)
    for f in os.listdir(os.path.join(ROOT, "img")):
        shutil.copy(os.path.join(ROOT, "img", f), os.path.join(DIST, "img", f))
    open(os.path.join(DIST, "icon.svg"), "w").write(LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"').replace("<svg ", '<svg width="64" height="64" ', 1))
    open(os.path.join(DIST, "5b01c0b2c3da491ca8bc0515be60c029.txt"), "w").write("5b01c0b2c3da491ca8bc0515be60c029")
    open(os.path.join(DIST, "gtm-init.js"), "w").write("window.dataLayer=window.dataLayer||[];window.dataLayer.push({'gtm.start':new Date().getTime(),event:'gtm.js'});var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtm.js?id=%s';document.head.appendChild(s);\n" % GTM_ID)
    shutil.copy(os.path.join(ROOT, "src", "gbo-track.js"), os.path.join(DIST, "gbo-track.js"))
    home()
    about()
    for a in ARTICLES:
        pg = vars(a)
        scripts = '<script src="/calc.js"></script><script src="/calc-ui.js"></script>\n' if pg.get("SCRIPTS") else ""
        write(a.PATH, shell(a.PATH, a.TITLE, a.DESC, article.render(pg, None), [("/", "Home")], schemas=article.schemas(SITE, pg), scripts=scripts, image=a.IMG[0]))
    write("/404.html", shell("/404.html", "Page not found | PomegranateCultivation.com", "This page does not exist.",
                             '<div class="container reading section"><h1>This page does not exist</h1><p>Try the <a href="/">home page</a> or the <a href="/pomegranate-diseases/">disease finder</a>.</p></div>'), live=False)
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in SITEMAP) + "</urlset>\n"
    open(os.path.join(DIST, "sitemap.xml"), "w").write(sm)
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    csp = "; ".join(["default-src 'self'", "script-src 'self' https://www.googletagmanager.com", "style-src 'self' https://fonts.googleapis.com", "font-src https://fonts.gstatic.com", "img-src 'self' data: https://www.google-analytics.com https://*.google-analytics.com https://www.googletagmanager.com",
                     "connect-src 'self' https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com", "object-src 'none'", "base-uri 'self'", "form-action 'self'", "frame-ancestors 'none'"])
    hdr = ["/*", "  X-Content-Type-Options: nosniff", "  Referrer-Policy: strict-origin-when-cross-origin", "  Strict-Transport-Security: max-age=31536000; includeSubDomains",
           "  X-Frame-Options: DENY", "  Permissions-Policy: camera=(), microphone=(), geolocation=()", "  Content-Security-Policy: " + csp,
           "/styles.css", "  Cache-Control: public, max-age=86400", "/calc.js", "  Cache-Control: public, max-age=86400", "/calc-ui.js", "  Cache-Control: public, max-age=86400",
           "/img/*", "  Cache-Control: public, max-age=604800"]
    open(os.path.join(DIST, "_headers"), "w").write("\n".join(hdr) + "\n")
    print("built", len(SITEMAP), "pages in sitemap, live =", LIVE)
