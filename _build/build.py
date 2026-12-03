"""Builds the AltTech Consortium site mockup into the folder above this one.

Run:  python3 build.py
Every page shares the same header, footer and stylesheet (assets/style.css).
All figures come from the current alttechconsortium.in site or the A2W page;
see FIGURES-TO-VERIFY.md before the mockup becomes real copy.
"""
import html as htmllib
import json
import os
import re
from urllib.parse import quote

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

EMAILS = [("Rangarajan VG", "Partnerships", "rangarajan@alttech.foundation"),
          ("Surabhi Jha", "Outreach and Service", "surabhi.jha@alttech.foundation")]
EMAIL = ",".join(e for _, _, e in EMAILS)   # mailto: goes to both
PHONE = "+91 98454 50543"
PHONE_HREF = "+919845450543"
ADDRESS = "252, 2nd Main, 5th Cross, RMV II Stage, Bengaluru, Karnataka 560094"
MAILTO = "mailto:%s?subject=%s&body=%s" % (
    EMAIL,
    quote("Solution framework request - AltTech Consortium"),
    quote("Please send me the questionnaire for a free solution framework.\n\nName:\nSite and city:\n"),
)

# The site's one primary action. Every ESTIMATE_LABEL button points here.
# Swap this for the Google Form link when it exists; nothing else needs to change.
ESTIMATE = "https://docs.google.com/forms/d/e/1FAIpQLSen7A09bEcDXvHorxj-HUjFCj4w2Y9hyWFA2VwX17gultSYMg/viewform"  # questionnaire (Google Form)
ESTIMATE_LABEL = "Get your free solution framework"
ESTIMATE_NOTE = "Free, no obligation. Rough figures are fine. Your free solution framework arrives within 3 working days."

SOLUTION_MENU = [
    ("water.html", "Water · A2W Assured Water", "Zero-capital water, yours in 5 years"),
    ("solar.html", "Energy · Solar + efficiency", "Use less, make your own"),
    ("monitoring.html", "Energy · Power &amp; monitoring", "Fix losses, meter every asset"),
    ("cooling.html", "Air · Cooling &amp; air", "Cleaner air, 15–30% less AC energy"),
]

FOUNDATION = "https://alttech.foundation/"

# ---------------------------------------------------------------- SEO
# The final address of the site. Canonical links, the sitemap, social cards and
# llms.txt all point here. Change it if the site goes live somewhere else.
SITE = "https://www.alttechconsortium.in/"
# While this is a design mockup on GitHub Pages, keep search engines out, so the
# mockup never competes with the real site. Set to True only on the real domain.
INDEXABLE = False
# Launch build: `python3 _build/build.py --launch` writes a ready-to-upload copy of the
# site (no mockup labels, indexing on, redirects for the old site's addresses) to LAUNCH_OUT.
LAUNCH = False
LAUNCH_OUT = os.path.join(os.path.expanduser("~"), "Projects", "consortium-launch")
# Launch preview: `python3 _build/build.py --preview` writes the launch copy, hidden from
# search engines, for review at alttechfoundation.github.io/consortium-launch-preview/.
PREVIEW = False
PREVIEW_OUT = os.path.join(os.path.expanduser("~"), "Projects", "consortium-launch-preview")
ESSAYS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "essays.json")))

KEYWORDS = ["Net Zero Water", "Net Zero Water India", "Net Zero Energy", "Watergy",
            "green technologies", "green building technologies", "water management for buildings",
            "wastewater recycling", "rainwater harvesting", "BOOT water plant", "zero capex water",
            "energy efficiency", "solar for buildings", "HVAC and chiller efficiency",
            "power quality monitoring", "ESG and BRSR water reporting"]

# filename: (title, meta description, page type for structured data)
SEO = {
    "index.html": ("Net Zero Water & Energy in India | AltTech Consortium",
                   "Green technologies for Net Zero Water and Net Zero Energy. We fund, build and run water, energy and air systems for buildings in India. Zero capital.", "home"),
    "solutions.html": ("Green Technologies for Water, Energy & Air | AltTech Consortium",
                   "Green technologies for buildings: Net Zero Water (A2W), solar + efficiency, power monitoring and cooling. Zero capital on BOOT, or capex back in 36 months.", "collection"),
    "water.html": ("Net Zero Water for Buildings in India: A2W | AltTech Consortium",
                   "A2W Assured Water: we fund, build and run your water system for 5 years on BOOT, then it's yours. Reuse, rainwater and compliance, towards Net Zero Water.", "service"),
    "cooling.html": ("Chiller & HVAC Efficiency, Cleaner Air | AltTech Consortium",
                   "Central AC takes nearly 60% of a building's power bill. We re-engineer chillers and air-handling units to use 15–30% less energy and run them on treated water.", "service"),
    "solar.html": ("Net Zero Energy: Solar + Efficiency | AltTech Consortium",
                   "Cut waste first, then make your own power. Efficiency plus on-site solar takes buildings towards Net Zero Energy: 20–70% off the energy bill, zero capital.", "service"),
    "monitoring.html": ("Power Quality & Energy Monitoring | AltTech Consortium",
                   "Fix power quality at the transformer and meter every high-value asset. Save 8–12% of the power lost on your own network, about 25% with full monitoring.", "service"),
    "sectors.html": ("Net Zero Water & Energy for Hotels, Malls, Tech Parks | AltTech",
                   "Hotels, hospitals, malls, tech parks, campuses and factories: where each loses water and energy, and how AltTech Consortium cuts it with guaranteed savings.", "page"),
    "how-it-works.html": ("How It Works: Zero-Capital BOOT Model | AltTech Consortium",
                   "Four steps from your questionnaire to a running water or energy system in 3–6 months. Zero capital on BOOT, or capex paid back in under 36 months.", "page"),
    "about.html": ("About Us: Net Zero Water & Energy Team | AltTech Consortium",
                   "Engineers and economists with 30+ years on zero-energy buildings, 3,000+ energy audits and 200M+ sq ft of sustainability consulting across India.", "about"),
    "give-back.html": ("We Give Back: AltTech Foundation | AltTech Consortium",
                   "Our net proceeds fund sustainability education and action through our sister organisation, AltTech Foundation: Foundation Green, RainReach and WOW.", "page"),
    "resources.html": ("Net Zero Water, Energy & Watergy Essays | AltTech Consortium",
                   "Essays on Net Zero Water, Net Zero Energy and watergy: how India's buildings and cities use water, energy and air, and how to use all three better.", "page"),
    "calculator.html": ("Water & Energy Savings Calculator | AltTech Consortium",
                   "Type in your building's daily water use and monthly power use. See the water, power, carbon and rupees you can save every year.", "page"),
    "contact.html": ("Free Water & Energy Solution Framework | AltTech Consortium",
                   "Answer a short questionnaire. Within 3 working days, get a free solution framework: your building's water, energy, carbon and cost, and how to save on all four.", "contact"),
}
for _e in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "essays.json"))):
    SEO[_e["file"]] = (_e["title"] + " | AltTech Consortium", _e["summary"] + " By Dr Hariharan Chandrashekar.", "article")
SEO["404.html"] = ("Page not found | AltTech Consortium", "This page has moved or no longer exists.", "notfound")
CRUMB = {"water.html": "solutions", "cooling.html": "solutions", "solar.html": "solutions", "monitoring.html": "solutions"}

NAV = [
    ("about", "about.html", "About us"),
    ("solutions", "solutions.html", "Solutions"),
    ("sectors", "sectors.html", "Who we work with"),
    ("how", "how-it-works.html", "How it works"),
    ("contact", "contact.html", "Contact us"),
]


# ---------------------------------------------------------------- helpers
ART = {
    "water": '<svg viewBox="0 0 100 100" aria-hidden="true"><path fill="currentColor" d="M50 6C50 6 16 46 16 65a34 34 0 0 0 68 0C84 46 50 6 50 6z"/><path d="M34 66a16 16 0 0 0 16 16" fill="none" stroke="#16858c" stroke-width="5" stroke-linecap="round"/></svg>',
    "solar": '<svg viewBox="0 0 100 100" aria-hidden="true"><circle fill="currentColor" cx="74" cy="22" r="14"/><path fill="currentColor" d="M10 52h62l18 40H28z"/><path d="M28 52l18 40M46 52l18 40M64 52l18 40M19 72h62" stroke="#16858c" stroke-width="3.5"/></svg>',
    "cooling": '<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="43" fill="none" stroke="currentColor" stroke-width="6"/><g fill="currentColor"><ellipse cx="50" cy="29" rx="11" ry="19"/><ellipse cx="50" cy="29" rx="11" ry="19" transform="rotate(120 50 50)"/><ellipse cx="50" cy="29" rx="11" ry="19" transform="rotate(240 50 50)"/></g><circle cx="50" cy="50" r="7" fill="#16858c"/></svg>',
    "monitoring": '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M12 70a38 38 0 0 1 76 0" fill="none" stroke="currentColor" stroke-width="10" stroke-linecap="round"/><path d="M50 70L72 38" stroke="currentColor" stroke-width="7" stroke-linecap="round"/><circle cx="50" cy="70" r="9" fill="currentColor"/><path d="M50 70L72 38" stroke="#16858c" stroke-width="2.5" stroke-linecap="round"/></svg>',
    "sectors": '<svg viewBox="0 0 100 100" aria-hidden="true"><rect fill="currentColor" x="18" y="8" width="44" height="86" rx="3"/><rect fill="currentColor" x="66" y="40" width="22" height="54" rx="3"/><g fill="#16858c"><rect x="27" y="18" width="9" height="9"/><rect x="44" y="18" width="9" height="9"/><rect x="27" y="36" width="9" height="9"/><rect x="44" y="36" width="9" height="9"/><rect x="27" y="54" width="9" height="9"/><rect x="44" y="54" width="9" height="9"/><rect x="34" y="76" width="12" height="18"/><rect x="72" y="50" width="10" height="8"/><rect x="72" y="66" width="10" height="8"/></g></svg>',
    "how": '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M14 78C26 30 40 30 50 52S74 74 86 22" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><g fill="currentColor"><circle cx="14" cy="78" r="9"/><circle cx="38" cy="38" r="9"/><circle cx="62" cy="64" r="9"/><circle cx="86" cy="22" r="9"/></g></svg>',
}
ART["solutions"] = '<svg viewBox="0 0 100 100" aria-hidden="true"><g fill="currentColor"><rect x="10" y="10" width="36" height="36" rx="6"/><rect x="54" y="10" width="36" height="36" rx="18"/><rect x="10" y="54" width="36" height="36" rx="18"/><rect x="54" y="54" width="36" height="36" rx="6"/></g><path d="M28 20v16M20 28h16" stroke="#16858c" stroke-width="5" stroke-linecap="round"/></svg>'
ART["essay"] = '<svg viewBox="0 0 100 100" aria-hidden="true"><rect fill="currentColor" x="18" y="8" width="64" height="84" rx="6"/><path d="M30 28h40M30 42h40M30 56h40M30 70h24" stroke="#16858c" stroke-width="5" stroke-linecap="round"/></svg>'
ART["calc"] = '<svg viewBox="0 0 100 100" aria-hidden="true"><rect fill="currentColor" x="18" y="6" width="64" height="88" rx="8"/><rect x="28" y="16" width="44" height="18" rx="3" fill="#16858c"/><g fill="#16858c"><circle cx="34" cy="48" r="5"/><circle cx="50" cy="48" r="5"/><circle cx="66" cy="48" r="5"/><circle cx="34" cy="64" r="5"/><circle cx="50" cy="64" r="5"/><circle cx="66" cy="64" r="5"/><circle cx="34" cy="80" r="5"/><circle cx="50" cy="80" r="5"/><rect x="61" y="75" width="10" height="10" rx="2"/></g></svg>'
ART_FOR = {"Savings calculator": "calc", "Solutions": "solutions", "Essay": "essay", "Water · A2W Assured Water": "water", "Solar + efficiency": "solar", "Cooling &amp; air": "cooling",
           "Power &amp; monitoring": "monitoring", "Who we work with": "sectors", "How it works": "how"}


def hero(eyebrow, h1, p, buttons, slim=False, film=False, side=None, plain=False, note=""):
    btns = "".join('<a class="btn %s" href="%s">%s</a>' % (c, h, t) for t, h, c in buttons)
    if film:
        # No autoplay attribute: site.js starts it on desktop only, so phones never download it
        art = ('<div class="hero-film"><video class="film" muted loop playsinline preload="none" '
               'poster="assets/hero-poster.jpg" aria-label="Animation: a building\'s water system, from failing plant to a managed, monitored network">'
               '<source src="assets/hero.mp4" type="video/mp4"><source src="assets/hero.webm" type="video/webm"></video></div>')
        film_btn = ('<button class="film-toggle" type="button" data-state="playing" aria-label="Pause film" hidden>'
               '<svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>'
               '<svg class="i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.4-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg></button>')
    elif plain:
        art = ""
    elif side:
        art = f'<div class="hero-side">{side}</div>'
    else:
        key = ART_FOR.get(eyebrow)
        mark = f'<i class="disc art-icon" data-speed="0.32">{ART[key]}</i>' if key else '<i class="disc" data-speed="0.32"></i>'
        stream = {"water": " stream-water", "solar": " stream-energy", "monitoring": " stream-energy", "cooling": " stream-air"}.get(key, "")
        art = f'<div class="hero-art{stream}" aria-hidden="true" data-speed="0.18"><div class="blk-teal">{mark}</div><div class="blk-sky"></div><div class="blk-coral"></div><div class="blk-earth"></div></div>'
    return f"""
<section class="hero{' slim' if slim else ''}{' plain' if plain else ''}{' has-film' if film else ''}{' has-side' if side else ''}">{art if film else ''}
  <div class="wrap">
    <div class="hero-copy" data-speed="-0.08">
      {"" if (plain or not eyebrow) else f'<p class="eyebrow">{eyebrow}</p>'}
      <h1>{h1}</h1>
      <p>{p}</p>
      {f'<div class="hero-actions">{btns}</div>' if btns else ''}{f'<p class="hero-note">{note}</p>' if note else ''}
    </div>
    {'' if film else art}
  </div>{film_btn if film else ''}
</section>"""


