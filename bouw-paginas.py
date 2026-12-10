#!/usr/bin/env python3
"""Genereert de dienstpagina's van Complete AI uit één sjabloon.

Kop, voet, navigatie en structuurdata staan hier één keer, zodat ze op
elke pagina identiek zijn. Inhoud per pagina staat onderaan in PAGINAS.
Draaien met:  python3 bouw-paginas.py
"""
import json, html, os, hashlib, re
from html import unescape as html_unescape


def stempel(bestand):
    """Korte afdruk van de inhoud. Verandert het bestand, dan verandert de URL,
    en haalt elke browser hem opnieuw op in plaats van de oude uit zijn cache."""
    pad = os.path.join(os.path.dirname(os.path.abspath(__file__)), bestand)
    with open(pad, "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


CSS_V = stempel("stijl.css")
JS_V = stempel("script.js")

DOMEIN = "https://complete-ai.nl"

import bouw_nieuw as nieuw   # nieuwe kop, voet en schil-css (12-11-2026)


MERK_SVG = """<svg viewBox="0 0 32 32" aria-hidden="true">
        <rect x="2.34" y="2.34" width="27.32" height="27.32" rx="8.8" fill="none" stroke="#D8BC8A" stroke-width="1.5"/>
        <path d="M10.57 16L21.43 10.06M10.57 16L21.43 21.94M21.43 10.06V21.94" stroke="#D8BC8A" stroke-width="1.2" stroke-linecap="round" fill="none"/>
        <circle cx="10.57" cy="16" r="2.58" fill="#F4F1EA"/>
        <circle cx="21.43" cy="10.06" r="2.58" fill="#F4F1EA"/>
        <circle cx="21.43" cy="21.94" r="2.58" fill="#F4F1EA"/>
      </svg>"""

NAV = [("ai-telefonist.html", "AI-telefonist"),
       ("whatsapp-automatisering.html", "WhatsApp"),
       ("automatisering.html", "Automatisering"),
       ("websites.html", "Websites"),
       ("pakketten.html", "Pakketten"),
       ("index.html#over", "Over Glenn")]

KLOK = ('<svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" '
        'stroke-width="1.6" stroke-linecap="round"><circle cx="8" cy="8" r="6.2"/>'
        '<path d="M8 4.6V8l2.4 1.5"/></svg>')

PIJL = ('<svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" '
        'stroke-width="2.2"><path d="M2 8h11M9 4l4 4-4 4"/></svg>')


def kop_html(actief):
    stukjes = []
    for h, t in NAV:
        huidig = ' aria-current="page"' if h == actief else ''
        stukjes.append('\n      <a href="%s"%s>%s</a>' % (h, huidig, t))
    links = "".join(stukjes)
    return f"""<header class="balk" id="balk">
  <div class="wrap">
    <button type="button" class="menuknop" id="menuknop" aria-expanded="false" aria-controls="mobielmenu" aria-label="Menu openen">
      <span></span><span></span><span></span>
    </button>
    <a class="merk" href="index.html" aria-label="Complete AI, naar de homepage">
      {MERK_SVG}
      <b>Complete<span> AI</span></b>
    </a>
    <nav class="menu">{links}
    </nav>
    <a class="knop knop-vol" href="index.html#contact">Plan een intake</a>
  </div>
  <div class="mobiel-waas" id="mobielwaas"></div>
  <div class="mobiel" id="mobielmenu">
    <a class="knop knop-vol mm-actie" href="index.html#contact">Plan een gratis intake</a>
    <p class="mm-kop">Diensten</p>
    <ul class="mm-lijst">
      <li><a href="ai-telefonist.html">AI-telefonist<span>Operationeel binnen 2 weken</span></a></li>
      <li><a href="whatsapp-automatisering.html">WhatsApp<span>Berichten die zichzelf afhandelen</span></a></li>
      <li><a href="automatisering.html">Automatisering<span>Live binnen enkele werkdagen</span></a></li>
      <li><a href="websites.html">Websites<span>Live in 1 tot 2 weken</span></a></li>
    </ul>
    <p class="mm-kop">Meer</p>
    <ul class="mm-lijst">
      <li><a href="pakketten.html">Pakketten<span>Stel zelf een pakket samen</span></a></li>
      <li><a href="index.html#over">Over Glenn<span>Wie u aan de lijn krijgt</span></a></li>
    </ul>
    <p class="mm-voet">glenn@complete-ai.nl · Nederland &amp; België</p>
  </div>
</header>"""


VOET = f"""<footer>
  <div class="wrap">
    <div class="voet">
      <div>
        <a class="merk" href="index.html" aria-label="Complete AI">
          {MERK_SVG}
          <b>Complete<span> AI</span></b>
        </a>
        <p style="max-width:38ch">AI-telefonist, WhatsApp-automatisering, automatisering van administratie en klantcontact, en websites voor bedrijven in Nederland en België.</p>
      </div>
      <div>
        <p class="voetkop">Diensten</p>
        <ul>
          <li><a href="ai-telefonist.html">AI-telefonist</a></li>
          <li><a href="whatsapp-automatisering.html">WhatsApp-automatisering</a></li>
          <li><a href="automatisering.html">Automatisering</a></li>
          <li><a href="websites.html">Websites</a></li>
          <li><a href="case-aronza.html">Klantcase: Aronza</a></li>
        </ul>
      </div>
      <div>
        <p class="voetkop">Kennis</p>
        <ul>
          <li><a href="gidsen.html">Alle gidsen en tools</a></li>
          <li><a href="ai-voor-uw-bedrijf.html">AI voor uw bedrijf</a></li>
          <li><a href="bedrijfsprocessen-automatiseren-voorbeelden.html">Processen automatiseren</a></li>
          <li><a href="wat-is-workflow-automatisering.html">Workflow automatisering</a></li>
          <li><a href="ai-agent-voor-uw-bedrijf.html">AI-agent</a></li>
          <li><a href="wat-kost-automatisering.html">Wat kost automatisering</a></li>
          <li><a href="offertes-automatiseren.html">Offertes automatiseren</a></li>
          <li><a href="facturen-automatisch-versturen.html">Facturen automatisch versturen</a></li>
          <li><a href="whatsapp-business-automatisch-antwoorden.html">WhatsApp Business automatisch antwoorden</a></li>
          <li><a href="gemiste-oproepen-berekenen.html">Rekentool: gemiste oproepen</a></li>
        </ul>
      </div>
      <div>
        <p class="voetkop">Contact</p>
        <ul>
          <li><a href="mailto:glenn@complete-ai.nl">glenn@complete-ai.nl</a></li>
          <li><a href="tel:+31624569686">+31 6 24 56 96 86</a></li>
          <li><a href="index.html#contact">Plan een intake</a></li>
          <li><a href="klantenapp.html">Inloggen klantenapp</a></li>
          <li><a href="index.html#vragen">Veelgestelde vragen</a></li>
          <li><a href="privacy.html">Privacyverklaring</a></li>
          <li><a href="voorwaarden.html">Algemene voorwaarden</a></li>
          <li><a href="gegevens-verwijderen.html">Gegevens verwijderen</a></li>
        </ul>
      </div>
    </div>
    <div class="slot">
      <span>© <span id="jaar">2026</span> Complete AI</span>
      <span>Spits 12, 4617 GP Bergen op Zoom</span>
      <span>KvK 98445235</span>
      <span>btw-id NL005331991B91</span>
      <span>Nederland &amp; België</span>
      <span><a href="privacy.html">Privacyverklaring</a></span>
      <span><a href="voorwaarden.html">Algemene voorwaarden</a></span>
      <span><a href="gegevens-verwijderen.html">Gegevens verwijderen</a></span>
    </div>
  </div>
</footer>"""


def kop_html(actief):
    """Kop uit de nieuwe site (bouw_nieuw.py). De oude pagina's hebben geen eigen actieve stand."""
    return nieuw.kop("")


VOET = nieuw.VOET


def datums_schema(bestand):
    """datePublished en dateModified, alleen met de echte datums uit paginadata.json en sitemap-stand.json (zie bouw_nieuw.paginadata)."""
    d = nieuw.PAGINADATA.get(bestand)
    return {"datePublished": d["gepubliceerd"], "dateModified": d["gewijzigd"]} if d else {}


def schema(p):
    hoofd = ({"@type": "Article",
              "@id": f"{DOMEIN}/{p['bestand']}#case",
              "headline": p["dienst"],
              "description": p["omschrijving"],
              "author": ({"@type": "Person", "@id": nieuw.PERSOON_ID, "name": "Glenn van Wijngaarden",
                          "jobTitle": "Oprichter", "url": f"{DOMEIN}/over-ons.html",
                          "worksFor": {"@id": f"{DOMEIN}/#organisatie"}}
                         if p.get("soort") == "gids" else
                         {"@type": "Organization", "@id": f"{DOMEIN}/#organisatie", "name": "Complete AI"}),
              "publisher": {"@type": "Organization", "@id": f"{DOMEIN}/#organisatie", "name": "Complete AI"},
              "inLanguage": "nl-NL",
              "image": f"{DOMEIN}/og-complete-ai.jpg",
              "url": f"{DOMEIN}/{p['bestand']}",
              **datums_schema(p['bestand'])}
             if p.get("soort") in ("case", "gids") else
             {"@type": "Service",
              "@id": f"{DOMEIN}/{p['bestand']}#dienst",
              "name": p["dienst"],
              "description": p["omschrijving"],
              "serviceType": p["dienst"],
              "provider": {"@type": "Organization", "@id": f"{DOMEIN}/#organisatie",
                           "name": "Complete AI"},
              "areaServed": [{"@type": "Country", "name": "Nederland"},
                             {"@type": "Country", "name": "België"}],
              "url": f"{DOMEIN}/{p['bestand']}"})
    pagina = {"@type": "WebPage", "@id": f"{DOMEIN}/{p['bestand']}#pagina",
              "url": f"{DOMEIN}/{p['bestand']}", "name": p["titel"],
              "description": p["beschrijving"], "inLanguage": "nl-NL",
              "isPartOf": {"@id": f"{DOMEIN}/#website"}}
    graaf = [
        pagina,
        hoofd,
        {"@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Complete AI", "item": f"{DOMEIN}/"},
             {"@type": "ListItem", "position": 2, "name": p["dienst"], "item": f"{DOMEIN}/{p['bestand']}"}]},
    ]
    if p.get("vragen"):
        graaf.append({"@type": "FAQPage", "@id": f"{DOMEIN}/{p['bestand']}#vragen",
                      "mainEntity": [{"@type": "Question", "name": v,
                                      "acceptedAnswer": {"@type": "Answer", "text": a}}
                                     for v, a in p["vragen"]]})
    return ('<script type="application/ld+json">\n'
            + json.dumps({"@context": "https://schema.org", "@graph": graaf},
                         ensure_ascii=False, indent=2) + '\n</script>')