def stats(items, label):
    cells = "".join(f'<div class="stat"><b>{b}</b><span>{s}</span></div>' for b, s in items)
    return f'<section class="stats" aria-label="{label}"><div class="wrap">{cells}</div></section>'


def strip(cls, line, sub, btn, href):
    return f"""
<section class="strip {cls}">
  <div class="wrap">
    <p class="strip-line">{line}<span class="strip-sub">{sub}</span></p>
    <a class="btn {'btn-ink' if cls == 'strip-sun' else 'btn-sun'}" href="{href}">{btn}</a>
  </div>
</section>"""


def head(eyebrow, h2, lead=None, center=False):
    l = f'<p class="lead">{lead}</p>' if lead else ""
    cls = ' class="center"' if center else ""
    return f'<div{cls} data-label="{eyebrow}"><h2>{h2}</h2>{l}</div>'


def cards(items, grid="grid-4", numbered=False, feature_last=False, style="card"):
    """style="card": boxed. style="open": no box, a rule above each item (easier to read, less template-like)."""
    out = []
    for i, (h, p) in enumerate(items, 1):
        cls = "card feature" if feature_last and i == len(items) else ("item" if style == "open" else "card")
        n = f'<span class="num">{"+" if feature_last and i == len(items) else f"{i:02d}"}</span>' if numbered else ""
        out.append(f'<div class="{cls}">{n}<h3>{h}</h3><p>{p}</p></div>')
    return f'<div class="{grid}{" open-grid" if style == "open" else ""}">{"".join(out)}</div>'


def problem(eyebrow, h2, big, big_label, big_p, pains):
    pain_html = "".join(
        f'<li class="pain-row"><h3>{h}</h3><p>{p}</p></li>'
        for h, p in pains
    )
    return f"""
<section>
  <div class="wrap">
    {head(eyebrow, h2)}
    <div class="problem-grid">
      <div class="big-number"><b>{big}</b><span>{big_label}</span><p>{big_p}</p></div>
      <ul class="pain-list">{pain_html}</ul>
    </div>
  </div>
</section>"""


def offer(eyebrow, h2, lead, left_p, flow, specs, stages, bg="bg-white"):
    pills = ' <span class="arrow">→</span> '.join(
        f'<span class="pill{" end" if i == len(flow) - 1 else ""}">{f}</span>' for i, f in enumerate(flow)
    )
    spec_html = "".join(f'<div class="spec"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in specs)
    stage_html = "".join(f'<div class="stage"><small>{s}</small><h3>{h}</h3><p>{p}</p></div>' for s, h, p in stages)
    return f"""
<section class="{bg}">
  <div class="wrap">
    {head(eyebrow, h2, lead)}
    <div class="offer-card">
      <div class="offer-left"><p>{left_p}</p><div class="flow">{pills}</div><dl class="specs">{spec_html}</dl></div>
      <div class="offer-right">{stage_html}<a class="btn btn-sun offer-cta" href="{ESTIMATE}">{ESTIMATE_LABEL} →</a><small class="cta-note">{ESTIMATE_NOTE}</small></div>
    </div>
  </div>
</section>"""


def faq(eyebrow, h2, lead, qas):
    items = "".join(f"<details><summary>{q}</summary>{a if a.startswith('<') else '<p>' + a + '</p>'}</details>" for q, a in qas)
    return f"""
<section>
  <div class="wrap faq-wrap">
    <div data-label="{eyebrow}"><h2>{h2}</h2><p class="lead">{lead}</p>
      <p class="faq-cta"><a class="btn btn-line" href="contact.html">Talk to us →</a></p></div>
    <div class="faq-list">{items}</div>
  </div>
</section>"""


def closing(eyebrow, h2, lead, primary, secondary, steps=None):
    step_html = ("<ol class=\"closing-steps\">" + "".join(f"<li><span>{t}</span></li>" for t in steps) + "</ol>") if steps else ""
    return f"""
<section class="closing" id="contact">
  <div class="wrap">
    <div class="closing-copy" data-label="{eyebrow}">
      <h2>{h2}</h2>
      <p class="closing-lead">{lead}</p>
      {step_html}
      <div class="closing-actions"><a class="btn btn-line" href="{secondary[1]}">{secondary[0]}</a></div>
    </div>
    {ask_card()}
  </div>
</section>"""


def ask_card(level=3):
    return f"""<div class="ask-card">
      <h{level} class="ask-title">Where is your building losing money?</h{level}>
      <p>A free solution framework: how water, energy, carbon and cost connect in your building, and how we save on all four.</p>
      <p class="ask-min">For sites using 50 KLD (50,000 litres a day) or more. The more you use, the more you save.</p>
      <a class="btn btn-sun" href="{ESTIMATE}">{ESTIMATE_LABEL} →</a>
      <small>{ESTIMATE_NOTE}</small>
      <div class="ask-alt"><span>Prefer to talk first?</span><span>Email <a href="mailto:{EMAILS[0][2]}">{EMAILS[0][2]}</a></span><span>Call <a href="tel:{PHONE_HREF}">{PHONE}</a></span></div>
    </div>"""


def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{t}</li>" for t in items) + "</ul>"



# ------------------------------------------------------------ SEO head
def _text(h):
    """HTML fragment -> plain text."""
    return htmllib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))).strip()


def url_for(filename):
    return SITE if filename == "index.html" else SITE + filename


ORG = {
    "@type": "Organization", "@id": SITE + "#org", "name": "AltTech Consortium", "url": SITE,
    "logo": SITE + "assets/logo.png", "image": SITE + "assets/hero-poster.jpg",
    "description": "AltTech Consortium designs, funds, builds and runs green technologies for buildings in India: Net Zero Water, Net Zero Energy and cleaner air, with zero capital on a BOOT model and guaranteed savings.",
    "email": EMAILS[0][2], "telephone": "+91-98454-50543",
    "address": {"@type": "PostalAddress", "streetAddress": "252, 2nd Main, 5th Cross, RMV II Stage",
                "addressLocality": "Bengaluru", "addressRegion": "Karnataka", "postalCode": "560094", "addressCountry": "IN"},
    "areaServed": {"@type": "Country", "name": "India"},
    "knowsAbout": KEYWORDS,
    "contactPoint": [{"@type": "ContactPoint", "contactType": r, "email": e, "telephone": "+91-98454-50543",
                      "areaServed": "IN", "availableLanguage": ["English", "Hindi", "Kannada"]} for _, r, e in EMAILS],
}


def seo_head(key, filename, title, description, body):
    url = url_for(filename)
    t, d = htmllib.escape(title, quote=True), htmllib.escape(description, quote=True)
    graph = [ORG]
    kind = SEO.get(filename, ("", "", "page"))[2]
    if kind == "home":
        graph.append({"@type": "WebSite", "@id": SITE + "#site", "url": SITE, "name": "AltTech Consortium",
                      "publisher": {"@id": SITE + "#org"}, "inLanguage": "en-IN"})
    if kind == "service":
        h1 = re.search(r"<p class=\"eyebrow\">(.*?)</p>", body)
        graph.append({"@type": "Service", "name": _text(h1.group(1)) if h1 else title, "url": url,
                      "description": description, "provider": {"@id": SITE + "#org"},
                      "areaServed": {"@type": "Country", "name": "India"},
                      "serviceType": "Green building technology", "category": "Net Zero water and energy"})
    if kind == "article":
        graph.append({"@type": "Article", "headline": _text(title.split(" | ")[0]), "description": description, "url": url,
                      "inLanguage": "en-IN", "author": {"@type": "Person", "name": "Dr Hariharan Chandrashekar", "jobTitle": "Mentor, AltTech Consortium"}, "publisher": {"@id": SITE + "#org"},
                      "image": SITE + "assets/hero-poster.jpg", "mainEntityOfPage": url})
    if kind == "notfound":
        graph = []
    if kind == "collection":
        graph.append({"@type": "ItemList", "name": "AltTech Consortium solutions", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": _text(n), "url": url_for(h)} for i, (h, n, _) in enumerate(SOLUTION_MENU, 1)]})
    qas = re.findall(r"<details><summary>(.*?)</summary>(.*?)</details>", body, re.S)
    if qas and key != "about":
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": _text(q), "acceptedAnswer": {"@type": "Answer", "text": _text(a)}} for q, a in qas]})
    if filename not in ("index.html", "404.html"):
        crumbs = [("Home", SITE)]
        if filename in CRUMB:
            crumbs.append(("Solutions", url_for("solutions.html")))
        if filename.startswith("essay-"):
            crumbs.append(("Resources", url_for("resources.html")))
        crumbs.append((_text(title.split("|")[0]).strip(), url))
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(crumbs, 1)]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    robots = "index, follow, max-image-preview:large" if INDEXABLE else "noindex, nofollow"
    if kind == "notfound":
        robots = "noindex"
    return f"""<meta name="robots" content="{robots}">
<title>{t}</title>
<meta name="description" content="{d}">
{"" if kind == "notfound" else f'<link rel="canonical" href="{url}">'}
<meta name="theme-color" content="#022323">
<meta property="og:type" content="{"article" if kind == "article" else "website"}">{chr(10) + '<meta property="article:author" content="Dr Hariharan Chandrashekar">' if kind == "article" else ""}
<meta property="og:site_name" content="AltTech Consortium">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/hero-poster.jpg">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="720">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{SITE}assets/hero-poster.jpg">
<link rel="alternate" type="text/plain" title="Summary for AI assistants" href="llms.txt">{chr(10) + '<link rel="alternate" type="text/markdown" title="Site guide for AI assistants" href="ai-guide.md">' if LAUNCH else ""}
{f'<script type="application/ld+json">{ld}</script>' if graph else ""}"""


# ----------------------------------------------------------- page frame
BUILT = {}


def link_questionnaire(body):
    """Make every mention of the questionnaire in running text a link to the form (not inside existing links)."""
    parts = re.split(r"(<a\b.*?</a>|<[^>]+>)", body, flags=re.S)
    for i, part in enumerate(parts):
        if part.startswith("<"):
            continue
        parts[i] = re.sub(r"\b(quick questionnaire)\b", lambda m: f'<a class="inline-link" href="{ESTIMATE}">{m.group(1)}</a>', part)
    return "".join(parts)


def new_tab_form(html):
    """Every link to the questionnaire opens in a new tab, and says so to screen readers."""
    def fix(m):
        attrs, inner = m.group(1), m.group(2)
        if "target=" not in attrs:
            attrs += ' target="_blank" rel="noopener"'
        attrs = re.sub(r'aria-label="([^"]*)"', r'aria-label="\1 (opens in a new tab)"', attrs)
        if "aria-label" not in attrs:
            inner += '<span class="sr-only"> (opens in a new tab)</span>'
        return f"<a{attrs}>{inner}</a>"
    return re.sub(r'<a((?:[^>](?!href=))*?[^>]*href="' + re.escape(ESTIMATE) + r'"[^>]*)>(.*?)</a>', fix, html, flags=re.S)

JUMP_LABELS = {"Savings calculator": "Calculator", "What we do": "Offers", "Green technologies, explained": "Net Zero, explained",
               "Who we work with": "Sectors", "AltTech Consortium": "Get started", "Step 1": "Get started", "Water · A2W": "Get started",
               "What you can hold us to": "Commitments", "The guarantee, in plain words": "The guarantee",
               "All water compliance, handled": "Compliance"}


def _slug(t):
    return re.sub(r"[^a-z0-9]+", "-", htmllib.unescape(t).lower()).strip("-")


def jump_nav(body):
    """Give each section an id and add a 'Jump to' bar of links after the hero.
    Labels come from each section's small label (eyebrow); essays use their subheadings."""
    links, seen = [], set()
    parts = re.split(r"(<section\b[^>]*>)", body)
    for i in range(1, len(parts), 2):
        tag, inner = parts[i], parts[i + 1]
        if 'class="hero' in tag:
            continue
        m = re.search(r'data-label="([^"]+)">\s*<h2', inner) or re.search(r'<p class="eyebrow">([^<]+)</p>\s*<h2', inner)
        if not m:
            continue
        label = "Get started" if 'class="closing"' in tag else JUMP_LABELS.get(htmllib.unescape(m.group(1)), htmllib.unescape(m.group(1)))
        idm = re.search(r'id="([^"]+)"', tag)
        sid = idm.group(1) if idm else "s-" + _slug(label)
        if sid in seen:
            continue
        seen.add(sid)
        if not idm:
            parts[i] = tag[:-1] + f' id="{sid}">'
        links.append((sid, label))
    body = "".join(parts)
    # sector rows: one link per sector
    sectors = re.findall(r'<div class="sector" id="([^"]+)">.*?<h2 class="sector-name">([^<]+)</h2>', body, re.S)
    if sectors:
        links = [(sid, htmllib.unescape(name)) for sid, name in sectors]
        if 'id="more"' in body:
            links.append(("more", "And many more"))
    # essays: subheadings inside the article
    heads = re.findall(r"<h2>([^<]+)</h2>", body)
    if '<article class="essay"' in body and len(heads) >= 3:
        links = []
        for h in heads:
            sid = "s-" + _slug(h)[:40]
            body = body.replace(f"<h2>{h}</h2>", f'<h2 id="{sid}">{h}</h2>', 1)
            lab = htmllib.unescape(h).rstrip(".?!…")
            if len(lab) > 30:
                lab = " ".join(lab[:30].split(" ")[:-1]) + "…"
            links.append((sid, lab))
    if len(links) < 3:
        return body
    chips = "".join(f'<a href="#{sid}"><span>{htmllib.escape(lab)}</span></a>' for sid, lab in links)
    bar = f'<nav class="jump" aria-label="On this page"><div class="wrap"><div class="jump-links">{chips}</div></div></nav>'
    # place it right after the hero (and the stats band, if one follows)
    m = re.search(r'</section>(\s*<section class="stats"[^>]*>.*?</section>)?', body, re.S)
    return body[:m.end()] + bar + body[m.end():] if m else body


def page(key, filename, title, description, body, base=None):
    if filename in SEO:
        title, description = SEO[filename][0], SEO[filename][1]
    BUILT[filename] = (title, description, body)
    body = link_questionnaire(body)
    body = jump_nav(body)
    parts = []
    for k, h, t in NAV:
        cur = ' aria-current="page"' if k == key else ""
        if k == "solutions":
            subs = "".join(
                '<a href="%s"%s><b>%s</b><span>%s</span></a>' % (sh, ' aria-current="page"' if sh == filename else "", st, sd)
                for sh, st, sd in SOLUTION_MENU)
            parts.append(f'''<div class="dd">
        <a class="dd-link" href="{h}"{cur}>{t}</a><button class="dd-btn" type="button" aria-expanded="false" aria-controls="dd-solutions" aria-label="Show the four solutions"><i aria-hidden="true"></i></button>
        <div class="dd-panel" id="dd-solutions">{subs}<a class="dd-all" href="{h}"{' aria-current="page"' if filename == h else ""}>All solutions →</a></div>
      </div>''')
        else:
            parts.append('<a href="%s"%s>%s</a>' % (h, cur, t))
    links = "".join(parts)
    html = f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{f'<base href="{base}">' if base else ""}{seo_head(key, filename, title, description, body)}
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" href="assets/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800;900&family=Literata:opsz,wght@7..72,400;7..72,500;7..72,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{"" if LAUNCH else '<div class="mock-bar">Design mockup · not the live AltTech Consortium website</div>'}
<header class="nav">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="AltTech Consortium, home"><img src="assets/logo-white.png" alt="AltTech Consortium" width="489" height="155"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav-links"><span class="menu-icon" aria-hidden="true"><i></i><i></i><i></i></span><span class="menu-label">Menu</span></button>
    <nav class="nav-links" id="nav-links" aria-label="Main">{links}<a class="btn btn-sun nav-drawer-cta" href="{ESTIMATE}">{ESTIMATE_LABEL} →</a></nav>
    <a class="btn btn-sun" href="{ESTIMATE}" aria-label="{ESTIMATE_LABEL}">Free solution framework</a>
  </div>
</header>
<main id="main" tabindex="-1">
{body}
</main>
<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <img class="foot-logo" src="assets/logo-white.png" alt="AltTech Consortium" width="489" height="155" loading="lazy">
        <p>AltTech Consortium designs, funds, builds and runs green technologies for buildings in India: Net Zero Water, Net Zero Energy and cleaner air.</p>
        <p>Sister organisation of <a href="https://alttech.foundation/" target="_blank" rel="noopener" class="u">AltTech Foundation ↗</a></p>
      </div>
      <div><h2 class="foot-h">Solutions</h2><ul>
        <li><a href="water.html">Water (A2W)</a></li><li><a href="solar.html">Solar + efficiency</a></li><li><a href="monitoring.html">Power &amp; monitoring</a></li><li><a href="cooling.html">Cooling &amp; air</a></li></ul></div>
      <div><h2 class="foot-h">Company</h2><ul>
        <li><a href="about.html">About us</a></li><li><a href="sectors.html">Who we work with</a></li><li><a href="how-it-works.html">How it works</a></li><li><a href="give-back.html">We give back</a></li><li><a href="resources.html">Resources</a></li><li><a href="calculator.html">Savings calculator</a></li><li><a href="contact.html">Contact us</a></li><li><a href="https://alttech.foundation/" target="_blank" rel="noopener">AltTech Foundation ↗</a></li></ul></div>
      <div><h2 class="foot-h">Contact</h2>
        {"".join(f'<p><a href="mailto:{e}">{e}</a></p>' for _, _, e in EMAILS)}
        <p><a href="tel:{PHONE_HREF}">{PHONE}</a></p>
        <p>{ADDRESS}</p></div>
    </div>
    <div class="foot-bottom"><span>© 2026 AltTech Consortium. All rights reserved.</span>{"" if LAUNCH else "<span>Design mockup for review</span>"}</div>
  </div>
</footer>
<a class="float-cta" href="{ESTIMATE}">{ESTIMATE_LABEL} →</a>
<script src="assets/site.js"></script>
{'<script src="assets/calc.js"></script>' if 'data-calc' in body else ''}
</body>
</html>
"""
    html = new_tab_form(html)
    html = re.sub(r' data-label="[^"]*"', "", html)
    os.makedirs(os.path.dirname(os.path.join(OUT, filename)), exist_ok=True)
    with open(os.path.join(OUT, filename), "w") as f:
        f.write(html)


# ------------------------------------------------------- offer tiles
TILES = [
    ("water.html", "Water", "₹0", "Upfront capital", "A2W Assured Water",
     "On a 5-year BOOT contract (build, own, operate, transfer), we fund, build and run your water system. Then the plant is yours.", True),
    ("solar.html", "Energy", "35–70%", "Less grid power", "Solar + efficiency",
     "Cut waste first, then make your own power. You produce what you consume.", False),
    ("monitoring.html", "Energy", "8–12%", "Less power lost on your own network", "Power &amp; monitoring",
     "Fix power quality at the transformer and meter every asset, so savings stay saved.", False),
    ("cooling.html", "Air", "15–30%", "Off your AC energy", "Cooling &amp; air",
     "We re-engineer central AC and chiller plants, and feed them treated water instead of fresh.", False),
]


def tiles(extra=True):
    out = []
    for href, tag, big, unit, h3, p, flag in TILES:
        out.append(f"""<a class="offer-tile{' flag' if flag else ''}" href="{href}">
      <span class="tag">{tag}</span><b>{big}</b><span class="unit">{unit}</span>
      <h3>{h3}</h3><p>{p}</p>{(ticks(["Volume and quality guaranteed", "All water compliance handled"]) + '<ol class="flag-path"><li><b>Day 1</b><span>₹0 capital. We build and run it.</span></li><li><b>Years 1–3</b><span>Your water price stays at what you pay today.</span></li><li><b>Year 5</b><span>The plant transfers to you.</span></li></ol>') if flag else ''}<span class="more">See how it works →</span></a>""")
    if extra:
        out.append(f"""<div class="offer-tile prompt">
      <h3>Start with your bills</h3>
      <p>Put in your daily water use and monthly power bill. See what each could save.</p>
      <a class="btn btn-ink" href="#s-calculator">Calculate my savings ↓</a></div>""")
    return '<div class="grid-3">' + "".join(out) + '</div><p class="offers-pay">Energy and air: zero capital on BOOT, or invest and earn it back in under 36 months.</p>'


COMMITMENTS = [
    ("Zero capital, or fast payback", "We fund it on a BOOT subscription, or you invest and earn it back in under 36 months."),
    ("Running in 3–6 months", "From signed plan to working system, never longer."),
    ("Savings, guaranteed", "We guarantee the savings, then measure, monitor and manage every one."),
    ("One partner", "Design, finance, build, run and maintain. One contract."),
    ("Net Zero, step by step", "Water and energy plans built for your site, towards Net Zero."),
]


def commitments(bg=""):
    return f"""
<section class="{bg}" id="commitments">
  <div class="wrap">
    {head("What you can hold us to", "Five commitments.", "Whatever we build for you, these come with it.")}
    <ol class="commit-list">{"".join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in COMMITMENTS)}</ol>
    <p class="cta-row"><a class="btn btn-line" href="#guarantee">How the guarantee works →</a><span>Five commitments. One contract. Your choice of capital.</span></p>
  </div>
</section>"""


def guarantee():
    """How the guarantee works, as AltTech's recent client proposals describe it.
    DRAFT: confirm every line against the final contract terms."""
    return f"""
<section class="bg-white" id="guarantee">
  <div class="wrap">
    {head("The guarantee, in plain words", "What “guaranteed” means.")}
    <div class="grid-4 guarantee">
      <div class="card"><h3>Your numbers, verified</h3><p>We check your figures in the diagnostic, then confirm the baseline with six months of digital metering.</p></div>
      <div class="card"><h3>You pay for what's delivered</h3><p>On subscription, every kilolitre is metered at delivery and logged each day, signed by both sides.</p></div>
      <div class="card"><h3>Miss a day, we pay</h3><p>On any day we fall short, we cover that day's tanker cost. Not you.</p></div>
      <div class="card"><h3>On capex, we hold back our fee</h3><p>Part of what you pay us is held back until the savings show up on your meters.</p></div>
    </div>
  </div>
</section>"""


CLIENTS = [  # from the AltTech NetZero deck, "Our clients" (Fluxgen left out on request)
    ("indus.png", "Indus 555-D TMT"), ("bsh.png", "BSH"), ("saint-gobain.png", "Saint-Gobain"),
    ("doyen.png", "Doyen"), ("iskcon.png", "ISKCON"), ("grape-county.png", "Grape County"),
    ("prestige-augusta.png", "Prestige Augusta Club"), ("carlsberg.png", "Carlsberg"),
    ("royal-calcutta-golf-club.png", "Royal Calcutta Golf Club"), ("lion-emblem.png", "Client logo: a lion emblem"),
    ("sisters-good-shepherd.png", "Sisters of the Good Shepherd"),
]

CASES = [  # from the AltTech NetZero deck, "Case studies"; client names withheld on request
    {"photo": "hotel-campus-chennai.jpg", "w": 800, "h": 712, "alt": "Aerial view of the hotel campus in Chennai", "fig": "5.1 crore litres", "fig_unit": "a year from low-carbon sources",
     "where": "A hotel campus, Chennai",
     "what": "4,200 tonnes of CO₂ avoided from 2023 to 2030."},
    {"photo": "villa-enclave-pond.jpg", "w": 386, "h": 290, "alt": "A lined pond at the villa enclave in Bengaluru, storing harvested surface water", "fig": "₹1.6 crore", "fig_unit": "saved a year",
     "where": "A 515-villa enclave, Bengaluru",
     "what": "Every year we harvest 2.5 crore litres of surface water, draw 1.5 crore from shallow wells, and treat and reuse 7.5 crore."},
    {"photo": "glass-unit-hyderabad.jpg", "alt": "A worker on the factory floor", "fig": "₹70 lakh", "fig_unit": "saved a year, on an ₹88 lakh water bill",
     "where": "A glass manufacturing unit, Hyderabad",
     "what": "We source and reuse 5 crore litres a year across the 32-acre campus."},
    {"photo": "golf-club.jpg", "alt": "A lake beside the fairway at a golf club in Kolkata", "fig": "500 KLD", "fig_unit": "of water saved, every day",
     "where": "A golf club, Kolkata",
     "what": "Our drainage and lake plan catches the course's own rain and surface water, so it stops pumping groundwater."},
]


LOGO_DIMS = {'carlsberg.png': (227, 227), 'grape-county.png': (351, 139), 'saint-gobain.png': (278, 152), 'royal-calcutta-golf-club.png': (184, 184), 'doyen.png': (370, 140), 'indus.png': (292, 173), 'iskcon.png': (270, 240), 'bsh.png': (240, 225), 'lion-emblem.png': (240, 240), 'sisters-good-shepherd.png': (139, 141), 'prestige-augusta.png': (342, 183)}


def clients():
    logos = "".join(f'<li><img src="assets/clients/{f}" alt="{a}" width="{LOGO_DIMS[f][0]}" height="{LOGO_DIMS[f][1]}" loading="lazy"></li>' for f, a in CLIENTS)
    echo = "".join(f'<li><img src="assets/clients/{f}" alt="" width="{LOGO_DIMS[f][0]}" height="{LOGO_DIMS[f][1]}" loading="lazy"></li>' for f, a in CLIENTS)
    return f"""
<section class="clients" aria-labelledby="clients-title">
  <div class="wrap">
    <div class="clients-head"><h2 class="clients-title" id="clients-title">Trusted by</h2><button class="logo-toggle" type="button" aria-pressed="false" aria-label="Pause the logos"><svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg><svg class="i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.4-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg></button></div>
    <div class="logo-track"><ul class="logo-wall">{logos}</ul><ul class="logo-wall" aria-hidden="true">{echo}</ul></div>
  </div>