def byline_html(p):
    dr = nieuw.datumregel(p["bestand"]) if p.get("soort") in ("case", "gids") else ""
    extra = f" · {dr}" if dr else ""
    return f'<p class="byline">Door <b>Glenn van Wijngaarden</b>, oprichter van Complete AI{extra}</p>'


def vragen_html(vragen):
    if not vragen:
        return ""
    items = "\n        ".join(
        f"<details><summary>{html.escape(v)}</summary><p>{a}</p></details>" for v, a in vragen)
    return f"""
  <hr class="streep">

  <section id="vragen">
    <div class="wrap">
      <div class="sectiekop midden reveal">
        <p class="label"><i></i>Veelgestelde vragen</p>
        <h2>Antwoord op de vragen die het vaakst gesteld worden.</h2>
      </div>
      <div class="vragen reveal">
        {items}
      </div>
    </div>
  </section>"""


def verder_html(pagina):
    huidig = pagina["bestand"]
    lijst = BRANCHE_VERDER if pagina.get("groep") == "branche" else VERDER
    kaarten = [k for k in lijst if k[0] != huidig and k[0] not in pagina.get("verder_zonder", ())]
    blokken = "\n        ".join(
        f'<a href="{h}"><em>{e}</em><b>{t}</b><span>{o}</span></a>' for h, e, t, o in kaarten)
    return f"""
  <hr class="streep">

  <section id="verder">
    <div class="wrap">
      <div class="sectiekop reveal">
        <p class="label"><i></i>Meer diensten</p>
        <h2>Gerelateerde diensten.</h2>
      </div>
      <div class="verder reveal">
        {blokken}
      </div>
    </div>
  </section>"""