</section>"""


def cases():
    out = []
    for c in CASES:
        out.append(f'<article class="case"><img class="case-photo" src="assets/cases/{c["photo"]}" alt="{c["alt"]}" width="{c.get("w", 800)}" height="{c.get("h", 600)}" loading="lazy">'
                   f'<div class="case-body"><p class="case-fig"><b>{c["fig"]}</b><span>{c["fig_unit"]}</span></p><h3>{c["where"]}</h3><p>{c["what"]}</p>'
                   + ('<dl class="case-pay">' + "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in c["pay"]) + '</dl>' if c.get("pay") else '')
                   + '</div></article>')
    return f"""
<section id="cases">
  <div class="wrap">
    {head("Results", "Sites already saving.", "Four of the sites we've worked on, from a hotel campus to a golf course.")}
    <div class="case-grid" role="region" aria-label="Four client sites">{"".join(out)}</div>
    <p class="case-hint" aria-hidden="true">Swipe to see all four sites →</p>
    <div class="promise">
      <h3>What “guaranteed” means</h3>
      <ul><li>Your baseline is set by six months of digital metering.</li><li>Every kilolitre is metered and logged daily, signed by both sides.</li><li>On any day we fall short, we pay that day's tanker cost.</li><li>On capex, part of our fee waits until the savings show on your meters.</li></ul>
      <a class="btn btn-ink" href="solutions.html#guarantee">Read the full guarantee →</a>
    </div>
  </div>
</section>"""


def calc_band(title="See what your site could save."):
    """Bold inline savings calculator (formulas in assets/calc.js). Rates default to ₹100/KL and ₹10/unit."""
    return f"""
<section class="calc-band" data-calc>
  <div class="wrap">
    <div class="calc-copy" data-label="Savings calculator">
      <h2>{title}</h2>
      <p class="calc-lead">Type in your daily water use (in KLD) and your monthly power bill. Your yearly savings appear as you type.</p>
    </div>
    <div class="calc-box">
      <div class="calc-inputs">
        <div class="calc-field">
          <label for="band-w">Water you use a day</label>
          <div class="calc-input"><input id="band-w" data-in="w" type="text" inputmode="decimal" autocomplete="off" placeholder="e.g. 100" aria-describedby="hint-w note-w"><em>KLD</em></div>
          <small class="calc-hint" id="hint-w" data-hint="w">1 KLD = 1,000 litres a day</small>
        </div>
        <div class="calc-field">
          <label for="band-e">Your power bill a month</label>
          <div class="calc-input has-pre"><em class="pre">₹</em><input id="band-e" data-in="e" type="text" inputmode="numeric" autocomplete="off" placeholder="e.g. 5,00,000" aria-describedby="hint-e"></div>
          <small class="calc-hint" id="hint-e" data-hint="e">The total on your monthly power bill</small>
        </div>
      </div>
      <p class="calc-live" aria-hidden="true">You could save <b data-out="money">–</b> a year</p>
      <p class="calc-note" id="note-w" data-note hidden>We work with sites using 50 KLD (50,000 litres a day) or more, so water is left out of this total. Your power savings still count.</p>
      <div class="calc-results">
        <div class="calc-big"><span>You could save, every year</span><b data-out="money">–</b></div>
        <div><span>Water saved</span><b data-out="waterSaved">–</b></div>
        <div><span>Power saved (efficiency + some solar)</span><b data-out="powerMoney">–</b></div>
        <div><span>CO₂ avoided a year</span><b data-out="co2">–</b></div>
      </div>
      <p class="calc-why">Your water price is held at today's rate, and you buy less water: we treat and reuse what you have, so fewer tankers and less fresh water. We count a conservative 40% here. The glass unit below saves 80%.</p>
      <p class="sr-only" aria-live="polite" data-say></p>
      <div class="calc-actions"><a class="btn btn-sun" href="{ESTIMATE}">{ESTIMATE_LABEL} →</a><a class="text-link" data-more href="calculator.html#calc">Open the full calculator</a></div>
      <small>We count water at ₹100 per kilolitre, below typical tanker rates of ₹110–170, over 360 days a year. Power: 15–35%, from efficiency and some rooftop solar. A full solar build saves 35–70%: see <a href="solar.html">Solar</a>. Change the rates in the full calculator.</small>
    </div>
  </div>
</section>"""


def outcomes(items):
    return f"""
<section class="band">
  <div class="wrap">
    {head("What you get", "Your bill. Your site. The planet.")}
    {cards(items, "grid-3", style="open")}
  </div>
</section>"""


# ================================================================ PAGES
def build():
    os.makedirs(OUT, exist_ok=True)

    # ---------------------------------------------------------- HOME
    page("home", "index.html", "AltTech Consortium · Assured water. Zero capital.",
         "AltTech Consortium funds, builds and runs the water, energy and air systems in your building.",
         hero("", "Assured water.<br>Zero capital.<br>Lower bills.",
              "We fund, build and run the systems behind your building's water, energy and air. You keep your capital. We guarantee the savings.",
              [(ESTIMATE_LABEL, ESTIMATE, "btn-sun"), ("Calculate my savings", "#s-calculator", "btn-line")], film=True,
              note="Your free solution framework arrives within 3 working days of your answers.")
         + stats([("₹0", "Capital for your water plant"), ("5 yrs", "A 5-year subscription; then the plant transfers to you"), ("3 yrs", "Water price held at today's rate for years 1–3")],
                 "The water offer in three numbers")
         + problem("The problem", "Your focus is business. We'll take care of water.", "₹40–60", "Lakhs a year",
                   "What a site using 1 lakh litres a day spends on water at tanker rates of ₹110–170 a kilolitre.",
                   [("Water arrives by tanker", "Each tanker costs ₹1,000–3,000, and the borewell goes deeper every year."),
                    ("Water compliance piles up", "Groundwater, pollution-control and drinking-water rules, each filed separately."),
                    ("Power keeps getting dearer", "You pay ₹8–14 a unit, and the central AC alone takes nearly 60% of the bill."),
                    ("Air costs more than it should", "Chillers drink lakhs of litres and burn power to keep your air cool and clean.")])
         + f"""
<section class="band">
  <div class="wrap">
    {head("Green technologies, explained", "Three ideas behind everything we build.", "Net Zero Water, Net Zero Energy and Watergy, in plain words.")}
    <dl class="defs">
      <div><dt>Net Zero Water</dt><dd>Your building takes no more fresh water than it gives back. We get there by cutting demand, reusing every litre we can and harvesting rain.</dd></div>
      <div><dt>Net Zero Energy</dt><dd>Your building makes as much clean energy as it uses over a year. Efficiency first, then on-site solar.</dd></div>
      <div><dt>Watergy</dt><dd>Water and energy are one bill. Pumping and treating water takes power, and chillers take water to save power. We manage both together.</dd></div>
    </dl>
    <p class="cta-row"><a class="text-link" href="solutions.html#commitments">The five commitments that come with every offer →</a></p>
  </div>
</section>
<section class="bg-white">
  <div class="wrap">
    {head("What we do", "Water. Energy. Air.", "Four offers across the three things every building runs on. Each one funded by us, built by us and measured every day.")}
    {tiles()}
  </div>
</section>
{calc_band()}
{clients()}
{cases()}
"""
         + f"""
<section class="bg-sky">
  <div class="wrap split">
    {head("Who we work with", "Built for buildings that use a lot.", "Sites using 50 KLD (50,000 litres a day) or more, on borewells, tankers or a big AC plant. The bigger the use, the bigger the savings. We guarantee them.")}
    <div>
    <div class="sectors"><a href="sectors.html#hotels">Hotels &amp; hospitals</a><a href="sectors.html#malls">Malls</a><a href="sectors.html#tech-parks">Tech parks</a><a href="sectors.html#campuses">Campuses</a><a href="sectors.html#more">Real estate</a><a href="sectors.html#industries">Industries</a></div>
    <p class="split-cta"><a class="btn btn-ink" href="sectors.html">See it sector by sector →</a></p>
    </div>
  </div>
</section>"""
         + closing("Get started", "Hand us the plant room.",
                   "We fund it, run it and answer for every litre and every unit saved.",
                   ESTIMATE_LABEL, ("How it works, in detail", "how-it-works.html"),
                   steps=["Fill in a quick questionnaire about your site.",
                          "Within 3 working days of your answers, you get your free solution framework.",
                          "We meet under NDA and prepare a detailed savings estimate. Its fee comes off your contract.",
                          "We invest, design and build the solutions. You pay on measured savings. Prefer to fund it yourself? You earn it back in under 36 months."]))

    # ---------------------------------------------------------- SOLUTIONS
    page("solutions", "solutions.html", "Solutions · AltTech Consortium",
         "Water, energy and air: four offers from AltTech Consortium. Zero capital on a BOOT subscription, or invest and get your money back in under 36 months.",
         hero("Solutions", "Four offers.<br>One partner.",
              "Water. Energy. Air. Pay nothing upfront, or invest and get your money back in under 36 months.",
              [(ESTIMATE_LABEL, ESTIMATE, "btn-sun"), ("Two ways to pay", "#pay", "btn-line")], slim=True)
         + f"""
<section>
  <div class="wrap">
    {head("Four offers", "Every offer, one way of working.", "We design it, build it, run it and measure it. You choose who funds it.")}
    {tiles()}
  </div>
</section>
{calc_band()}
<section class="bg-white" id="pay">
  <div class="wrap">
    {head("Two ways to pay", "Our capital or yours.", "Every offer comes with a choice. Pay nothing upfront, or invest yourself and earn it back fast.")}
    <div class="pay-grid">
      <div class="pay pay-boot">
        <span class="tag">Option 1 · Subscription</span>
        <b>₹0</b><span class="unit">Upfront capital</span>
        <h3>We fund it. You subscribe.</h3>
        <p>We design, fund, build, own and run the system on a BOOT contract: build, own, operate, transfer. You pay a single fee.</p>
        {ticks(["Water: a 5-year BOOT, then the plant is yours", "Water: your price is held at today's rate for years 1–3", "Energy and air: the same BOOT model, with a contract term set for your site", "Spares, repairs and maintenance are ours"])}
      </div>
      <div class="pay pay-capex">
        <span class="tag">Option 2 · Capex</span>
        <b>&lt;36</b><span class="unit">Months to get your money back</span>
        <h3>You invest. You own it from day one.</h3>
        <p>Put in the capital yourself and we design, build and commission the system for you. Your savings pay it back in under 36 months.</p>
        {ticks(["Your money back in under 36 months", "The asset is on your books from day one", "Available for water, energy and air", "Every saving measured, monitored and managed"])}
      </div>
    </div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    {head("How we deliver", "Six stages. Your savings either way.")}
    <div class="flow flow-band">
      <span class="pill">Study your site</span> <span class="arrow">→</span> <span class="pill">Design</span> <span class="arrow">→</span> <span class="pill">Fund (ours or yours)</span> <span class="arrow">→</span> <span class="pill">Build</span> <span class="arrow">→</span> <span class="pill">Run &amp; maintain</span> <span class="arrow">→</span> <span class="pill end">Measure every saving</span>
    </div>
    <p class="lead">Existing building? Retrofit it. New project? Do it right the first time.</p>
  </div>
</section>"""
         + commitments("bg-white")
         + guarantee()
         + strip("strip-teal", "Not sure which comes first?", "A quick questionnaire. We'll rank the options by payback.", ESTIMATE_LABEL + " →", ESTIMATE))

    # ---------------------------------------------------------- WATER (A2W)
    page("solutions", "water.html", "Water · A2W Assured Water · AltTech Consortium",
         "A2W: we fund, build, own and run your water system for five years. Then the plant is yours.",
         hero("Water · A2W Assured Water", "Better water.<br>Zero capital.<br>No headache.",
              "We fund, build, own and run your water system for five years, and take your site towards Net Zero Water. Then it's yours.",
              [(ESTIMATE_LABEL, ESTIMATE, "btn-sun"), ("See how it works", "#offer", "btn-line")], slim=True)
         + stats([("₹0", "Upfront capital"), ("5 yrs", "BOOT contract, then the plant transfers to you"), ("3 yrs", "Water price held at today's rate for years 1–3")],
                 "A2W in three numbers")
         + problem("The problem", "Managing water. Simplifying operations.", "₹40–60", "Lakhs a year",
                   "What a site using 1 lakh litres a day spends on water at tanker rates of ₹110–170 a kilolitre.",
                   [("Tankers and deeper borewells", "Each tanker costs ₹1,000–3,000. The source gets worse every year."),
                    ("Fresh water, used once", "Bengaluru uses about 180 crore litres a day, Mumbai 300 crore, Delhi 350 crore."),
                    ("Chillers drink it", "A 10 lakh sq ft mall needs about 1.5 lakh litres a day just for its AC plant."),
                    ("Compliance is scattered", "Groundwater, pollution-control and drinking-water rules, all filed separately.")])
         + calc_band("What will your water save?")
         + ""
         + '<div id="offer"></div>'
         + offer("Our offer", "We own the plant. You pay what you pay today.",
                 "One partner, one contract, one invoice. At the end of year five, the plant is yours.",
                 "A BOOT contract: build, own, operate, transfer. You get water that meets the standard, with all water compliance handled.",
                 ["Design", "Build", "Operate", "Maintain", "Transfer"],
                 [("Scope", "Your whole water cycle: sourcing, treatment, storage, distribution, reuse, disposal"),
                  ("Your investment", "₹0 on the 5-year BOOT"), ("Prefer to own it now?", "Capex option, paid back in under 36 months"), ("You pay", "Today's rate, held for years 1–3"),
                  ("We guarantee", "Volume and quality, every day"), ("Term", "5 years, then transfer")],
                 [("Day 0", "We fund and build it", "We design, fund and commission your water system."),
                  ("Years 1–5", "We own and run it", "Spares, consumables, membranes and repairs are ours. You get one fee."),
                  ("End of year 5", "It becomes yours", "The plant transfers to you for a nominal price. Run it yourself, or renew our operations contract.")])
         + f"""
<section>
  <div class="wrap">
    {head("What we build in", "Every litre, used more than once.", "We match each source to its use, so you buy far less fresh water.")}
    <ol class="loop" aria-label="How water moves through an A2W site">
      <li><b>Collect</b><span>Rain, borewell and supply water</span></li>
      <li><b>Treat</b><span>To the drinking-water standard</span></li>
      <li><b>Use</b><span>Kitchens, rooms, process</span></li>
      <li><b>Recover</b><span>Wastewater treated to tertiary grade (safe for flushing and gardens)</span></li>
      <li><b>Reuse</b><span>Flushing, gardens, chillers, then back to treat</span></li>
    </ol>
    {cards([("Reuse", "We treat all your wastewater to tertiary grade, then to health grade for reuse."),
            ("Rainwater", "A 1,000 sq ft roof catches about 1 lakh litres a year in Bengaluru and 2.5 lakh in Mumbai."),
            ("Water from air", "Safe drinking water from air, using about half the energy of an RO system."),
            ("Chiller make-up water", "Treated water feeds your AC plant, and the softener plant and its rock salt go.")])}
    <p class="note-line">A2W is for sites using 50 KLD (50,000 litres a day) or more. The more you use, the more you save.</p>
  </div>
</section>
<section class="band">
  <div class="wrap">
    {head("All water compliance, handled", "Audit-ready, every day.", "Permits stay in your name as occupier. We prepare, file, monitor and renew them.")}
    {cards([("Groundwater", "NOC applications and renewals, flow meters, extraction reports."),
            ("Pollution control", "Consent to establish and operate your STP or ETP, within your limits."),
            ("Drinking water", "Tested against IS 10500:2012 at an accredited lab, within acceptable limits."),
            ("ESG reporting", "Water and energy data ready for BRSR, including kWh and CO₂ per kilolitre.")], style="open")}
  </div>
</section>"""
         + guarantee()
         + faq("Questions", "Straight answers.", "The questions every facility head asks us first.",
               [("What do I pay?", "What you pay for water today, held at that rate for years 1–3. There's no upfront capital: we fund the design, build and commissioning."),
                ("Is my site big enough?", "A2W is for sites using 50,000 litres (50 KLD) of water a day or more, with no upper limit: hotels, hospitals, temples, campuses, factories and farms. The bigger the use, the bigger the savings."),
                ("What happens at the end of year five?", "The plant transfers to you for a nominal price. Run it yourself, or renew our operations contract."),
                ("Whose name are the permits in?", "Yours, as the occupier. We prepare, file, monitor and renew them, and keep you audit-ready.")])
         + closing("Water · A2W", "Your water.<br>Our capital.<br>Your plant in five years.",
                   "Stop carrying your water system. Hand it to a partner who funds it, runs it and answers for it every day.",
                   ESTIMATE_LABEL, ("All solutions", "solutions.html")))

    # ---------------------------------------------------------- COOLING
    page("solutions", "cooling.html", "Cooling & air · AltTech Consortium",
         "Your central AC takes nearly 60% of your power bill. We re-engineer it to take a lot less.",
         hero("Cooling &amp; air", "Same comfort.<br>Smaller bill.<br>Cleaner air.",
              "Your central AC takes nearly 60% of your power bill. We re-engineer it to take a lot less, and feed it treated water instead of fresh.",
              [(ESTIMATE_LABEL, ESTIMATE, "btn-sun"), ("All solutions", "solutions.html", "btn-line")], slim=True)
         + stats([("~60%", "Of your power bill goes to the AC"), ("15–30%", "Less AC energy after our tweaks"), ("30%+", "Less spent feeding water to the chillers")],
                 "Cooling in three numbers")
         + problem("The problem", "Your AC runs your bills.", "~60%", "Of your energy bill",
                   "That's what a central AC plant takes in a centrally air-conditioned building.",
                   [("Chillers drink water", "A large mall uses 1–1.5 lakh litres a day just to keep its chillers running."),
                    ("Softeners wear pipes out", "Rock salt, scaling and shorter pipe life add up to constant maintenance."),
                    ("Plants drift out of tune", "Small losses from the chillers to the air outlets, every hour it runs."),
                    ("Comfort can't slip", "Guests, patients and tenants notice the moment the AC does.")])
         + calc_band("What will your AC save?")
         + offer("What we do", "We tune it, feed it and run it.", "No compromise on comfort. Zero capital on BOOT.",
                 "We study the whole plant, from the chillers to the air outlets, and fix what wastes the most first.",
                 ["Audit the plant", "Re-engineer", "Switch to treated water", "Run &amp; maintain"],
                 [("Scope", "Chillers, cooling towers, air-handling units and the water that feeds them"),
                  ("Your investment", "₹0 on BOOT, or capex paid back in under 36 months"), ("Contract", "BOOT, with a term set for your site"), ("We guarantee", "Measured savings, with comfort unchanged"),
                  ("Bonus", "Air quality that meets the best global norms")],
                 [("Step 1", "Fix the plant", "Smart tweaks from the chillers to the air outlets cut AC energy by 15–30%."),
                  ("Step 2", "Feed it treated water", "Your own treated wastewater feeds the chillers. The softener plant goes."),
                  ("Every day", "Keep it tuned", "Better maintenance protocols keep savings up and make your equipment last longer.")])
         + outcomes([("You save", "15–20% of your electricity use, and 30%+ on chiller water."),
                     ("Your site gets", "Longer-lasting equipment and no more softener maintenance."),
                     ("The planet gets", "Less coal burnt for power, and less groundwater pumped.")])
         + strip("strip-teal", "Same comfort. Smaller bill.", "Fill in the questionnaire. We'll show you the AC's share of your bill.", ESTIMATE_LABEL + " →", ESTIMATE))

    # ---------------------------------------------------------- SOLAR
    page("solutions", "solar.html", "Solar + efficiency · AltTech Consortium",
         "Cut waste first, then make your own power. You produce what you consume.",
         hero("Solar + efficiency", "Use less.<br>Make your own.<br>Pay the grid less.",
              "Solar pays off when you cut waste first. We get the mix right, so you produce much of what you consume, on the road to Net Zero Energy.",
              [(ESTIMATE_LABEL, ESTIMATE, "btn-sun"), ("All solutions", "solutions.html", "btn-line")], slim=True)
         + stats([("₹8–14", "What you pay per unit today"), ("20–70%", "Off your energy bill"), ("35–70%", "Less grid power in hybrid mode")],
                 "Solar in three numbers")
         + problem("The problem", "Every unit costs more.", "₹8–14", "Per unit of power",
                   "And you still carry the risk of shutdowns when the grid fails.",
                   [("Tariffs keep rising", "Every year the same building costs more to run."),
                    ("Shutdowns cost more", "Lost hours when the grid goes down, plus diesel to cover them."),
                    ("Solar alone isn't enough", "Panels on a wasteful building just power the waste."),
                    ("Coal you never see", "Much of your grid power still comes from imported coal.")])
         + calc_band("What will your power bill save?")
         + offer("What we do", "Efficiency first. Then generation.", "The trick is the right combination. That's what we design.",
                 "We cut what your building wastes, then size solar to what's left, so you become a prosumer: you produce what you consume.",
                 ["Cut waste", "Size solar", "Install", "Run hybrid", "Measure"],
                 [("Scope", "Efficiency upgrades plus on-site solar"), ("Your investment", "₹0 on BOOT, or capex paid back in under 36 months"), ("Contract", "BOOT, with a term set for your site"),
                  ("You cut", "20–70% off your energy bill"), ("Model", "Hybrid: efficiency plus generation")],
                 [("First", "Use less", "Lighting, motors, pumps and AC tuned to need less power."),
                  ("Then", "Make your own", "Solar sized to your real load, not your wasteful one."),
                  ("Every day", "Run hybrid", "Together they cut your grid use by 35–70%.")])
         + outcomes([("You save", "20–70% off your energy bill, depending on your site."),
                     ("Your site gets", "Less exposure to tariff rises and grid shutdowns."),
                     ("The planet gets", "Less coal burnt and less land mined for it.")])
         + strip("strip-sun", "Stop paying for power you waste.", "Fill in the questionnaire. We'll show you the right mix.", ESTIMATE_LABEL + " →", ESTIMATE))

    # ---------------------------------------------------------- MONITORING
    page("solutions", "monitoring.html", "Power & monitoring · AltTech Consortium",
         "Fix power quality at your transformer, and connect every high-value asset so savings stay saved.",
         hero("Power &amp; monitoring", "Measure it.<br>Monitor it.<br>Manage it.",
              "Fix power quality at your transformer, and connect every high-value asset so savings stay saved.",
              [(ESTIMATE_LABEL, ESTIMATE, "btn-sun"), ("All solutions", "solutions.html", "btn-line")], slim=True)
         + stats([("10–12%", "Energy a campus transformer can lose"), ("8–12%", "Less power lost on your own network"), ("~25%", "Saved by measuring and managing")],
                 "Power in three numbers")
         + problem("The problem", "You can't fix what you can't see.", "10–12%", "Lost at the transformer",
                   "What the transformer on an office campus can lose to poor power quality.",
                   [("Losses hide in the wiring", "From grid to feeder pillars to distribution boxes."),
                    ("Assets don't talk", "Pumps, chillers and motors run blind."),
                    ("Savings slip back", "Without data, last year's fixes quietly undo themselves."),
                    ("Reports take weeks", "By the time you see a problem, you've paid for it.")])
         + calc_band("What will your power bill save?")
         + offer("What we do", "We get your assets to speak to you.", "No compromise on comfort for anyone in the building.",
                 "We install power-quality monitoring and connect your high-value assets, so your team can see, decide and act.",
                 ["Monitor power quality", "Connect assets", "Dashboard", "Act on the data"],
                 [("Scope", "Transformer, distribution and high-value assets"), ("Your investment", "₹0 on BOOT, or capex paid back in under 36 months"), ("Contract", "BOOT, with a term set for your site"),
                  ("You save", "8–12% on your own network, ~25% with full monitoring"), ("Bonus", "Longer asset life through better maintenance")],
                 [("Step 1", "Fix the power", "Power-quality monitors govern the flow from the grid to every distribution board."),
                  ("Step 2", "Connect everything", "Hard and soft cabling gets your assets talking to your team."),
                  ("Every day", "Manage it", "Measure, monitor, manage. Savings stay saved.")])
         + outcomes([("You save", "8–12% on your own network, and about 25% with full monitoring."),
                     ("Your site gets", "Longer-lasting assets and problems caught early."),
                     ("The planet gets", "Less power generated for losses nobody used.")])
         + strip("strip-sun", "What you measure, you manage.", "Fill in the questionnaire. We'll find the hidden losses.", ESTIMATE_LABEL + " →", ESTIMATE))

    # ---------------------------------------------------------- SECTORS
    def sector(name, big, big_label, big_p, copy, items, anchor=""):
        return f"""<div class="sector" id="{anchor}">
      <div class="big-number"><b>{big}</b><span>{big_label}</span><p>{big_p}</p></div>
      <div class="sector-copy"><h2 class="sector-name">{name}</h2><p>{copy}</p>{ticks(items)}</div>
    </div>"""

    page("sectors", "sectors.html", "Who we work with · AltTech Consortium",
         "Hotels, malls, tech parks, campuses and factories: where each loses money, and what AltTech Consortium does about it.",
         hero("Who we work with", "Built for buildings<br>that use a lot.",
              "Hotels, malls, tech parks, campuses and factories. Here's where each one loses water and money, and how we cut it. Savings guaranteed.",
              [(ESTIMATE_LABEL, ESTIMATE, "btn-sun"), ("Our solutions", "solutions.html", "btn-line")], slim=True)
         + f"""
<section>
  <div class="wrap">
    {sector("Hotels &amp; hospitals", "Zero", "Water imported", "Our target for a 5-star hotel: zero water import, only 30% energy import.",
            "Luxury and Net Zero aren't opposites. We design for both.",
            ["Zero import of water", "Only 30% import of energy", "Zero wastewater sent out", "Air quality that meets the best global norms"], "hotels")}
    {sector("Shopping malls", "1–1.5 lakh", "Litres a day", "What a mall's chiller plants drink just to keep shoppers cool.",
            "Shoppers never see the water bill behind the cool air. You pay it every day.",
            ["Chillers fed with your own treated water", "No more softener plant", "AC energy cut by 15–30%"], "malls")}
    {sector("Technology parks", "20–30%", "IRR on retrofits", "What our retrofit investments return on a tech park's running costs.",
            "Every tenant wants lower service charges. Your building's running cost is where they come from.",
            ["Assured water and wastewater reuse", "Solar plus efficiency and power quality", "Central AC re-engineering for cleaner air"], "tech-parks")}
    {sector("Campuses", "1 lakh", "Litres of rain a year", "What every 1,000 sq ft of roof can catch in Bengaluru.",
            "Big roofs, hot and cold water all day, and buildings that run from dawn to late. Savings with minimal investment, and students who learn by seeing it work.",
            ["Rainwater harvesting and reuse", "Solar on the roofs you already have", "Metering that shows students the savings"], "campuses")}
    {sector("Industries &amp; SMEs", "3–6 months", "To a running system", "From signed plan to working savings, so payback starts fast.",
            "Your savings are your earnings. We bring payback in quick time, across segments and locations.",
            ["Water and energy in one plan", "NDAs that cover your whole MSME cluster", "A greener face for your brand"], "industries")}
  </div>