VERDER = [
    ("ai-telefonist.html", "Dienst", "AI-telefonist",
     "Neemt op wanneer u dat niet kunt: 's avonds, weekend, drukte."),
    ("whatsapp-automatisering.html", "Dienst", "WhatsApp-automatisering",
     "Vragen, afspraken en herinneringen via WhatsApp, ook buiten kantooruren."),
    ("automatisering.html", "Dienst", "Automatisering",
     "Offertes, facturen en planning zonder overtypen."),
    ("websites.html", "Dienst", "Websites",
     "Een snelle site die klanten naar uw telefoon en agenda leidt."),
    ("case-aronza.html", "Eigen bedrijf", "Aronza",
     "Vier tot zes uur administratie per week teruggebracht tot nul."),
    ("software-voor-installatiebedrijven.html", "Gids", "Software voor installatiebedrijven",
     "Aanvraag, offerte, planning, werkbon en factuur in één app."),
    ("ai-telefonist-installatiebedrijf.html", "Gids", "AI-telefonist voor installatiebedrijven",
     "Spoed gaat direct naar u, een gewone aanvraag komt compleet binnen."),
    ("gidsen.html", "Gidsen", "Gidsen en tools",
     "Uitleg over AI en automatisering, met bronnen."),
    ("gemiste-oproepen-berekenen.html", "Rekentool", "Gemiste oproepen berekenen",
     "Wat kost een gemiste oproep u? Bereken het met uw eigen cijfers."),
]

# Branchepagina's wijzen naar elkaar en naar de twee diensten die daar
# het meest spelen; de volledige dienstenlijst staat in de voet.
BRANCHE_VERDER = [
    ("ai-voor-garagebedrijven.html", "Branche", "Garagebedrijven",
     "APK-herinneringen, planning en statusberichten zonder handwerk."),
    ("ai-voor-bouw-en-installatie.html", "Branche", "Bouw &amp; installatie",
     "Aanvragen vastleggen tijdens het werk, offertes en facturen zonder avondwerk."),
    ("ai-telefonist.html", "Dienst", "AI-telefonist",
     "Het onderdeel dat in elke branche als eerste terugkomt."),
]


# Dienstpagina's bestaan uit lange tekstsecties. Bezoekers willen eerst het
# overzicht; wie meer wil weten klapt een onderdeel open. De tekst blijft in
# de pagina staan (Google leest ook ingeklapte tekst), alleen de lap verdwijnt.
KLAP = {"websites.html", "automatisering.html", "ai-telefonist.html",
        "whatsapp-automatisering.html"}
SECTIE_RE = re.compile(
    r'(<section[^>]*?)>\s*<div class="wrap">\s*<div class="sectiekop reveal">(.*?)</div>(.*?)</div>\s*</section>', re.S)


def klap(p):
    inhoud = p["inhoud"]
    if p["bestand"] not in KLAP:
        return inhoud
    eerste = [True]

    def om(m):
        kop, rest = m.group(2), m.group(3)
        if 'class="proza' not in rest:
            return m.group(0)
        label = re.search(r'<p class="label"><i></i>(.*?)</p>', kop, re.S)
        titel = re.search(r'<h2>(.*?)</h2>', kop, re.S)
        if not titel:
            return m.group(0)
        intro = re.sub(r'<p class="label">.*?</p>|<h2>.*?</h2>', "", kop, flags=re.S).strip()
        rest = rest.replace('class="proza reveal"', 'class="proza"')
        tag = m.group(1)
        tag = tag[:-1] if tag.endswith(">") else tag
        tag = re.sub(r'\sclass="[^"]*"', "", tag)
        voorop = ""
        if eerste[0]:
            eerste[0] = False
            voorop = ('<div class="wrap verdiepintro reveal"><p class="label"><i></i>Verdieping</p>'
                      '<p>Kies het onderwerp dat u wilt weten. Elk onderdeel klapt uit.</p></div>\n  ')
        lab = f'<span class="verdiep-label">{label.group(1)}</span>' if label else ""
        return (f'{voorop}{tag} class="verdiepsectie">\n    <div class="wrap">\n'
                f'      <details class="verdiep"><summary>{lab}<h2>{titel.group(1)}</h2></summary>'
                f'{intro}{rest}</details>\n    </div>\n  </section>')

    return SECTIE_RE.sub(om, inhoud)