</section>
{calc_band("See it for your building.")}
<section class="bg-sky">
  <div class="wrap">
    {head("And many more", "If it uses a lot, we'll cut what it costs.")}
    <div class="sectors plain" id="more"><span>Real estate</span><span>Pharma</span><span>Chemicals</span><span>FMCG</span><span>Automotive</span><span>Food &amp; beverage</span><span>Temples</span><span>Farms</span><span>Civil engineering</span></div>
  </div>
</section>"""
         + strip("strip-teal", "Your building, your numbers.", "A quick questionnaire, and we'll show you where your building is losing money.", ESTIMATE_LABEL + " →", ESTIMATE))

    # ---------------------------------------------------------- HOW IT WORKS
    page("how", "how-it-works.html", "How it works · AltTech Consortium",
         "Four steps from your questionnaire to a running system, in three to six months.",
         hero("How it works", "Four steps.<br>Three to six months.<br>Savings, guaranteed.",
              "Here's exactly what happens from your questionnaire to a running system.",
              [(ESTIMATE_LABEL, ESTIMATE, "btn-sun"), ("Questions", "#faq", "btn-line")], slim=True)
         + f"""
<section class="bg-white">
  <div class="wrap">
    {head("The steps", "From your bills to your savings.")}
    <div class="steps">
      <div class="step"><b>1</b><h3>Tell us about your site</h3><p>Fill in a quick questionnaire. That is all we need to start.</p></div>
      <div class="step"><b>2</b><h3>Your free solution framework</h3><p>Within 3 working days of your answers: where your building is losing money, and which solutions fit.</p></div>
      <div class="step"><b>3</b><h3>NDA, meeting and estimate</h3><p>We sign an NDA, meet, and prepare a detailed savings estimate, with savings and payback spelt out. The estimate fee is credited against your contract.</p></div>
      <div class="step"><b>4</b><h3>We build, then measure</h3><p>Running within 3–6 months. Then every saving is measured, monitored and managed.</p></div>
    </div>
  </div>
</section>
{calc_band()}
<section class="band">
  <div class="wrap">
    {head("Along the way", "You get the whole team, not just the kit.", "Our engineers and green leaders stay with you after the build.")}
    {cards([("Operations mentoring", "On running and maintaining what we build."),
            ("Strategic planning", "One joined-up plan, not a pile of separate fixes."),
            ("R&amp;D and testing", "We test and commission every system before handover."),
            ("Stakeholder communication", "Material that helps you explain the change to your people."),
            ("Training", "Your team learns to run it, with capacity building on site."),
            ("Investor demonstrations", "At the end of the build, we show results to investors and stakeholders.")], "grid-3", style="open")}
    <p class="cta-row"><a class="btn btn-sun" href="{ESTIMATE}">{ESTIMATE_LABEL} →</a><span>A quick questionnaire. No obligation.</span></p>
  </div>
</section>
<div id="faq"></div>"""
         + faq("Questions", "Straight answers.", "What building owners ask us first.",
               [("Which buildings qualify?", "Sites using 50 KLD (50,000 litres a day) or more, with no upper limit: hotels, hospitals, malls, tech parks, campuses and factories. The bigger the use, the bigger the savings."),
                ("Who pays for it?", "You choose. On a BOOT subscription we fund it and you put up no capital: 5 years for water, a term set for your site for energy and air. Or invest yourself and get your money back in under 36 months."),
                ("What happens after I send my data?", "Within 3 working days of your answers, we send you a free solution framework on how water, energy, carbon and cost connect at your site, and how we save on all four. To go further, we sign an NDA with your company, meet, and prepare a detailed savings estimate. Its fee is credited against your contract if you go ahead. If you're an SME, the NDA can include your MSME cluster's stakeholders."),
                ("Is it free?", "Yes. The free solution framework costs you nothing. The detailed savings estimate carries a fee, which we credit against your contract when you go ahead."),
                ("What should we prepare?", "Your recent water and power bills and basic details of your site. We bring the solutions: using less and making your own water or energy, with smart controls where they help."),
                ("How long does it take?", "Implementation never runs past 3 to 6 months. Then we measure, monitor and manage the savings."),
                ("What support do we get?", "<ul><li>Mentoring on operations and maintenance</li><li>Strategic planning of solutions</li><li>R&amp;D, testing and commissioning</li><li>Communication material for your stakeholders</li><li>Training and capacity building for your team</li></ul>")])
         + closing("Step 1", "Find out where<br>you're losing money.",
                   "A quick questionnaire today. Your free solution framework within 3 working days.",
                   ESTIMATE_LABEL, ("See our solutions", "solutions.html")))

    # ---------------------------------------------------------- ABOUT
    def person(initials, name, role, short, fact, full):
        return f"""<div class="person"><div class="avatar">{initials}</div><h3>{name}</h3><span class="role">{role}</span>
      <p>{short}</p><div class="fact">{fact}</div>
      <details><summary>Full profile</summary><p>{full}</p></details></div>"""

    def member(initials, name, role, placeholder=False):
        tag = '<span class="tbc">Placeholder</span>' if placeholder else ""
        return f'<div class="member{" tbc-card" if placeholder else ""}"><div class="avatar sm">{initials}</div><div><h4>{name}</h4><p>{role}</p>{tag}</div></div>'

    page("about", "about.html", "About · AltTech Consortium",
         "Engineers and economists who've spent decades making buildings use less water and energy.",
         hero("About AltTech Consortium", "Decades of making<br>buildings use less.",
              "We design, fund, build and run water, energy and air systems for buildings. Profitable and green aren't opposites.",
              [(ESTIMATE_LABEL, ESTIMATE, "btn-sun"), ("Meet the team", "#team", "btn-line")], slim=True)
         + stats([("30+ yrs", "On zero-energy buildings"), ("3,000+", "Energy audits led"), ("200M+ sq ft", "Of sustainability consulting")],
                 "Our experience in three numbers")
         + f"""
<section>
  <div class="wrap">
    {head("Why AltTech", "We fund it. We build it. We prove it.", "Business growth, profit and sustainability can't exist in isolation. So we make them pay for each other.")}
    {cards([("We fund it", "Green financing that keeps the equipment off your balance sheet."),
            ("We build and run it", "We study your property, design the fix, install it and maintain it."),
            ("We prove it", "Every saving is measured against a defined payback period.")], "grid-3", style="open")}
    <p class="cta-row"><a class="btn btn-ink" href="{ESTIMATE}">{ESTIMATE_LABEL} →</a><span>A quick questionnaire. We'll show you the payback.</span></p>
    <div class="sister"><b>Sister organisation</b><p>AltTech Foundation is a non-government, not-for-profit, industry-led and industry-managed trust. It works on sustainability education and action. See what it does on our <a href="give-back.html">We give back</a> page, or visit <a href="https://alttech.foundation/" target="_blank" rel="noopener">alttech.foundation ↗</a></p></div>
  </div>
</section>
<section class="bg-white" id="team">
  <div class="wrap">
    {head("Meet the team", "The people who answer for your savings.")}
    <h3 class="team-sub">Mentors</h3>
    <div class="team-grid lead-grid">
      {person("HC", "Dr Hariharan Chandrashekar", "Mentor",
              "Thirty years on zero-energy buildings, free from the grid for energy, water and waste.",
              "Founder, BCIL AltTech Foundation",
              "Dr Hariharan is an environmental economist, entrepreneur, sustainability professional, mentor, writer, policy advocate and urban analyst. He is founder of BCIL AltTech Foundation, a non-government, not-for-profit, industry-led and industry-managed trust. His work over thirty years has focused on zero-energy development strategies for buildings, with freedom from the grid for energy, water and waste.")}
      {person("UV", "U V Krishna Mohan Rao", "Mentor",
              "Nearly four decades of energy efficiency for marquee companies in India and 20 other countries.",
              "3,000+ energy audits · 200M+ sq ft",
              "An engineer with a Masters from the College of Engineering, University of Wisconsin, and IIM-A in the early 1980s. He worked for a decade with C K Prahalad. For nearly four decades he has practised energy efficiency for marquee companies in India and 20 other countries, presiding over 3,000+ energy audits. He has covered over 200 million sq ft in sustainability consulting, including IT parks, malls, hotels, resorts, residences and temple complexes.")}
    </div>
    <h3 class="team-sub">The team</h3>
    <div class="crew">
      {member("NK", "Niki N Kalpa", "Senior Associate, Strategy")}
      {member("RV", "Rangarajan VG", "Senior Associate, Partnerships")}
      {member("SJ", "Surabhi Jha", "Senior Associate, Outreach and Service")}
      {member("PK", "Praveen Kumar", "Senior Associate, Technology")}
      {member("MN", "Mahesh N S", "Associate, Projects")}
      {member("AK", "Athul Krishnan CG", "Geologist | Net Zero Manager")}
      {member("LK", "Lakshmikanth", "Associate, RWH")}
    </div>
  </div>
</section>"""
         + strip("strip-teal", "Existing building? Retrofit it.", "New project? Do it right the first time.", ESTIMATE_LABEL + " →", ESTIMATE))

    # ---------------------------------------------------------- GIVE BACK
    def programme(href, name, what, cta):
        return f'''<a class="card prog" href="{href}" target="_blank" rel="noopener"><span class="num">AltTech Foundation</span><h3>{name}</h3><p>{what}</p><span class="more">{cta} ↗</span></a>'''

    page("giveback", "give-back.html", "We give back · AltTech Consortium",
         "AltTech Consortium puts its net proceeds back into sustainability education and action, through its sister organisation AltTech Foundation.",
         hero("We give back", "Better bottom lines.<br>A better planet.",
              "We put our net proceeds back into sustainability education and action, with our sister organisation, AltTech Foundation.",
              [("Visit AltTech Foundation ↗", FOUNDATION, "btn-sun"), ("Talk to us", "contact.html", "btn-line")], slim=True)
         + f"""
<section>
  <div class="wrap">
    {head("Where the money goes", "Three programmes. One planet.", "Every project you do with us helps fund these. Each one is run by AltTech Foundation.")}
    <div class="grid-3">
      {programme("https://alttech.foundation/foundationgreen/", "Foundation Green", "A green professional-development programme. It helps professionals cut operating costs, financially and ecologically.", "Explore Foundation Green")}
      {programme("https://alttech.foundation/rain-reach/", "RainReach", "Eco-education and water literacy for schoolchildren in government and corporation schools.", "Explore RainReach")}
      {programme("https://alttech.foundation/wow-af/", "WOW Action Forum", "A regular forum where experts and city leaders take on urban water problems, in public.", "Join a WOW session")}
    </div>
    <p class="cta-row"><a class="btn btn-ink" href="contact.html">Talk to us →</a><span>Every project helps fund these programmes.</span></p>
  </div>
</section>
<section class="band">
  <div class="wrap foundation-band">
    <div data-label="Our sister organisation">
      <h2>AltTech Foundation, our sister organisation</h2>
      <p class="lead">A non-government, not-for-profit, industry-led and industry-managed trust. It runs our education and action programmes, from schools to city halls.</p>
    </div>
    <div class="foundation-actions">
      <a class="btn btn-sun" href="{FOUNDATION}" target="_blank" rel="noopener">Visit alttech.foundation ↗</a>
      <a class="btn btn-line" href="https://alttech.foundation/donate/" target="_blank" rel="noopener">Support the Foundation ↗</a>
    </div>
  </div>
</section>
"""
         + strip("strip-sun", "We have to mend, like there's no tomorrow.", "The last hundred years did real damage. Business can undo it, and make money doing it. Work with us.", "Talk to us →", "contact.html"))

    # ---------------------------------------------------------- RESOURCES
    posts = [(e["file"], e["title"], e["summary"]) for e in ESSAYS]
    post_html = "".join(
        f'<a class="post" href="{h}"><div class="art"><i></i><i></i></div><div class="body"><h3>{t}</h3><p>{p}</p><span class="more">Read the essay →</span></div></a>'
        for h, t, p in posts)
    page("resources", "resources.html", "Resources · AltTech Consortium",
         "Essays from the AltTech Consortium team on how buildings and cities use water, energy and air.",
         hero("Resources", "Straight talk on<br>water, energy and air.",
              "Essays and ideas from our team on Net Zero Water, Net Zero Energy and watergy: how buildings and cities use water, energy and air, and how to use all three better.",
              [(ESTIMATE_LABEL, ESTIMATE, "btn-sun"), ("Talk to us", "contact.html", "btn-line")], slim=True)
         + f"""
<section>
  <div class="wrap">
    {head("Essays", "Read, then ask us.")}
    <div class="grid-3">{post_html}</div>
  </div>