def woorden_in_main(doc):
    """Aantal woorden in de zichtbare tekst van <main> van een gebouwde pagina (dus inclusief kop, inleiding, vragen en slot)."""
    m = re.search(r"<main[^>]*>(.*?)</main>", doc, re.S)
    tekst = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", m.group(1) if m else doc, flags=re.S)
    return len(re.findall(r"\w+", html_unescape(re.sub(r"<[^>]+>", " ", tekst))))


def leestijd(doc):
    """'Leestijd ongeveer N minuten': het aantal woorden gedeeld door 200 (gangbare leessnelheid voor Nederlandse tekst), op hele minuten, minstens 1."""
    return f"Leestijd ongeveer {max(1, round(woorden_in_main(doc) / 200))} minuten"


def bouw(p):
    """Bouwt de pagina. Staat er 'Leestijd' in levertijd, dan wordt het getal berekend uit de gebouwde pagina zelf (twee keer renderen)."""
    if re.match(r"Leestijd", p.get("levertijd", "")):
        p = dict(p, levertijd="Leestijd ongeveer 0 minuten")
        p["levertijd"] = leestijd(_render(p))
    return _render(p)


def _render(p):
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(p['titel'])}</title>
<meta name="description" content="{html.escape(p['beschrijving'])}">
<link rel="canonical" href="{DOMEIN}/{p['bestand']}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#0A1633">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; script-src 'self' 'unsafe-inline'; form-action 'self' https://formsubmit.co; connect-src 'self' https://complete-ai-production.up.railway.app; frame-ancestors 'none'; base-uri 'self'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">

<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="Complete AI">
<meta property="og:url" content="{DOMEIN}/{p['bestand']}">
<meta property="og:title" content="{html.escape(p['titel'])}">
<meta property="og:description" content="{html.escape(p['beschrijving'])}">
<meta property="og:image" content="{DOMEIN}/og-complete-ai.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">

<link rel="preload" href="archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="stijl.css?v={CSS_V}">
<link rel="stylesheet" href="nieuw-schil.css?v={nieuw.SCHIL_V}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/favicon-180.png">
<link rel="manifest" href="/site.webmanifest">

{schema(p)}
</head>
<body>

{kop_html(p['bestand'])}

<main>
  <div class="paginakop">
    <div class="wrap">
      <nav class="kruimels" aria-label="Kruimelpad">
        <a href="index.html">Complete AI</a><span>→</span><span>{p['dienst']}</span>
      </nav>
      <p class="label" style="margin-top:1.6rem"><i></i>{p['ogen']}</p>
      <h1>{p['h1']}</h1>
      <p class="lead">{p['lead']}</p>
      {byline_html(p)}
      <div class="kop-acties">
        <a class="knop knop-vol" href="index.html#contact">Plan een gratis intake {PIJL}</a>
        <span class="kop-tijd">{KLOK}{p['levertijd']}</span>
      </div>
      <div class="uitkomsten reveal">
        {"".join(f'<div><b>{b}</b><span>{s}</span></div>' for b, s in p['uitkomsten'])}
      </div>
    </div>
  </div>

  <hr class="streep">

{klap(p)}
{vragen_html(p.get('vragen'))}

  <hr class="streep">

  <section id="afsluiting">
    <div class="wrap">
      <div class="slotblok reveal">
        <h2>{p['slot_kop']}</h2>
        <p>{p['slot_tekst']}</p>
        <a class="knop knop-vol" href="index.html#contact">Plan een gratis intake {PIJL}</a>
      </div>
    </div>
  </section>
{verder_html(p)}
</main>

{VOET}