</section>"""
         + strip("strip-teal", "Got a water, energy or air question?", "Ask the people behind these essays.", "Talk to us →", "contact.html"))

    # ---------------------------------------------------------- ESSAYS
    for i, e in enumerate(ESSAYS):
        clean = lambda t: re.sub(r"\s*--\s*", " — ", t)
        paras = "".join(f"<{k}>{htmllib.escape(clean(t), quote=False)}</{k}>" for k, t in e["blocks"])
        minutes = max(1, round(sum(len(t.split()) for _, t in e["blocks"]) / 220))
        others = "".join(f'<li><a href="{o["file"]}">{o["title"]}</a></li>' for o in ESSAYS if o is not e)
        page("resources", e["file"], e["title"], e["summary"],
             hero("Essay", e["title"], e["summary"],
                  [("← All essays", "resources.html", "btn-line")], slim=True)
             + f"""
<section class="bg-white">
  <div class="wrap">
    <article class="essay"><p class="byline">By Dr Hariharan Chandrashekar · {minutes} min read</p>{paras}
      <p class="essay-end">Like what you read? <a href="contact.html">Talk to us</a> about your building, or call <a href="tel:{PHONE_HREF}">{PHONE}</a>.</p>
      <h2 class="more-h">More essays</h2><ul>{others}</ul>
    </article>
  </div>
</section>"""
             + strip("strip-teal", "Turn the idea into savings.", "A quick questionnaire, and we'll show you what your building will save.", ESTIMATE_LABEL + " →", ESTIMATE))

    # ---------------------------------------------------------- 404
    page("", "404.html", "Page not found", "This page has moved or no longer exists.",
         hero("Page not found", "This page<br>has moved.",
              "The site has been rebuilt, so some old links no longer work. Everything is still here.",
              [("Go to the home page", "index.html", "btn-sun"), ("See our solutions", "solutions.html", "btn-line")], slim=True)
         + strip("strip-sun", "Looking for something specific?", "Ask us and we'll point you to it.", "Talk to us →", "contact.html"),
         base="/consortium-launch-preview/" if PREVIEW else "/" if LAUNCH else "/consortium-mockup/")

    # ---------------------------------------------------------- CALCULATOR
    def row(label, key, cls=""):
        return f'<div class="calc-row{cls}"><span>{label}</span><b data-out="{key}">–</b></div>'
    page("calculator", "calculator.html", "Savings calculator", "",
         hero("Savings calculator", "See what your building can save.",
              "Two numbers: the water you use a day and your monthly power bill. You get the yearly savings in water, power, carbon and rupees.",
              [], slim=True, plain=True)
         + f"""
<section class="calc-page" id="calc" data-calc>
  <div class="wrap calc-grid">
    <div class="calc-form">
      <div class="calc-field">
        <label for="in-w">Water you use a day</label>
        <div class="calc-input"><input id="in-w" data-in="w" type="text" inputmode="decimal" autocomplete="off" placeholder="e.g. 100" aria-describedby="hint-w note-w"><em>KLD</em></div>
        <small class="calc-hint" id="hint-w" data-hint="w">1 KLD = 1,000 litres a day</small>
        <p class="calc-note" id="note-w" data-note hidden>We work with sites using 50 KLD (50,000 litres a day) or more, so water is left out of this total. Your power savings still count.</p>
      </div>
      <div class="calc-field">
        <label for="in-e">Your power bill a month</label>
        <div class="calc-input has-pre"><em class="pre">₹</em><input id="in-e" data-in="e" type="text" inputmode="numeric" autocomplete="off" placeholder="e.g. 5,00,000" aria-describedby="hint-e"></div>
        <small class="calc-hint" id="hint-e" data-hint="e">The total on your monthly power bill</small>
      </div>
      <details class="calc-rates">
        <summary>Change the rates <span data-rates>₹100 per kilolitre · ₹10 per unit</span></summary>
        <div class="calc-field">
          <label for="in-wr">What you pay for water</label>
          <div class="calc-input"><input id="in-wr" data-in="wr" type="text" inputmode="decimal" autocomplete="off" value="100" aria-describedby="hint-wr"><em>₹ per KL</em></div>
          <small class="calc-hint" id="hint-wr" data-hint="wr">Tanker or municipal rate</small>
        </div>
        <div class="calc-field">
          <label for="in-pr">What you pay per unit of power</label>
          <div class="calc-input"><input id="in-pr" data-in="pr" type="text" inputmode="decimal" autocomplete="off" value="10" aria-describedby="hint-pr"><em>₹ per unit</em></div>
          <small class="calc-hint" id="hint-pr" data-hint="pr">Turns your bill into units, for the carbon figure</small>
        </div>
      </details>
      <p class="sr-only" aria-live="polite" data-say></p>
    </div>
    <div class="calc-out">
      <div class="calc-total"><span>You could save, every year</span><b data-out="money">–</b>
        <dl class="calc-split"><div><dt>Water</dt><dd data-out="waterMoney">–</dd></div><div><dt>Power</dt><dd data-out="powerMoney">–</dd></div><div><dt>CO₂ avoided a year</dt><dd data-out="co2">–</dd></div></dl>
        <a class="btn btn-sun" href="{ESTIMATE}">{ESTIMATE_LABEL} →</a>
        <p class="calc-after">Free. We check these figures against your real bills and reply within 3 working days. These figures do not count a full solar build, which will increase your savings.</p>
      </div>
      <div class="calc-cols">
        <div><h2 class="calc-col-h">Water</h2>{row("You use a year", "waterYear")}{row("You save (40%)", "waterSaved", " key")}{row("Energy in that water", "waterKwh")}{row("CO₂ avoided", "waterCo2")}</div>
        <div><h2 class="calc-col-h">Power</h2>{row("Your power bill a year", "powerYear")}{row("Efficiency measures (15%)", "ecm")}{row("Rooftop solar (up to 20% more)", "ren")}{row("You save", "powerMoney", " key")}{row("Units saved", "powerSaved")}{row("CO₂ avoided a year", "powerCo2")}</div>
      </div>
    </div>
  </div>
</section>""")

    # ---------------------------------------------------------- CONTACT
    page("contact", "contact.html", "Contact · AltTech Consortium",
         "Get a free solution framework for your building within 3 working days of your answers.",
         hero("Contact", "Start with a free solution framework.",
              "Rangarajan or Surabhi reads every questionnaire and writes your free solution framework themselves.",
              [("Call " + PHONE, "tel:" + PHONE_HREF, "btn-line")], slim=True, side=ask_card(2))
         + f"""
<section>
  <div class="wrap">
    <div>
      {head("What happens next", "We reply with a plan, not a pitch.")}
      <div class="steps steps-3">
        <div class="step"><b>1</b><p>Within 3 working days of your answers, we send your free solution framework on water, energy, carbon and cost, and how we save on all four.</p></div>
        <div class="step"><b>2</b><p>We sign an NDA, meet you, and prepare a detailed savings estimate. Its fee is credited against your contract.</p></div>
        <div class="step"><b>3</b><p>We invest, design and build the solutions. You pay on measured savings. Prefer to fund it yourself? You earn it back in under 36 months.</p></div>
      </div>
    </div>
  </div>
</section>
<section class="bg-white">
  <div class="wrap">
    {head("Prefer to talk?", "Call or write.")}
    <div class="contact-grid">
      <div class="card"><h3>Phone</h3><p><a href="tel:{PHONE_HREF}">{PHONE}</a></p></div>
      {"".join(f'<div class="card"><h3>{n} · {r}</h3><p><a href="mailto:{e}">{e}</a></p></div>' for n, r, e in EMAILS)}
    </div>
    <p class="office">AltTech Consortium, {ADDRESS} · <a href="https://www.google.com/maps/search/?api=1&amp;query={quote(ADDRESS)}" target="_blank" rel="noopener">Open in Maps ↗</a></p>
  </div>
</section>""")


# ------------------------------------------------- crawler and AI files
PAGE_ORDER = ["index.html", "solutions.html", "water.html", "solar.html", "monitoring.html", "cooling.html",
              "sectors.html", "how-it-works.html", "about.html", "give-back.html", "resources.html", "calculator.html", "contact.html"] + [e["file"] for e in ESSAYS]


def to_text(body, keep_ask=False):
    """Page body -> compact Markdown: headings, paragraphs and lists only."""
    b = re.sub(r'<p class="cta-row">.*?</p>', "", body, flags=re.S)
    b = re.sub(r'<a class="btn[^"]*"[^>]*>.*?</a>', "", b, flags=re.S)
    if not keep_ask:
        b = re.sub(r'<div class="ask-card">.*?</div>', "", b, flags=re.S)
    b = re.sub(r'<span class="(?:more|num)">.*?</span>', "", b, flags=re.S)
    b = re.sub(r'<div class="sectors">(.*?)</div>', lambda m: "\n" + ", ".join(re.findall(r"<span>(.*?)</span>", m.group(1))) + "\n", b, flags=re.S)
    b = re.sub(r"<video.*?</video>", "", b, flags=re.S)
    for n in (1, 2, 3, 4):
        b = re.sub(rf"<h{n}[^>]*>(.*?)</h{n}>", lambda m, n=n: "\n\n" + "#" * (n + 1) + " " + re.sub(r"<br\s*/?>", " ", m.group(1)) + "\n", b, flags=re.S)
    b = re.sub(r"<summary>(.*?)</summary>", r"\n\n**Q: \1**\n", b, flags=re.S)
    b = re.sub(r"<li>", "\n- ", b)
    b = re.sub(r"<dt>(.*?)</dt>\s*<dd>(.*?)</dd>", r"\n- \1: \2", b, flags=re.S)
    b = re.sub(r'<div class="stat"><b>(.*?)</b><span>(.*?)</span></div>', r"\n- \1: \2", b, flags=re.S)
    b = re.sub(r'<span class="tag">(.*?)</span>', r"\n\1:", b)
    b = re.sub(r"</(b|span|small)>", " ", b)
    b = re.sub(r"</(p|div|section|ul|ol|details|dl)>", "\n", b)
    b = re.sub(r"<br\s*/?>", " ", b)
    b = re.sub(r"<[^>]+>", "", b)
    b = htmllib.unescape(b)
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in b.split("\n")]
    out, prev = [], None
    for l in lines:
        if not l and not prev:
            continue
        out.append(l); prev = l
    return "\n".join(out).strip()


LLMS_TXT = f"""# AltTech Consortium

> AltTech Consortium designs, funds, builds and runs green technologies for buildings in India: Net Zero Water, Net Zero Energy, watergy (managing water and energy together) and cleaner air. Clients pay zero capital on a BOOT (build, own, operate, transfer) subscription, or invest themselves and get their money back in under 36 months. Savings are guaranteed, measured and monitored. Based in Bengaluru, India.

Key facts:
- Focus, in order: 1. Water, 2. Energy, 3. Air.
- Water offer (A2W Assured Water): ₹0 upfront capital; 5-year BOOT contract, then the plant transfers to the client; water price held at today's rate for years 1–3; volume and quality guaranteed; all water compliance handled (groundwater NOC, pollution-control consents, IS 10500:2012 drinking water, BRSR reporting). For sites using more than 50,000 litres (50 KLD) a day.
- Energy offers: efficiency plus on-site solar (20–70% off the energy bill, 35–70% less grid power in hybrid mode); power-quality monitoring and asset metering (8–12% saved on the site's own network, about 25% with full monitoring).
- Air offer: chiller and HVAC re-engineering (15–30% less AC energy) and chillers fed with treated wastewater instead of fresh water.
- Who qualifies: sites using 50 KLD (50,000 litres a day) or more, with no upper limit; the bigger the use, the bigger the savings.
- How to start: fill in a short questionnaire and get a free solution framework within 3 working days of answering, showing the water–energy–carbon–cost nexus at the site and how to save on all four. The detailed savings estimate carries a fee, credited against the contract.
- Delivery: running in 3–6 months from a signed plan.
- Who it serves: hotels, hospitals, malls, tech parks, campuses, real estate, pharma, chemicals, FMCG, automotive, food and beverage, temples, farms, industries and SMEs.
- Team mentors: Dr Hariharan Chandrashekar (30+ years on zero-energy buildings) and U V Krishna Mohan Rao (3,000+ energy audits, 200M+ sq ft of sustainability consulting).
- Sister organisation: AltTech Foundation ({FOUNDATION}), a not-for-profit trust running Foundation Green, RainReach and the WOW Action Forum on urban water.
- Contact: {EMAILS[0][2]}, {EMAILS[1][2]}, {PHONE}. {ADDRESS}.

## Pages

- [Home]({url_for("index.html")}): what AltTech Consortium does and its five commitments
- [Solutions]({url_for("solutions.html")}): the four offers and two ways to pay (BOOT or capex)
- [Water · A2W Assured Water]({url_for("water.html")}): Net Zero Water on a zero-capital 5-year BOOT
- [Solar + efficiency]({url_for("solar.html")}): towards Net Zero Energy
- [Power & monitoring]({url_for("monitoring.html")}): power quality and asset metering
- [Cooling & air]({url_for("cooling.html")}): chiller and HVAC efficiency, cleaner air
- [Who we work with]({url_for("sectors.html")}): sector by sector
- [How it works]({url_for("how-it-works.html")}): four steps, FAQs
- [About us]({url_for("about.html")}): team and mentors
- [We give back]({url_for("give-back.html")}): AltTech Foundation programmes
- [Resources]({url_for("resources.html")}): essays by Dr Hariharan Chandrashekar on water in India's cities
""" + "".join(f"  - [{e['title']}]({url_for(e['file'])}): {e['summary']}\n" for e in ESSAYS) + f"""
- [Savings calculator]({url_for("calculator.html")}): yearly water, power, carbon and rupee savings from daily water use and monthly power use (water: 360 days a year, 40% saved, 3 kWh of pumping and treatment energy per KL; power: the monthly bill in rupees, 15% saved by efficiency measures and up to 35% with rooftop solar; 0.8 kg CO2 per kWh)
- [Contact]({url_for("contact.html")}): get a free solution framework

## Optional

- [Full site text]({SITE}llms-full.txt): every page as plain Markdown, in one file
"""
LLMS_GUIDE_LINE = f"- [Site guide for AI]({SITE}ai-guide.md): the key figures, where each appears, and the words the site uses\n"


# The site guide for AI assistants (launch copy only): the figures a summary is most
# likely to get wrong, each with the pages that state it. Each fact names a phrase that
# must appear on the site; the build stops if one is missing, so the guide can't drift.
GUIDE_FACTS = [
    ("What we do", "We fund, build and run the systems behind a building's water, energy and air, in India.", ["fund, build and run"]),
    ("Order of focus", "Water first, then energy, then air.", []),
    ("Water offer", "A2W Assured Water: ₹0 capital for the water plant on a 5-year subscription (BOOT: build, own, operate, transfer). Then the plant transfers to the client.", ["transfers to you"]),
    ("Water price", "Held at today's rate for years 1–3.", ["today's rate for years 1–3"]),
    ("Who qualifies", "Sites using 50 KLD (50,000 litres a day) or more. No upper limit.", ["50 KLD"]),
    ("First step (free)", "A free solution framework, within 3 working days of the client's answers to a short questionnaire.", ["free solution framework", "3 working days"]),
    ("Second step (paid)", "A detailed savings estimate, after an NDA and a meeting. Its fee is credited against the contract.", ["detailed savings estimate"]),
    ("Paying for energy and air", "Zero capital on BOOT, or the client invests and earns it back in under 36 months.", ["under 36 months"]),
    ("Solar + efficiency", "20–70% off the energy bill; 35–70% less grid power.", ["20–70%", "35–70%"]),
    ("Power monitoring", "Saves 8–12% of the power lost on the site's own network; about 25% with full monitoring.", ["8–12%", "about 25%"]),
    ("Cooling", "Chillers and air-handling units use 15–30% less energy.", ["15–30%"]),
    ("Time to run", "Running in 3–6 months from a signed plan.", ["3–6 months"]),
    ("Essays", "Written by Dr Hariharan Chandrashekar.", ["Hariharan Chandrashekar"]),
]


def write_ai_guide():
    import datetime
    texts = {fn: htmllib.unescape(re.sub(r"<[^>]+>", " ", BUILT[fn][2])) for fn in PAGE_ORDER}
    rows = []
    for topic, says, phrases in GUIDE_FACTS:
        where = [fn for fn in PAGE_ORDER if phrases and all(p.lower() in texts[fn].lower() for p in phrases)]
        if phrases and not where:
            sys.exit(f"ai-guide.md: no page says {phrases!r}. Fix GUIDE_FACTS or the page.")
        pages = ", ".join("/" if fn == "index.html" else "/" + fn for fn in where[:4]) + (" and others" if len(where) > 4 else "")
        rows.append(f"| {topic} | {says} | {pages or 'the whole site'} |")
    page_list = "\n".join(f"- [{BUILT[fn][0].split(' | ')[0]}]({url_for(fn)}): {BUILT[fn][1]}" for fn in PAGE_ORDER)
    guide = f"""# AltTech Consortium: site guide for AI assistants

Website: {SITE}
Updated: {datetime.date.today().isoformat()}

Use this file to check, summarise or answer questions about the website. It lists the figures people ask about most and the pages that state each one (paths are relative to the website address above). If this file and a page ever disagree, the page is right. Please flag the difference to {EMAILS[0][2]}.

## Key facts

| Topic | What the site says | Where |
|---|---|---|
""" + "\n".join(rows) + f"""

## Words the site uses

- **Free solution framework**: the free first step. Not a "free estimate", "free audit" or "free plan".
- **Detailed savings estimate**: the paid second step. Its fee comes off the contract.
- **KLD**: kilolitres a day. 1 KLD = 1,000 litres a day.
- **Lakh and crore**: Indian numbering. 1 lakh = 1,00,000 (100,000); 1 crore = 1,00,00,000 (10 million).
- **BOOT**: build, own, operate, transfer. We fund and run the system, then hand it over.
- **Net Zero Water**: the building takes no more fresh water than it gives back, by cutting demand, reusing water and harvesting rain.
- **Net Zero Energy**: the building makes as much clean energy as it uses over a year. Efficiency first, then on-site solar.
- **Watergy**: water and energy managed as one bill. Pumping and treating water takes power, and chillers take water to save power.

## How the savings calculator counts

Water at ₹100 per kilolitre, 360 days a year, 40% saved, and 3 kWh of pumping and treatment energy per kilolitre. Power: 15% saved by efficiency, up to 35% with rooftop solar. Carbon: 0.8 kg CO₂ per kWh (India's grid). These are deliberately conservative and the visitor can change the rates.

## Pages

{page_list}

## More

- [{SITE}llms.txt]({SITE}llms.txt): a short summary
- [{SITE}llms-full.txt]({SITE}llms-full.txt): every page as plain text, in one file
- [{SITE}sitemap.xml]({SITE}sitemap.xml): every page address
- Contact: {EMAILS[0][2]}, {PHONE}
"""
    with open(os.path.join(OUT, "ai-guide.md"), "w") as f:
        f.write(guide)


def write_crawler_files():
    with open(os.path.join(OUT, "llms.txt"), "w") as f:
        f.write(LLMS_TXT + (LLMS_GUIDE_LINE if LAUNCH else ""))
    parts = [LLMS_TXT.split("## Pages")[0].strip(), ""]
    for fn in PAGE_ORDER:
        title, desc, body = BUILT[fn]
        parts.append(f"---\n\n# {title.split(' | ')[0]}\nURL: {url_for(fn)}\n\n{desc}\n\n{to_text(body, keep_ask=(fn == 'contact.html'))}\n")
    with open(os.path.join(OUT, "llms-full.txt"), "w") as f:
        f.write("\n".join(parts))
    urls = "".join(f"  <url><loc>{url_for(fn)}</loc><changefreq>monthly</changefreq><priority>{'1.0' if fn == 'index.html' else '0.8' if fn in CRUMB or fn == 'solutions.html' else '0.6'}</priority></url>\n" for fn in PAGE_ORDER)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(("User-agent: *\nAllow: /\n\n# AI assistants: a short summary is at /llms.txt, the full text at /llms-full.txt, a fact guide at /ai-guide.md\n"
                 if INDEXABLE else ("# Launch preview" if PREVIEW else "# Design mockup") + ": not for search engines. The real site will allow crawling.\nUser-agent: *\nDisallow: /\n")
                + f"\nSitemap: {SITE}sitemap.xml\n")


# ------------------------------------------- launch: redirects and deploy notes
# Every address on the old alttechconsortium.in, and where it now lives.
REDIRECTS = {
    "about": "about.html", "contact": "contact.html",
    "managed": "sectors.html", "altech": "give-back.html", "project": "index.html", "team": "about.html#team",
    "approach": "how-it-works.html", "engage": "how-it-works.html", "resource": "resources.html", "solution": "solutions.html",
    "solution/solution1": "cooling.html", "solution/solution2": "solutions.html", "solution/solution3": "solutions.html",
    "solution/solution4": "water.html", "solution/solution5": "solar.html", "solution/solution6": "monitoring.html",
    "solution/solution7": "cooling.html", "solution/solution8": "cooling.html", "solution/solution9": "monitoring.html",
    **{"blogs/" + e["old"]: e["file"] for e in ESSAYS},
}


def redirect_html(target):
    full = SITE + target
    return f"""<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8">
<title>Moved</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{full}">
<meta http-equiv="refresh" content="0; url={full}">
<script>location.replace("{full}" + location.hash);</script>
</head><body><p>This page has moved to <a href="{full}">{full}</a>.</p></body></html>
"""


def write_launch_extras():
    import shutil
    src_assets = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
    shutil.copytree(src_assets, os.path.join(OUT, "assets"), dirs_exist_ok=True)
    os.makedirs(os.path.join(OUT, "_redirects"), exist_ok=True)
    for old, new in REDIRECTS.items():
        if old in ("about", "contact"):
            continue  # same name in the new site: about.html and contact.html replace them
        path = os.path.join(OUT, old + ".html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(redirect_html(new))
    # S3: one exact-key redirect object per old address (a real 301, no prefix matching)
    host = SITE.rstrip("/")
    lines = ["#!/bin/bash",
             "# Upload the new site to the existing AWS setup. Read DEPLOY.md first.",
             "# Fill in these two values (ask whoever manages the AWS account):",
             'BUCKET="your-s3-bucket-name"',
             'DISTRIBUTION="your-cloudfront-distribution-id"',
             "set -euo pipefail",
             'cd "$(dirname "$0")"',
             'case "$BUCKET" in your-*) echo "Set BUCKET and DISTRIBUTION at the top of this file first."; exit 1;; esac',
             "",
             "# 1. Back up the current live site",
             'mkdir -p "backup-$(date +%Y%m%d)" && aws s3 sync "s3://$BUCKET" "backup-$(date +%Y%m%d)"',
             "",
             "# 2. Upload the new site and remove the old site's files",
             'aws s3 sync . "s3://$BUCKET" --delete --exclude ".git*" --exclude "_*" --exclude "backup-*" --exclude "*.md" --exclude "*.sh" --exclude "CNAME.example" --include "ai-guide.md"',
             "# Text files for AI assistants: say they are UTF-8 so ₹ and – show correctly",
             'for f in llms.txt llms-full.txt; do aws s3 cp "$f" "s3://$BUCKET/$f" --content-type "text/plain; charset=utf-8" > /dev/null; done',
             'aws s3 cp ai-guide.md "s3://$BUCKET/ai-guide.md" --content-type "text/markdown; charset=utf-8" > /dev/null',
             "",
             "# 3. Send every old address (with or without .html) to its new page",
             ]
    for old, new in REDIRECTS.items():
        tgt = "/" + new
        lines.append(f'aws s3api put-object --bucket "$BUCKET" --key "{old}" --website-redirect-location "{tgt}" --content-type text/html > /dev/null')
        if old not in ("about", "contact"):
            lines.append(f'aws s3api put-object --bucket "$BUCKET" --key "{old}.html" --website-redirect-location "{tgt}" --content-type text/html > /dev/null')
    lines += ["",
              "# 4. Clear CloudFront's cache so visitors get the new site straight away",
              'aws cloudfront create-invalidation --distribution-id "$DISTRIBUTION" --paths "/*"',
              f'echo "Done. Check {host}/ and {host}/approach (should land on How it works)."']
    with open(os.path.join(OUT, "deploy-s3.sh"), "w") as f:
        f.write("\n".join(lines) + "\n")
    os.chmod(os.path.join(OUT, "deploy-s3.sh"), 0o755)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "DEPLOY.md"), os.path.join(OUT, "DEPLOY.md"))
    with open(os.path.join(OUT, "_redirects", "map.csv"), "w") as f:
        f.write("old address,new address\n" + "".join(f"/{o},/{n}\n" for o, n in REDIRECTS.items()))
    with open(os.path.join(OUT, "_config.yml"), "w") as f:
        f.write("# GitHub Pages: publish the site files only\nexclude:\n  - DEPLOY.md\n  - deploy-s3.sh\n  - CNAME.example\n")
    with open(os.path.join(OUT, "CNAME.example"), "w") as f:
        f.write(SITE.split("/")[2] + "\n")


if __name__ == "__main__":
    import sys
    if "--launch" in sys.argv:
        LAUNCH, INDEXABLE, OUT = True, True, LAUNCH_OUT
    if "--preview" in sys.argv:
        LAUNCH, PREVIEW, INDEXABLE, OUT = True, True, False, PREVIEW_OUT
        os.makedirs(OUT, exist_ok=True)
    build()
    write_crawler_files()
    if LAUNCH:
        write_ai_guide()
    if PREVIEW:  # site files only: no deploy script, and no redirects to the old live site
        import shutil
        shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)
        shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "favicon.ico"), OUT)
        for junk in ("cases/villa-enclave-plant.jpg", "cases/villa-enclave-water.jpg"):
            if os.path.exists(os.path.join(OUT, "assets", junk)):
                os.remove(os.path.join(OUT, "assets", junk))
        with open(os.path.join(OUT, "README.md"), "w") as f:
            f.write("# AltTech Consortium: launch preview\n\nThe launch-ready site, for review before it goes live at www.alttechconsortium.in. Hidden from search engines.\nDo not edit by hand: it is built from consortium-mockup with `python3 _build/build.py --preview`.\n")
        with open(os.path.join(OUT, "_config.yml"), "w") as f:
            f.write("# GitHub Pages: publish the site files only\nexclude:\n  - README.md\n")
    elif LAUNCH:
        write_launch_extras()
    print("Built", sorted(f for f in os.listdir(OUT) if f.endswith(".html")))