<script src="script.js?v={JS_V}" defer></script>
{p.get('script', '')}
</body>
</html>
"""


def bouw_404():
    """Vriendelijke 404 (GitHub Pages toont 404.html bij een onbekend adres): verwijst naar de
    diensten, niet geïndexeerd."""
    kaarten = "\n        ".join(
        f'<a href="{h}"><em>{e}</em><b>{t}</b><span>{o}</span></a>' for h, e, t, o in VERDER)
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<base href="/">
<title>Pagina niet gevonden | Complete AI</title>
<meta name="description" content="Deze pagina bestaat niet (meer). Kies hieronder een dienst of ga terug naar de homepage van Complete AI.">
<meta name="robots" content="noindex, follow">
<meta name="theme-color" content="#0A1633">
<link rel="preload" href="/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/stijl.css?v={CSS_V}">
<link rel="stylesheet" href="/nieuw-schil.css?v={nieuw.SCHIL_V}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
</head>
<body>
{kop_html("")}
<main>
  <div class="paginakop">
    <div class="wrap">
      <p class="label"><i></i>Fout 404</p>
      <h1>Deze pagina <span class="glans">bestaat niet</span> (meer).</h1>
      <p class="lead">Het adres klopt niet of de pagina is verplaatst. Hieronder staat wat er wel is, of ga naar de <a href="/">homepage</a>.</p>
    </div>
  </div>
  <hr class="streep">
  <section id="verder">
    <div class="wrap">
      <div class="verder reveal">
        {kaarten}
      </div>
    </div>
  </section>
</main>
{VOET}
<script src="/script.js?v={JS_V}" defer></script>
</body>
</html>
"""


# Complete AI biedt adverteren en social media niet meer aan (Glenn, 10-11-2026). Wie een oud adres uit Google of een link opent, gaat direct door naar de
# startpagina: een directe meta-refresh telt voor Google als doorverwijzing. De pagina's staan niet meer in de sitemap en nergens meer in de site.
OMLEIDINGEN = {"adverteren.html": "/", "social-media.html": "/",
               # Glenn, 11-11-2026: wij verbeteren geen SEO; de site is compacter (kapsalons en horeca vallen buiten de doelgroep)
               "vindbaarheid-seo.html": "/", "ai-voor-kapsalons.html": "/automatisering.html",
               "ai-voor-de-horeca.html": "/automatisering.html"}


def bouw_omleiding(doel="/"):
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Complete AI — automatisering en AI-telefonist</title>
<meta name="description" content="Deze pagina is verplaatst. Ga naar de startpagina van Complete AI.">
<link rel="canonical" href="{DOMEIN}{doel}">
<meta http-equiv="refresh" content="0; url={doel}">
<meta name="robots" content="noindex, follow">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
</head>
<body>
<p>Deze pagina is verplaatst. <a href="{doel}">Ga verder op complete-ai.nl</a>.</p>
</body>
</html>
"""


if __name__ == "__main__":
    from inhoud_paginas import PAGINAS
    from inkorten import inkorten
    PAGINAS = [p for p in inkorten(PAGINAS) if p["bestand"] not in OMLEIDINGEN]
    hier = os.path.dirname(os.path.abspath(__file__))
    for p in PAGINAS:
        pad = os.path.join(hier, p["bestand"])
        with open(pad, "w", encoding="utf-8") as f:
            f.write(bouw(p))
        print(f"  {p['bestand']:24} {os.path.getsize(pad)//1024} kB")

    with open(os.path.join(hier, "404.html"), "w", encoding="utf-8") as f:
        f.write(bouw_404())
    for oud, doel in OMLEIDINGEN.items():
        with open(os.path.join(hier, oud), "w", encoding="utf-8") as f:
            f.write(bouw_omleiding(doel))
        print(f"  {oud:24} omleiding naar {doel}")
    print("  404.html                 geschreven")

    # index.html en privacy.html worden met de hand onderhouden; hun
    # verwijzingen naar stijl en script krijgen hier hetzelfde stempel.
    for hand in ("index.html", "pakketten.html", "privacy.html"):
        pad = os.path.join(hier, hand)
        if not os.path.exists(pad):
            continue
        with open(pad, encoding="utf-8") as f:
            t = f.read()
        nieuw_t = re.sub(r'stijl\.css(\?v=[0-9a-f]+)?', "stijl.css?v=" + CSS_V, t)
        nieuw_t = re.sub(r'script\.js(\?v=[0-9a-f]+)?', "script.js?v=" + JS_V, nieuw_t)
        if nieuw_t != t:
            with open(pad, "w", encoding="utf-8") as f:
                f.write(nieuw_t)
            print(f"  {hand:24} stempel bijgewerkt")
    print(f"  stempels: stijl.css?v={CSS_V} · script.js?v={JS_V}")
