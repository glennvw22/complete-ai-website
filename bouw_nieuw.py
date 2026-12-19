#!/usr/bin/env python3
"""Bouwt de nieuwe pagina's van Complete AI (12-11-2026).

Kop, voet en onderdelen staan hier één keer. Draaien, in de map site/:
    python3 bouw-nieuw.py

Schrijft: index.html, oplossingen.html, werkwijze.html, resultaten.html,
scan.html, voorbeeld.html, kantoorbarometer.html, partners.html, beoordeling.html, over-ons.html en
(sinds 7-12-2026) klantenapp.html. De bestaande dienstpagina's en gidsen worden door
bouw-paginas.py gebouwd en gebruiken dezelfde kop en voet (zie KOP en VOET).

Regels uit de kluis die hier gelden:
  - formele u-vorm, korte zinnen, geen gedachtestreepjes;
  - nergens een bedrag of percentage van ons, en geen verzonnen getal;
  - klantnamen: alleen Metaaltechniek Timmermans en Uiterst Groen Energietechniek, als referentie
    (Glenn, 4-12-2026). Geen andere klant erbij zonder zijn besluit, ook niet een klant wiens werk
    nog loopt. Geen adressen, geen namen van personen, geen uitspraken die wij niet hebben:
    een citaat komt alleen via de beoordelingslink, na goedkeuring van Glenn. De lijst staat
    hieronder in REFERENTIES, op één plek;
  - niet aanbieden: SEO, adverteren, social media;
  - geen plaats van vestiging als verkoopargument.
"""
import hashlib, html, json, os, re

HIER = os.path.dirname(os.path.abspath(__file__))
DOMEIN = "https://complete-ai.nl"
TEL = "+31 6 24 56 96 86"
TEL_LINK = "+31624569686"
MAIL = "glenn@complete-ai.nl"

# Bedrijfsgegevens (naam, adres, KvK, btw-identificatienummer) staan nergens met de hand in deze bestanden. Ze komen uit bedrijf.json, dat
# gereedschap/bedrijf-ophalen.mjs schrijft uit Instellingen → Bedrijfsgegevens van het dashboard en het KvK-register (3-12-2026).
with open(os.path.join(HIER, "bedrijf.json"), encoding="utf-8") as _f:
    BEDRIJF = json.load(_f)
KVK = BEDRIJF["kvk"]
BTW_ID = BEDRIJF["btw_id"]
_A = BEDRIJF["adres"]
ADRES_REGEL = f'{_A["straat"]} {_A["huisnummer"]}, {_A["postcode"]} {_A["plaats"]}'
MAANDEN = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"]


def datum_nl(iso):
    """'2026-11-30' wordt '30 november 2026'."""
    j, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {MAANDEN[m - 1]} {j}"


def paginadata():
    """Echte publicatiedatums per pagina (paginadata.json, uit de eerste commit van het bestand) en wijzigingsdatums (sitemap-stand.json,
    die alleen verandert als de inhoud echt verandert). Nooit een verzonnen of automatisch vernieuwde datum."""
    uit = {}
    try:
        with open(os.path.join(HIER, "paginadata.json"), encoding="utf-8") as f:
            pub = json.load(f)
    except OSError:
        pub = {}
    try:
        with open(os.path.join(HIER, "sitemap-stand.json"), encoding="utf-8") as f:
            stand = json.load(f)
    except OSError:
        stand = {}
    for naam, rij in pub.items():
        uit[naam] = {"gepubliceerd": rij["gepubliceerd"], "gewijzigd": (stand.get(naam) or {}).get("lastmod") or rij["gepubliceerd"]}
    return uit


PAGINADATA = paginadata()


def datumregel(bestand, voorvoegsel=""):
    """Zichtbare regel 'Gepubliceerd ... · Bijgewerkt ...' met <time>. Leeg als er voor deze pagina geen echte datum is."""
    d = PAGINADATA.get(bestand)
    if not d:
        return ""
    g, w = d["gepubliceerd"], d["gewijzigd"]
    deel = [f'Gepubliceerd <time datetime="{g}">{datum_nl(g)}</time>']
    if w != g:
        deel.append(f'Bijgewerkt <time datetime="{w}">{datum_nl(w)}</time>')
    return voorvoegsel + " · ".join(deel)


def stempel(bestand):
    with open(os.path.join(HIER, bestand), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


def schrijf_schil_css():
    """nieuw-schil.css: alleen kopbalk, knoppen en voet, met eigen bereik. De oude pagina's (diensten,
    gidsen) laden dit naast stijl.css, zodat zij dezelfde kop en voet krijgen zonder dat de rest verschuift.
    Bron is nieuw.css zelf, zodat er één plek is waar kop en voet worden aangepast."""
    c = open(os.path.join(HIER, "nieuw.css"), encoding="utf-8").read()
    tokens = re.search(r":root\{(.*?)\}", c, re.S).group(1)
    def stuk(van, tot):
        i = c.index(van)
        j = c.index(tot, i + len(van))
        return c[i:j]
    delen = [
        stuk(".n-sr{", ".n-wrap{"),
        stuk(".n-wrap{", ".n-glans{"),
        stuk("/* ── kopbalk ── */", "/* ── secties en koppen ── */"),
        stuk("/* ── voet ── */", "/* ═════════════ de tijdverlies-scan"),
        stuk("@media (max-width:1100px){", "@media (max-width:900px){"),
    ]
    bereik = ".n-balk,.n-mobiel,.n-waas,.n-voet,.n-skip"
    kop = ("/* Gegenereerd door bouw_nieuw.py uit nieuw.css. Niet met de hand aanpassen. */\n"
           '@font-face{font-family:"Archivo";font-style:normal;font-weight:400 700;font-display:swap;src:url("archivo.woff2") format("woff2")}\n'
           + bereik + "{" + tokens + "}\n"
           ".n-balk,.n-balk *,.n-voet,.n-voet *,.n-mobiel,.n-mobiel *,.n-skip{box-sizing:border-box}\n"
           ".n-balk,.n-voet{font-family:var(--f);font-size:17px;line-height:1.62;color:var(--inkt);text-align:left}\n"
           ".n-voet{background:var(--void)}\n"
           ".n-balk a,.n-voet a,.n-mobiel a{color:inherit}\n"
           ".n-balk ul,.n-voet ul,.n-mobiel ul{list-style:none;margin:0;padding:0}\n"
           ".n-balk p,.n-voet p,.n-mobiel p{margin:0}\n"
           ".n-balk svg,.n-voet svg{display:block;max-width:100%}\n"
           ".n-balk button{font:inherit;color:inherit}\n")
    with open(os.path.join(HIER, "nieuw-schil.css"), "w", encoding="utf-8") as f:
        f.write(kop + "".join(delen))


schrijf_schil_css()
CSS_V, JS_V, SCAN_V, SCHIL_V = stempel("nieuw.css"), stempel("nieuw.js"), stempel("scan.js"), stempel("nieuw-schil.css")
BEO_V = stempel("beoordeling.js")
TUN_V = stempel("tunnel.js")
FT_V = stempel("funnelteller.js")
METING_V, METING_CSS_V = stempel("meting.js"), stempel("meting.css")

ICON = {
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "kruis": '<path d="M6 6l12 12M18 6L6 18"/>',
    "pijl": '<path d="M4 12h15M13 6l6 6-6 6"/>',
    "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    "kist": '<path d="M3.5 8L12 4l8.5 4v8L12 20l-8.5-4z"/><path d="M3.5 8L12 12l8.5-4M12 12v8"/>',
    "klant": '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-3.9 3.1-7 7-7s7 3.1 7 7"/>',
    "tel": '<path d="M6.5 3.5h3l1.5 4-2 1.5a11 11 0 005.5 5.5L16 12.5l4 1.5v3a2 2 0 01-2 2A15 15 0 014.5 5.5a2 2 0 012-2z"/>',
    "chat": '<path d="M4 5.5h16v10.5H10l-5.5 4v-4H4z"/>',
    "factuur": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
    "portaal": '<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M3 9.5h18M7 14.5h5"/>',
    "agenda": '<rect x="4" y="5" width="16" height="15" rx="2.5"/><path d="M8 3v4M16 3v4M4 10h16"/>',
    "web": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
    "mail": '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3.5 7.5l8.5 6 8.5-6"/>',
    "zoek": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    "waarsch": '<path d="M12 4l9 16H3z"/><path d="M12 10v4.5M12 17.5v.01"/>',
    "maan": '<path d="M20 14.5A8 8 0 019.5 4a8 8 0 1010.5 10.5z"/>',
    "klok": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "slot": '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 018 0v2.5"/>',
    "koppel": '<path d="M9.5 14.5l5-5M8 11l-2 2a3.5 3.5 0 005 5l2-2M16 13l2-2a3.5 3.5 0 00-5-5l-2 2"/>',
    "oog": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    "tijdlijn": '<circle cx="6" cy="6" r="2"/><circle cx="6" cy="18" r="2"/><path d="M6 8v8M10 6h9M10 18h9M10 12h6"/>',
    "mobiel": '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    "scherm": '<rect x="3" y="4.5" width="18" height="12" rx="2"/><path d="M8 20.5h8M12 16.5v4"/>',
}


def ic(naam, klasse=""):
    k = f' class="{klasse}"' if klasse else ""
    return (f'<svg{k} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[naam]}</svg>')


MERK_SVG = """<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="2.34" y="2.34" width="27.32" height="27.32" rx="8.8" fill="none" stroke="#2E7BFF" stroke-width="1.68"/><path d="M10.57 16L21.43 10.06M10.57 16L21.43 21.94M21.43 10.06V21.94" stroke="#2E7BFF" stroke-width="1.34" stroke-linecap="round" fill="none"/><circle cx="10.57" cy="16" r="2.58" fill="#6FA2FF"/><circle cx="21.43" cy="10.06" r="2.58" fill="#6FA2FF"/><circle cx="21.43" cy="21.94" r="2.58" fill="#6FA2FF"/></svg>"""

NAV = [("oplossingen.html", "Oplossingen"),
       ("werkwijze.html", "Werkwijze"),
       ("resultaten.html", "Resultaten"),
       ("scan.html", "Tijdverlies-scan"),
       ("over-ons.html", "Over ons"),
       ("/#contact", "Contact")]

LADE = [("oplossingen.html", "Oplossingen", "Wat wij automatiseren"),
        ("werkwijze.html", "Werkwijze", "Van kennismaking tot live"),
        ("resultaten.html", "Resultaten", "Wat wij voor vakbedrijven bouwden"),
        ("scan.html", "Tijdverlies-scan", "Gratis, direct een uitslag"),
        ("voorbeeld.html", "Voorbeeld op naam", "Een werkende app met uw bedrijfsnaam"),
        ("ai-telefonist.html", "AI-telefonist", "Neemt op wanneer u dat niet kunt"),
        ("whatsapp-automatisering.html", "WhatsApp", "Berichten die zichzelf afhandelen"),
        ("websites.html", "Websites", "Live in één tot twee weken"),
        ("over-ons.html", "Over ons", "Wie u aan de lijn krijgt")]


def kop(actief=""):
    huidig = ' aria-current="page"'
    links = "".join(
        f'\n      <a href="{h}"{huidig if h == actief else ""}>{t}</a>' for h, t in NAV)
    lade = "".join(f'<li><a href="{h}">{t}<span>{o}</span></a></li>' for h, t, o in LADE)
    return f"""<a class="n-skip" href="#inhoud">Naar de inhoud</a>
<header class="n-balk" id="balk">
  <div class="n-wrap">
    <a class="n-merk" href="/" aria-label="Complete AI, naar de startpagina">{MERK_SVG}<b>Complete<span> AI</span></b></a>
    <nav class="n-menu" aria-label="Hoofdmenu">{links}
    </nav>
    <a class="n-knop n-knop-vol n-knop-klein" href="/#contact">Plan een kennismaking</a>
    <button type="button" class="n-menuknop" id="menuknop" aria-expanded="false" aria-controls="mobielmenu" aria-label="Menu openen"><span></span><span></span><span></span></button>
  </div>
  <div class="n-waas" id="mobielwaas"></div>
  <div class="n-mobiel" id="mobielmenu">
    <a class="n-knop n-knop-vol" href="/#contact">Plan een kennismaking</a>
    <ul>{lade}</ul>
    <p class="n-klein">{MAIL} · {TEL}</p>
  </div>
</header>"""


def _profiellabel(url):
    return "Facebook" if "facebook.com" in url else "LinkedIn" if "linkedin.com" in url else "Instagram" if "instagram.com" in url else None


# Eigen profielen, alleen als ze echt bestaan (bedrijf.json → profielen). Dezelfde lijst voedt sameAs in de structuurdata.
PROFIELLINKS = "".join(
    f'\n      <a href="{html.escape(u, quote=True)}" rel="me noopener" target="_blank">{_profiellabel(u)}</a>'
    for u in BEDRIJF.get("profielen", []) if _profiellabel(u))

VOET = f"""<footer class="n-voet">
  <div class="n-wrap">
    <div class="n-voetboven">
      <div class="n-voetmerk">
        <a class="n-merk" href="/" aria-label="Complete AI">{MERK_SVG}<b>Complete<span> AI</span></b></a>
        <p class="n-over-ons">Automatisering van administratie en klantcontact, een AI-telefonist en websites voor bedrijven in Nederland en Vlaanderen. Eén vast aanspreekpunt.</p>
      </div>
      <ul class="n-voetcontact">
        <li><a href="mailto:{MAIL}">{MAIL}</a></li>
        <li><a href="tel:{TEL_LINK}">{TEL}</a></li>
        <li><a href="/#contact">Plan een kennismaking</a></li>
        <li><a href="klantenapp.html">Inloggen klantenapp</a></li>
      </ul>
    </div>
    <div class="n-voetraster">
      <div>
        <p class="n-voetkop">Oplossingen</p>
        <ul>
          <li><a href="oplossingen.html">Alle oplossingen</a></li>
          <li><a href="ai-telefonist.html">AI-telefonist</a></li>
          <li><a href="whatsapp-automatisering.html">WhatsApp-automatisering</a></li>
          <li><a href="automatisering.html">Automatisering</a></li>
          <li><a href="websites.html">Websites</a></li>
          <li><a href="pakketten.html">Pakket samenstellen</a></li>
        </ul>
      </div>
      <div>
        <p class="n-voetkop">Over Complete AI</p>
        <ul>
          <li><a href="werkwijze.html">Werkwijze</a></li>
          <li><a href="resultaten.html">Resultaten</a></li>
          <li><a href="scan.html">Tijdverlies-scan</a></li>
          <li><a href="voorbeeld.html">Voorbeeld op naam</a></li>
          <li><a href="over-ons.html">Over ons</a></li>
          <li><a href="kantoorbarometer.html">Kantoorbarometer</a></li>
          <li><a href="gidsen.html">Gidsen en tools</a></li>
          <li><a href="checklist-werkbon-factuur.html">Checklist werkbon naar factuur</a></li>
          <li><a href="partners.html">Voor partners</a></li>
          <li><a href="/#vragen">Veelgestelde vragen</a></li>
        </ul>
      </div>
      <div>
        <p class="n-voetkop">Kennis</p>
        <ul class="n-voetkennis">
          <li><a href="wat-kost-automatisering.html">Wat kost automatisering</a></li>
          <li><a href="offertes-automatiseren.html">Offertes automatiseren</a></li>
          <li><a href="facturen-automatisch-versturen.html">Facturen automatisch versturen</a></li>
          <li><a href="whatsapp-business-automatisch-antwoorden.html">WhatsApp Business: automatisch antwoorden</a></li>
          <li><a href="wat-is-workflow-automatisering.html">Wat is workflow-automatisering</a></li>
          <li><a href="bedrijfsprocessen-automatiseren-voorbeelden.html">Processen automatiseren</a></li>
          <li><a href="ai-voor-uw-bedrijf.html">AI voor uw bedrijf</a></li>
          <li><a href="ai-agent-voor-uw-bedrijf.html">AI-agent voor uw bedrijf</a></li>
          <li><a href="gemiste-oproepen-berekenen.html">Rekentool: gemiste oproepen</a></li>
          <li class="n-alleen-mobiel"><a href="gidsen.html">Alle artikelen en tools</a></li>
        </ul>
      </div>
      <div class="n-voetvak">
        <p class="n-voetkop">Voor vakbedrijven</p>
        <ul>
          <li><a href="ai-telefonist-installatiebedrijf.html">AI-telefonist voor installatiebedrijven</a></li>
          <li><a href="software-voor-installatiebedrijven.html">Software voor installatiebedrijven</a></li>
          <li><a href="acht-vragen-ai-telefonist-kiezen.html">Acht vragen: AI-telefonist kiezen</a></li>
          <li><a href="ai-telefonist-elektricien.html">AI-telefonist voor elektriciens</a></li>
          <li><a href="ai-telefonist-loodgieter.html">AI-telefonist voor loodgieters</a></li>
          <li><a href="ai-telefonist-airco-installateur.html">AI-telefonist voor airco-installateurs</a></li>
          <li><a href="ai-voor-bouw-en-installatie.html">AI voor bouw en installatie</a></li>
          <li><a href="ai-voor-garagebedrijven.html">AI voor garagebedrijven</a></li>
        </ul>
      </div>
    </div>
    <div class="n-slot">
      <span>&copy; <span id="jaar">2026</span> Complete AI</span>
      <span>{ADRES_REGEL}</span>
      <span>KvK {KVK}</span>
      <span>btw-id {BTW_ID}</span>
      <span>Nederland &amp; Vlaanderen</span>{PROFIELLINKS}
      <a href="privacy.html">Privacyverklaring</a>
      <a href="voorwaarden.html">Algemene voorwaarden</a>
      <a href="gegevens-verwijderen.html">Gegevens verwijderen</a>
    </div>
  </div>
</footer>"""

# Het formulier op voorbeeld.html post rechtstreeks naar het dashboard. Alleen die pagina mag dat (FORM_PORTAAL),
# alle andere pagina's houden de smalle regel.
FORM_PORTAAL = "https://portaal.complete-ai.nl"
CSP = ("default-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; "
       "script-src 'self'; form-action 'self' https://formsubmit.co; "
       "connect-src 'self' https://formsubmit.co https://complete-ai-production.up.railway.app; "
       "base-uri 'self'; object-src 'none'")


def pagina(bestand, titel, omschrijving, actief, inhoud, extra_js="", schema=None, og_titel=None, robots="index, follow", form_extra="", tunnel=False):
    csp = CSP.replace("form-action 'self' https://formsubmit.co;", "form-action 'self' https://formsubmit.co" + (" " + form_extra if form_extra else "") + ";")
    pad = "" if bestand == "index.html" else bestand
    url = f"{DOMEIN}/{pad}"
    sch = ""
    if schema:
        sch = '<script type="application/ld+json">\n' + json.dumps(schema, ensure_ascii=False, indent=1) + "\n</script>\n"
    js = f'<script src="scan.js?v={SCAN_V}" defer></script>\n' if extra_js == "scan" else ""
    if extra_js == "beoordeling":
        js = f'<script src="beoordeling.js?v={BEO_V}" defer></script>\n'
    if extra_js == "tunnel":
        js = f'<script src="tunnel.js?v={TUN_V}" defer></script>\n'
        js += f'<script src="funnelteller.js?v={FT_V}" defer></script>\n'
    if tunnel:
        # alleen de advertentiepagina en de bedankpagina mogen (na akkoord, zie meting.js) met Meta praten
        csp = (csp.replace("script-src 'self';", "script-src 'self' https://connect.facebook.net;")
                  .replace("img-src 'self' data:;", "img-src 'self' data: https://www.facebook.com;")
                  .replace("connect-src 'self'", "connect-src 'self' https://www.facebook.com https://connect.facebook.net"))
        js += (f'<link rel="stylesheet" href="meting.css?v={METING_CSS_V}">\n'
               f'<script src="meting.js?v={METING_V}" defer></script>\n')
    t = html.escape(titel, quote=True)
    o = html.escape(omschrijving, quote=True)
    ot = html.escape(og_titel or titel, quote=True)
    doc = f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{o}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0A1633">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="Complete AI">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{ot}">
<meta property="og:description" content="{o}">
<meta property="og:image" content="{DOMEIN}/og-complete-ai.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/favicon-180.png">
<link rel="manifest" href="/site.webmanifest">
{sch}<link rel="stylesheet" href="nieuw.css?v={CSS_V}">
<script src="nieuw.js?v={JS_V}" defer></script>
{js}</head>
<body>
{(TUNNELKOP_ZONDER if tunnel == "bedankt" else TUNNELKOP) if tunnel else kop(actief)}
<main id="inhoud">
{inhoud}
</main>
{TUNNELVOET if tunnel else VOET}
</body>
</html>
"""
    with open(os.path.join(HIER, bestand), "w", encoding="utf-8") as f:
        f.write(doc)
    print("  geschreven:", bestand)


# ── herbruikbare onderdelen ───────────────────────────────────────────────

def sectiekop(boven, h2, p=""):
    pp = f"<p>{p}</p>" if p else ""
    return f'<div class="n-kop"><span class="n-boven">{boven}</span><h2>{h2}</h2>{pp}</div>'


def kaart(icoon, titel, tekst, link=None, linktekst="Meer lezen", sectie_id=""):
    i = f' id="{sectie_id}"' if sectie_id else ""
    if link:
        # De linktekst staat in een eigen span: in een raster met n-rijen valt die op de telefoon weg en blijft alleen de pijl.
        return (f'<a class="n-kaart" href="{link}"{i}><span class="n-ico">{ic(icoon)}</span><h3>{titel}</h3><p>{tekst}</p>'
                f'<span class="n-meer"><span class="n-meer-tekst">{linktekst}</span>{ic("pijl")}</span></a>')
    return f'<div class="n-kaart"{i}><span class="n-ico">{ic(icoon)}</span><h3>{titel}</h3><p>{tekst}</p></div>'


def lijst(items):
    return '<ul class="n-lijst">' + "".join(f"<li>{ic('check')}<span>{x}</span></li>" for x in items) + "</ul>"


def oproep(titel="Eerst een gesprek, dan pas een plan", tekst=None, extra_knop=True):
    # 7-12-2026: eigen tekst. De vorige titel en zin stonden bijna woordelijk op de site van een concurrent.
    tekst = tekst or ("In één gesprek lopen wij samen uw werkweek door. "
                      "U hoort eerlijk welk werk wij kunnen overnemen, en wat u beter zelf blijft doen.")
    knop2 = ('<a class="n-knop n-knop-lijn" href="scan.html">Doe de gratis tijdverlies-scan</a>') if extra_knop else ""
    return f"""<section class="n-sec"><div class="n-wrap"><div class="n-oproep">
  <div class="n-streep"></div>
  <h2>{titel}</h2>
  <p>{tekst}</p>
  <div class="n-acties"><a class="n-knop n-knop-vol" href="/#contact">Plan een kennismaking</a>{knop2}</div>
</div></div></section>"""


# ── referenties (4-12-2026) ──────────────────────────────────────────────
# Eén bron voor alles wat de site over onze twee klanten zegt. Alleen wat gebouwd en gemeten is staat erin
# (kluis: Opleveren, Timmermans de eerste klant; Opleveren, Uiterst Groen de klant). Geen bedrag, geen
# percentage, geen aantal uren: gemeten cijfers volgen pas als het bedrijf ze zelf heeft ingevuld.
# Schrijfwijze van de namen zoals in hun eigen documenten (niet de KBO-schrijfwijze zonder spatie).
REFERENTIES = [
    {"id": "metaal", "naam": "Metaaltechniek Timmermans", "tag": "Metaalbedrijf · Vlaanderen",
     "logo": "logo-metaaltechniek-timmermans.webp", "logo_b": 335, "logo_h": 294, "logo_bg": "mono-donker",
     "project": "een klantenapp met vijftien onderdelen",
     "intro": "Maatwerk in staal, rvs en aluminium: constructiewerk, leidingwerk, machinebouw en trapleuningen. Het bedrijf werkt van schets naar offerte, akkoord, materiaal en levering.",
     "kort": ["Een klantenapp met vijftien onderdelen, gekozen na een uitgebreide intake.",
              "Offerte, factuur en calculatie in de eigen, vaste opmaak.",
              "De Belgische factuurregels worden vanzelf bewaakt."],
     "heeft": ["Een klantenapp met vijftien onderdelen, gekozen na een uitgebreide intake.",
               "Offerte, factuur en calculatie in de eigen, vaste opmaak van het bedrijf. Niemand kan die per ongeluk wijzigen.",
               "De Belgische factuurregels worden afgedwongen: officiële bedrijfsnaam, verplichte vermeldingen en een controle voordat een factuur wordt vastgelegd.",
               "De bestaande facturen zijn overgenomen, zodat de nummering gewoon doortelt.",
               "Een prijsboek dat uit de eigen facturen is opgebouwd, zodat nieuwe calculaties met eigen prijzen beginnen.",
               "Online tekenen: de klant van het bedrijf tekent een offerte met een link."],
     "verandert": ["Een gegeven wordt één keer ingevoerd en komt terug in offerte, factuur en dossier. Dat scheelt dubbel werk.",
                   "Niemand hoeft de Belgische factuurregels na te zoeken: de app controleert ze voordat een factuur wordt vastgelegd.",
                   "Offertes en facturen staan steeds in dezelfde opmaak klaar, zonder dat iemand ze opnieuw opmaakt."],
     "onder": "Eerste klant van Complete AI, sinds september 2026."},
    {"id": "installatie", "naam": "Uiterst Groen Energietechniek", "tag": "Installatiebedrijf · Nederland",
     "logo": "logo-uiterst-groen-energietechniek.webp", "logo_b": 752, "logo_h": 270, "logo_bg": "mono-licht",
     "project": "een klantenapp met dertien onderdelen en een klantportaal",
     "intro": "Levert en plaatst zonnepanelen, thuisbatterijen, warmtepompen, airco en laadpalen bij particulieren. De klantenapp is ingericht met de eigen kleuren en het eigen logo.",
     "kort": ["Een klantenapp met dertien onderdelen, van klantenbestand tot facturatie.",
              "Offertes met vaste bijlagen en betaalschema, online te tekenen door de klant.",
              "Een klantportaal waarin de klanten van het bedrijf hun eigen dossier zien."],
     "heeft": ["Een klantenapp met dertien onderdelen, van klantenbestand tot facturatie.",
               "Het klantenbestand is uit de oude boekhouding overgezet, zodat niemand opnieuw begint.",
               "Een prijsboek opgebouwd uit de oude offertes en facturen, zodat nieuwe calculaties met eigen prijzen starten.",
               "Offertes met vaste bijlagen en betaalschema, en online tekenen door de klant.",
               "Na het tekenen kiest de klant zelf een vrij moment voor de schouw.",
               "Mail, agenda (Google en Outlook) en WhatsApp-berichten in dezelfde app.",
               "Een klantportaal waarin de klanten van het bedrijf hun eigen dossier zien.",
               "Een AI-telefonist en een WhatsApp-assistent met vaste antwoorden, alleen op basis van wat het bedrijf zelf aanleverde."],
     "verandert": ["Van offerte naar getekend, afspraak en factuur loopt het langs één plek, zonder opnieuw overtypen.",
                   "Mail, agenda en WhatsApp staan bij elkaar, dus niemand hoeft te zoeken voordat een klus begint.",
                   "Betaalherinneringen staan op de juiste dag klaar."],
     "onder": "Klant sinds oktober 2026. De ingebruikname gebeurt in fasen, samen met de eigenaar."},
]
REF_NAMEN = " en ".join(r["naam"] for r in REFERENTIES)


def logobox(r, alt=True):
    """Het eigen logo van de klant op een vlak dat bij dat logo past (wit voor Uiterst Groen, zwart voor Timmermans),
    zodat het logo niet verandert en toch op de donkere pagina leesbaar blijft. Bestanden: logo-<naam>.webp in de
    sitemap-map, uit het eigen logo van de klant (bijgesneden op de inhoud, niet aangepast)."""
    a = f"Logo van {r['naam']}" if alt else ""
    return (f'<span class="n-logo n-logo-{r["logo_bg"]}"><img src="{r["logo"]}" width="{r["logo_b"]}" height="{r["logo_h"]}" '
            f'alt="{a}"></span>')


def referentiekaart(r, volledig=True, link=False):
    """Eén klant als kaart. volledig=True: wat zij hebben en wat het verandert (resultaten.html).
    volledig=False: drie punten en een link (startpagina)."""
    lijstje = lambda xs: "<ul>" + "".join(f"<li>{ic('check')}<span>{x}</span></li>" for x in xs) + "</ul>"
    if volledig:
        return (f'<div class="n-kaart n-case" id="{r["id"]}">{logobox(r)}<span class="n-tag">{r["tag"]}</span><h3>{r["naam"]}</h3><p>{r["intro"]}</p>'
                f'<p class="n-kleinkop">Wat zij al hebben</p>{lijstje(r["heeft"])}'
                f'<p class="n-kleinkop">Wat het in hun werk verandert</p>{lijstje(r["verandert"])}'
                f'<p class="n-let">{r["onder"]}</p></div>')
    meer = f'<a class="n-meer" href="resultaten.html#{r["id"]}">Bekijk wat er voor hen is ingericht{ic("pijl")}</a>' if link else ""
    return (f'<div class="n-kaart n-case">{logobox(r)}<span class="n-tag">{r["tag"]}</span><h3>{r["naam"]}</h3>{lijstje(r["kort"])}{meer}</div>')


def referentieband(kop="Enkele van onze klanten", klikbaar=True):
    """Smalle band met twee van onze klanten en hun grootste project, op de startpagina onder de hero en voor de oproep op de hoofdpagina's.
    8-12-2026 (Glenn): het mag er niet uitzien alsof dit onze enige klanten zijn, daarom "Enkele van onze klanten" en een project erbij.
    klikbaar=False (17-12-2026, alleen de tunnelpagina): dezelfde kaarten zonder link, en zonder de tekstlink eronder, zodat
    de bezoeker van een advertentie de pagina niet kan verlaten. Op alle andere pagina's blijft de band klikbaar."""
    if klikbaar:
        tegels = "".join(
            f'<a class="n-ref" href="resultaten.html#{r["id"]}">{logobox(r, alt=False)}<span class="n-ref-naam">{r["naam"]}</span><span class="n-ref-soort">{r["tag"]}</span><span class="n-ref-project"><b>Project:</b> {r["project"]}</span></a>'
            for r in REFERENTIES)
        meer = f"""
  <p class="n-ref-link"><a href="resultaten.html#referenties">Lees wat er voor hen is ingericht{ic('pijl')}</a></p>"""
    else:
        tegels = "".join(
            f'<div class="n-ref n-ref-vast">{logobox(r, alt=False)}<span class="n-ref-naam">{r["naam"]}</span><span class="n-ref-soort">{r["tag"]}</span><span class="n-ref-project"><b>Project:</b> {r["project"]}</span></div>'
            for r in REFERENTIES)
        meer = ""
    return f"""<section class="n-sec n-ref-sec" aria-label="Referenties"><div class="n-wrap">
  <p class="n-ref-kop">{kop}</p>
  <div class="n-ref-rij">{tegels}</div>{meer}
</div></section>"""


def paginakop(boven, h1, lead, acties=""):
    return f"""<section class="n-pagina"><div class="n-wrap">
  <span class="n-boven">{boven}</span>
  <h1>{h1}</h1>
  <p class="n-lead">{lead}</p>
  {acties}
</div></section>"""


def mock(titel, onder, badge, binnen, noot=""):
    n = f'<p class="n-voetnoot">{noot}</p>' if noot else ""
    return (f'<div class="n-mock"><div class="n-mock-kop"><div><b>{titel}</b><small>{onder}</small></div>'
            f'<span class="n-badge">{badge}</span></div>{binnen}{n}</div>')


def regels(rijen, totaal=None):
    x = "".join(f"<li><span>{a}</span><span>{b}</span></li>" for a, b in rijen)
    if totaal:
        x += f'<li class="n-totaal"><span>{totaal[0]}</span><span>{totaal[1]}</span></li>'
    return f'<ul class="n-regels">{x}</ul>'


FORMULIER = f"""<form class="n-form" id="contactformulier" data-verzend data-onderwerp="Kennismaking aanvragen" novalidate>
  <input type="text" name="_honey" class="n-honing" tabindex="-1" autocomplete="off" aria-hidden="true">
  <div class="n-rij">
    <label>Naam<input type="text" name="naam" autocomplete="name" required></label>
    <label>Bedrijfsnaam<input type="text" name="bedrijf" autocomplete="organization" required></label>
  </div>
  <div class="n-rij">
    <label>Telefoonnummer<input type="tel" name="telefoon" autocomplete="tel" required></label>
    <label>E-mail (optioneel)<input type="email" name="email" autocomplete="email"></label>
  </div>
  <label>Waar loopt u tegenaan? (optioneel)
    <textarea name="bericht" placeholder="Bijvoorbeeld: offertes maken kost te veel avonden, of de telefoon gaat als niemand kan opnemen."></textarea>
  </label>
  <button class="n-knop n-knop-vol" type="submit">Plan een kennismaking</button>
  <p class="n-stand" role="status" hidden></p>
  <p class="n-of">Of doe eerst de <a href="scan.html">gratis tijdverlies-scan</a></p>
  <p class="n-klein">Uw gegevens gebruiken wij alleen om contact op te nemen. Nooit doorverkocht, en nooit voor nieuwsbrieven zonder uw uitdrukkelijke toestemming.</p>
</form>"""


def contactblok():
    return f"""<section class="n-sec" id="contact"><div class="n-wrap"><div class="n-contact">
  <div class="n-contact-tekst">
    <span class="n-boven">Contact</span>
    <h2>Vertel ons waar het werk blijft liggen</h2>
    <p>Vul het formulier in of bel zelf. U wordt binnen één werkdag teruggebeld. Samen kiezen wij dan een moment voor de kennismaking, online of bij u op de zaak.</p>
    <div class="n-gegevens">
      <a href="tel:{TEL_LINK}">{ic('tel')}{TEL}</a>
      <a href="mailto:{MAIL}">{ic('mail')}{MAIL}</a>
    </div>
  </div>
  <div class="n-formkaart">{FORMULIER}</div>
</div></div></section>"""


# 10-12-2026: de checklist is de "gids om te downloaden" uit de trechter van ProLink (advertentie die Glenn stuurde), nagebouwd voor installatiebedrijven.
# Wie hem wil, laat naam en e-mailadres achter. Toestemming voor mail is een apart, niet vooraf aangevinkt vakje (AVG en spamwet): zonder vinkje
# mailen wij niets na. De 12 punten staan hier op één plek en gaan ook de pdf in (gereedschap/maak-checklist-pdf.py).
CHECKLIST = [
    ("Voordat de monteur vertrekt", [
        "Klant, adres en contactpersoon staan al op de werkbon.",
        "De afgesproken werkzaamheden en het bedrag of uurtarief uit de offerte staan erbij.",
        "De monteur weet wie op locatie mag tekenen.",
    ]),
    ("Op de klus", [
        "Uren, materialen en voorrijden worden ter plekke ingevuld, niet 's avonds uit het hoofd.",
        "Meerwerk staat meteen op de bon en de klant tekent ervoor.",
        "Er zijn foto's van het opgeleverde werk.",
    ]),
    ("Bij gereedmelding", [
        "De klant tekent af, met naam en datum.",
        "De bon komt dezelfde dag op kantoor aan, volledig en leesbaar.",
        "De factuur wordt uit de bon gemaakt, zonder iets over te typen.",
    ]),
    ("Na het versturen", [
        "Btw-tarief en eventuele verlegging zijn gecontroleerd voordat de factuur wegging.",
        "Elke factuur heeft een vervaldatum en een herinnering die vanzelf klaarstaat.",
        "Eén keer per week staat er een lijst klaar met gereed maar nog niet gefactureerd werk en facturen over de vervaldatum.",
    ]),
]


def checklistpagina():
    blokken = "".join(
        f'<div class="n-kaart"><h3>{kop_}</h3><p>{punten[0]}</p><p class="n-klein">En nog {len(punten) - 1} punten in de checklist.</p></div>'
        for kop_, punten in CHECKLIST)
    formulier = """<form class="n-form" id="checklistformulier" data-verzend data-onderwerp="Checklist, alleen download" data-toestemming-onderwerp="Checklist met toestemming voor mail" data-succes="Dank u. Hier staat uw checklist: " data-download="checklist-werkbon-naar-factuur.pdf" novalidate>
  <input type="text" name="_honey" class="n-honing" tabindex="-1" autocomplete="off" aria-hidden="true">
  <input type="hidden" name="gevonden_via" value="">
  <div class="n-rij">
    <label>Naam<input type="text" name="naam" autocomplete="name" required></label>
    <label>Bedrijfsnaam<input type="text" name="bedrijf" autocomplete="organization" required></label>
  </div>
  <label>E-mail<input type="email" name="email" autocomplete="email" required></label>
  <label class="n-vinkje"><input type="checkbox" name="toestemming" value="ja"> <span>Ja, Complete AI mag mij af en toe mailen over werk uit handen nemen bij installatiebedrijven. Afmelden kan altijd.</span></label>
  <button class="n-knop n-knop-vol" type="submit">Download de checklist</button>
  <p class="n-stand" role="status" hidden></p>
  <p class="n-klein">Zonder vinkje sturen wij u niets na. Zie onze <a href="privacy.html">privacyverklaring</a>.</p>
</form>"""
    inhoud = (paginakop("Checklist voor installatiebedrijven", "Van werkbon naar betaalde factuur",
                        "Twaalf punten die u op één avond naloopt. U ziet waar tussen de klus en de betaling iets blijft liggen.")
              + f"""<section class="n-sec" id="checklist"><div class="n-wrap">
{sectiekop("Inhoud", "Vier momenten, twaalf punten", "Zet een kruisje bij wat bij u al goed gaat. Wat openblijft, is een goede plek om te beginnen.")}
<div class="n-raster n-twee">{blokken}</div>
<p class="n-midden" style="margin-top:2rem">Meer weten over een onderdeel? Lees over <a href="software-voor-installatiebedrijven.html">software voor installatiebedrijven</a>, <a href="offertes-automatiseren.html">offertes automatiseren</a> en <a href="facturen-automatisch-versturen.html">facturen automatisch versturen</a>.</p>
</div></section>
<section class="n-sec" id="download"><div class="n-wrap"><div class="n-contact">
  <div class="n-contact-tekst">
    <span class="n-boven">Download</span>
    <h2>Ontvang de checklist als pdf</h2>
    <p>Print hem uit en hang hem op de zaak, of loop hem samen met uw monteurs na. Liever meteen even bellen? Dat kan ook.</p>
    <div class="n-gegevens">
      <a href="tel:{TEL_LINK}">{ic('tel')}{TEL}</a>
      <a href="mailto:{MAIL}">{ic('mail')}{MAIL}</a>
    </div>
  </div>
  <div class="n-formkaart">{formulier}</div>
</div></div></section>""")
    pagina("checklist-werkbon-factuur.html", "Checklist werkbon naar factuur voor installateurs | Complete AI",
           "Gratis checklist met twaalf punten om van werkbon naar betaalde factuur te komen zonder overtypen. Voor installatiebedrijven in Nederland en Vlaanderen.",
           "", inhoud)


# 7-12-2026: de eerste vijf vragen en antwoorden zijn opnieuw geschreven. De vorige stonden bijna woordelijk op de site van een concurrent.
VRAGEN = [
    ("Kunnen wij ons boekhoudpakket en onze agenda gewoon houden?",
     "<p>Ja. Wij sluiten aan op de software die u al gebruikt. Heeft uw pakket een koppeling, dan gebruiken wij die. Heeft het die niet, dan doet de assistent het werk ervoor en erna.</p>"
     "<p>Werkt u liever in één omgeving voor alles? Dan kunt u overstappen op onze eigen klantenapp.</p>"),
    ("Hoeveel werk heeft u zelf aan de invoering?",
     "<p>Weinig. Het bouwen en inrichten doen wij. U beantwoordt een vragenlijst in uw eigen portaal en kijkt na wat wij opleveren. Wij leveren in delen op, zodat u snel iets in handen heeft.</p>"
     "<p>Een website is binnen één tot twee weken live, een automatisering binnen enkele werkdagen en de AI-telefonist binnen twee weken.</p>"),
    ("Wat levert het mij op aan tijd?",
     "<p>Dat weten wij pas als wij uw werk kennen. Daarom beloven wij vooraf niets.</p>"
     "<p>Bij de intake schrijft u zelf op hoe vaak een taak voorkomt en hoe lang die duurt. Na dertig dagen stellen wij dezelfde vragen opnieuw en ziet u het verschil in uw eigen cijfers. Een eerste indruk krijgt u met de <a href=\"scan.html\">tijdverlies-scan</a>.</p>"),
    ("Moet mijn personeel handig zijn met computers?",
     "<p>Nee. Wie een mail kan lezen, kan ermee werken. Het scherm toont wat klaarstaat en vraagt of het klopt. Wij leggen het persoonlijk uit aan iedereen die ermee gaat werken.</p>"),
    ("Waar hangt de prijs van af?",
     "<p>Van de onderdelen die u kiest en van wat er gekoppeld moet worden. Een bedrag noemen wij pas als wij uw situatie kennen.</p>"
     "<p>Na de kennismaking ontvangt u een offerte met vaste bedragen. Ook de looptijd staat erin, zodat u vooraf weet waar u aan toe bent.</p>"),
    ("Wat als de AI-telefonist iets verkeerd doet?",
     "<p>U bepaalt vooraf wat hij zelfstandig afhandelt en wat altijd naar u wordt doorgeschakeld. Van elk gesprek is een transcript terug te lezen, en de eerste weken kijken wij mee en sturen wij bij.</p>"),
    ("Hoe is de gegevensbeveiliging geregeld, en hoe zit het met de AVG?",
     "<p>Uw gegevens blijven van u. Waar wij persoonsgegevens verwerken, bijvoorbeeld bij telefoongesprekken, leggen wij dat vóór de start vast in een verwerkersovereenkomst, zoals de AVG voorschrijft.</p>"),
]


def vragenblok(kop_tekst="Veelgestelde vragen", intro=""):
    items = "".join(
        f'<details class="n-vraag"><summary>{q}</summary><div class="n-antwoord">{a}</div></details>' for q, a in VRAGEN)
    return f"""<section class="n-sec" id="vragen"><div class="n-wrap">
{sectiekop("Vragen", kop_tekst, intro)}
<div class="n-vragen">{items}</div>
</div></section>"""


def faq_schema():
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a.replace("</p><p>", " "))}}
        for q, a in VRAGEN]}


PERSOON_ID = f"{DOMEIN}/over-ons.html#glenn-van-wijngaarden"

# Volledige beschrijving van de oprichter staat op over-ons.html; alle andere pagina's verwijzen met dezelfde @id.
PERSOON = {
    "@type": "Person", "@id": PERSOON_ID, "name": "Glenn van Wijngaarden", "jobTitle": "Oprichter",
    "url": f"{DOMEIN}/over-ons.html", "image": f"{DOMEIN}/glenn-van-wijngaarden-oprichter-complete-ai-880.jpg",
    "worksFor": {"@id": f"{DOMEIN}/#organisatie"}}

ORGANISATIE = {
    "@type": ["Organization", "ProfessionalService"], "@id": f"{DOMEIN}/#organisatie",
    "name": "Complete AI", "alternateName": ["CompleteAI", "Complete-AI"], "legalName": BEDRIJF["officiele_naam"], "url": f"{DOMEIN}/", "logo": f"{DOMEIN}/favicon-512.png",
    "image": f"{DOMEIN}/og-complete-ai.jpg", "email": MAIL, "telephone": TEL_LINK,
    "identifier": {"@type": "PropertyValue", "propertyID": "KvK", "value": KVK},
    "vatID": BTW_ID,
    "foundingDate": BEDRIJF["ingeschreven_sinds"],
    "address": {"@type": "PostalAddress", "streetAddress": f'{_A["straat"]} {_A["huisnummer"]}', "postalCode": _A["postcode"],
                "addressLocality": _A["plaats"], "addressCountry": _A["land"]},
    "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "email": MAIL, "telephone": TEL_LINK,
                     "areaServed": ["NL", "BE"], "availableLanguage": "nl"},
    "founder": {"@id": PERSOON_ID},
    "areaServed": [{"@type": "Country", "name": "Nederland"}, {"@type": "Country", "name": "België"}],
    "description": "Automatisering van administratie en klantcontact, een AI-telefonist en websites voor bedrijven in Nederland en Vlaanderen."}
if BEDRIJF.get("profielen"):
    ORGANISATIE["sameAs"] = BEDRIJF["profielen"]


# ═════════════════════════ STARTPAGINA ═════════════════════════

def tekstlink(href, tekst):
    """Kleine link met pijl onder een rij knoppen (7-12-2026). Op de telefoon is het tikvlak minstens 44 px hoog."""
    return f'<p class="n-tekstlink"><a href="{href}">{tekst}{ic("pijl")}</a></p>'


# 10-12-2026 (Glenn: "meer afbeeldingen, meer van ons werk"): echte schermen uit de demostand van de klantenapp, met verzonnen
# gegevens. De bestanden staan in werk/. Vervangt de nagemaakte schermpjes bovenaan.
def scherm(naam, alt, eager=False):
    """Eén laptopscherm in een venster (werk/app-<naam>-800/1600.webp)."""
    laad = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<div class="n-venster"><span class="n-venster-kop" aria-hidden="true"><i></i><i></i><i></i></span>'
            f'<img src="werk/app-{naam}-1600.webp" srcset="werk/app-{naam}-800.webp 800w, werk/app-{naam}-1600.webp 1600w" '
            f'sizes="(max-width:700px) 92vw, (max-width:1200px) 90vw, 1080px" width="1600" height="1000" alt="{alt}" {laad}></div>')


def telefoon(naam, alt, maat="(max-width:700px) 44vw, 270px"):
    """Eén telefoonscherm in een toestel (werk/telefoon-<naam>-360/640.webp)."""
    return (f'<div class="n-toestel"><img src="werk/telefoon-{naam}-640.webp" srcset="werk/telefoon-{naam}-360.webp 360w, werk/telefoon-{naam}-640.webp 640w" '
            f'sizes="{maat}" width="640" height="1247" alt="{alt}" loading="lazy"></div>')


def bij(beeld, titel, tekst, klasse=""):
    return f'<figure class="n-werk {klasse}">{beeld}<figcaption><b>{titel}</b><span>{tekst}</span></figcaption></figure>'


def ons_werk():
    breed = "".join([
        bij(scherm("agenda", "Agenda van de klantenapp met de afspraken van het hele team in één week"),
            "De agenda van het hele team", "Wie waar is, per dag en per monteur.", "n-werk-breed"),
        bij(scherm("calculatie", "Calculatiescherm van de klantenapp met materiaal, uren en adviesprijs per klus"),
            "Calculatie met uw eigen prijzen", "Materiaal en uren worden een adviesprijs, met één druk een offerte.", "n-werk-breed")])
    smal = "".join([
        bij(telefoon("offertes", "Offerteoverzicht van de klantenapp op een telefoon"),
            "Offertes", "Wat uitstaat en wat akkoord is."),
        bij(telefoon("vandaag", "Startscherm van de klantenapp op een telefoon met wat er vandaag klaarstaat"),
            "Vandaag", "Wat klaarstaat om te versturen."),
        bij(telefoon("werkbon", "Werkbon op een telefoon met klant, adres, materiaal en totaalbedrag"),
            "De werkbon", "Klant, werk en materiaal bij de hand.")])
    return f"""<section class="n-sec" id="ons-werk"><div class="n-wrap">
{sectiekop("Ons werk", "Dit is de app die wij bouwen", "Echte schermen uit de klantenapp. De namen en bedragen erin zijn verzonnen.")}
<div class="n-werk-rij n-werk-twee">{breed}</div>
<div class="n-werk-rij n-werk-drie">{smal}</div>
<div class="n-acties n-midden"><a class="n-knop n-knop-lijn" href="voorbeeld.html">Bekijk de app op naam van uw bedrijf</a></div>
</div></section>"""


# 14-12-2026 (Glenn: "er mogen wel wat foto's toegevoegd worden, zonder echte data"): drie vrije foto's van Unsplash, als
# bijvoeging en niet als achtergrond. Het zijn geen klanten van ons; de onderschriften beloven dat ook niet. Herkomst staat in de kluis.
VAKFOTOS = [
    ("installatie", "Monteur met een gele helm werkt aan elektra aan een muur", "Installatie",
     "Planning en werkbonnen, ook op de telefoon van de monteur."),
    ("bouw", "Vakman met werkhandschoenen meet hout op een dak", "Bouw",
     "Calculatie en offertes met uw eigen prijzen."),
    ("metaal", "Lasser met een lashelm aan het werk in een werkplaats", "Metaal",
     "Van offerte naar werkbon en factuur, zonder overtypen."),
]


def vakfotos():
    kaarten = "".join(
        f'<figure class="n-vak"><img src="werk/vak-{naam}-800.webp" srcset="werk/vak-{naam}-480.webp 480w, werk/vak-{naam}-800.webp 800w" '
        f'sizes="(max-width:700px) 92vw, 380px" width="800" height="600" alt="{alt}" loading="lazy">'
        f'<figcaption><b>{titel}</b><span>{tekst}</span></figcaption></figure>'
        for naam, alt, titel, tekst in VAKFOTOS)
    return f"""<section class="n-sec" id="voor-wie"><div class="n-wrap">
{sectiekop("Voor wie", "Voor installatie, bouw en metaal", "Overdag op de klus, en het kantoorwerk staat intussen klaar.")}
<div class="n-vakken">{kaarten}</div>
</div></section>"""


def startpagina():
    hero = f"""<section class="n-hero n-hero-midden"><div class="n-wrap">
  <div class="n-hero-tekst">
    <span class="n-boven">Voor installatie-, bouw- en metaalbedrijven</span>
    <h1>Laat het terugkerende kantoorwerk <span class="n-glans">zichzelf doen</span></h1>
    <p class="n-lead">Complete AI bouwt automatisering voor bedrijven: assistenten die offertes klaarzetten, de administratie bijwerken en de telefoon en WhatsApp opvangen. U bepaalt zelf hoeveel u nakijkt. Wij zorgen dat het draait.</p>
    <div class="n-acties">
      <a class="n-knop n-knop-vol" href="#contact">Plan een kennismaking</a>
      <a class="n-knop n-knop-lijn" href="scan.html">Doe de gratis tijdverlies-scan</a>
    </div>
    {tekstlink("voorbeeld.html", "Of bekijk eerst de app op naam van uw bedrijf")}
  </div>
  <figure class="n-podium">
    {scherm("vandaag", "Startscherm van de klantenapp op een laptop met de herinneringen en offerteopvolgingen van vandaag", eager=True)}
    {telefoon("monteur", "Werkbonnen van de monteur op een telefoon", "(max-width:700px) 68vw, 250px")}
    <figcaption>Onze klantenapp, hier met verzonnen gegevens.</figcaption>
  </figure>
</div></section>"""

    verlies = [
        ("doc", "Offertes overtypen", "Een aanvraag komt binnen. Daarna rekent en typt iemand uren en materiaal over, terwijl de klant wacht."),
        ("zoek", "Zoeken naar informatie", "Mails, appjes en notities staan op verschillende plekken. Eerst zoeken, dan pas beginnen."),
        ("waarsch", "Fouten en herstelwerk", "Materiaal vergeten, een verkeerd bedrag of een afspraak die niet is doorgegeven. De monteur moet terug."),
        ("tel", "Gemiste oproepen", "Wie op een dak of onder een ketel staat, neemt niet op. De klant belt de volgende."),
        ("factuur", "Facturen die blijven liggen", "Een werkbon wordt pas dagen later een factuur en een betaalherinnering wordt vergeten."),
        ("maan", "Avondwerk", "Wat overdag blijft liggen, doet de eigenaar 's avonds of in het weekend."),
    ]
    probleem = f"""<section class="n-sec n-verlies" id="probleem"><div class="n-wrap">
{sectiekop("Het probleem", "Het vakwerk loopt. Het kantoorwerk blijft liggen.",
 "Een aanvraag overtypen, een prijs narekenen, een klant terugbellen. Elk klusje is klein. Samen kosten ze elke week uren die u nergens kunt factureren.")}
<div class="n-raster n-drie">{"".join(kaart(i, t, x) for i, t, x in verlies)}</div>
</div></section>"""

    over = f"""<section class="n-sec" id="over-ons"><div class="n-wrap"><div class="n-over">
  <div class="n-over-beeld"><img src="glenn-van-wijngaarden-oprichter-complete-ai-880.jpg" srcset="glenn-van-wijngaarden-oprichter-complete-ai-440.webp 440w, glenn-van-wijngaarden-oprichter-complete-ai-880.webp 880w" sizes="(max-width:900px) 240px, 380px" width="880" height="1322" alt="Glenn van Wijngaarden, oprichter van Complete AI" loading="lazy"></div>
  <div class="n-over-tekst">
    <span class="n-boven">Over Complete AI</span>
    <h2>Wij nemen het terugkerende werk over. U houdt de controle.</h2>
    <p>Onze assistenten zijn programma's met één vaste taak, zoals een aanvraag uitlezen of een factuur opstellen. Ze draaien mee in de software die u al gebruikt, ook 's avonds en in het weekend. U bepaalt zelf hoeveel u nakijkt voordat iets de deur uitgaat.</p>
    <p>Wij beginnen bij werk dat elke week terugkomt, een vaste volgorde heeft en een uitkomst geeft die u kunt nakijken. De klantenapp die wij daarvoor bouwen is in gebruik bij {REF_NAMEN}.</p>
    <p class="n-handtekening">Glenn van Wijngaarden<span>Oprichter van Complete AI</span></p>
    <div class="n-acties"><a class="n-knop n-knop-lijn" href="over-ons.html">Lees meer over ons</a></div>
  </div>
</div></div></section>"""

    # 7-12-2026: titels, teksten, de twee regels eronder en de voorbeelden zijn opnieuw geschreven. De vorige stonden bijna woordelijk
    # op de site van een concurrent. De ankers #offertes, #materiaal en #dossier blijven, andere pagina's linken ernaar.
    flag_a = f"""<div class="n-oplossing" id="offertes">
  <div class="n-oplossing-tekst">
    <span class="n-nr">01 · Offertes</span>
    <h3>De offerte staat klaar voordat de klant terugbelt</h3>
    <p class="n-t">Een aanvraag uit de mail of het webformulier wordt meteen een concept. Uren en materiaal komen uit uw eigen prijsboek. U past aan wat nodig is en verstuurt.</p>
    <div class="n-nunu">
      <div><small>Zo gaat het nu</small><p>De klant wacht dagen op een prijs en vraagt intussen elders</p></div>
      <div class="n-met"><small>Zo gaat het straks</small><p>Een offerte in uw eigen opmaak, klaar om na te kijken</p></div>
    </div>
  </div>
  <div class="n-oplossing-beeld">{mock("Offerte in concept", "Airco in twee slaapkamers · uit het webformulier", "Wacht op u",
      regels([("Binnenunit", "2 stuks"), ("Buitenunit met muursteun", "1 stuk"), ("Leidingtracé en boorwerk", "5 uur")], ("Prijzen", "uit uw prijsboek")),
      "Voorbeeld met verzonnen gegevens.")}</div>
</div>"""
    flag_b = f"""<div class="n-oplossing n-om" id="materiaal">
  <div class="n-oplossing-tekst">
    <span class="n-nr">02 · Materiaal</span>
    <h3>Geen tweede rit naar de groothandel</h3>
    <p class="n-t">Elke regel uit de goedgekeurde offerte komt op een bestellijst, gesorteerd per leverancier. Na uw akkoord gaat de bestelling per mail de deur uit.</p>
    <div class="n-nunu">
      <div><small>Zo gaat het nu</small><p>Halverwege de klus blijkt er een onderdeel te ontbreken</p></div>
      <div class="n-met"><small>Zo gaat het straks</small><p>De bestellijst volgt de offerte, regel voor regel</p></div>
    </div>
  </div>
  <div class="n-oplossing-beeld">{mock("Bestellijst", "Airco in twee slaapkamers · per leverancier", "Ter goedkeuring",
      regels([("Groothandel A · koelleiding", "12 m"), ("Groothandel A · muursteun", "1x"), ("Groothandel B · condensafvoer", "6 m"), ("Groothandel B · kabelgoot", "4x")]),
      "Voorbeeld met verzonnen gegevens.")}</div>
</div>"""
    flag_c = f"""<div class="n-oplossing" id="dossier">
  <div class="n-oplossing-tekst">
    <span class="n-nr">03 · Klantdossier</span>
    <h3>Wie de telefoon opneemt, kent het hele verhaal</h3>
    <p class="n-t">Mail, WhatsApp, telefoonnotities en werkbonnen staan per klant onder elkaar op één tijdlijn. Iedereen in het team leest hetzelfde, ook als de eigenaar op een klus staat.</p>
    <div class="n-nunu">
      <div><small>Zo gaat het nu</small><p>Het antwoord zit in de mailbox of telefoon van één collega</p></div>
      <div class="n-met"><small>Zo gaat het straks</small><p>Het hele team leest dezelfde tijdlijn</p></div>
    </div>
  </div>
  <div class="n-oplossing-beeld">{mock("Tijdlijn van een voorbeeldklant", "De afgelopen week", "Voor het team",
      regels([("Webformulier: vraag naar een warmtepomp", "ma"), ("Offerte getekend", "di"), ("WhatsApp: vraag over de levertijd", "do"), ("Werkbon afgerond", "vr")]),
      "Voorbeeld met verzonnen gegevens.")}</div>
</div>"""

    meer = [
        ("tel", "AI-telefonist", "Neemt op wanneer u dat niet kunt, legt de aanvraag vast en plant een afspraak in.", "ai-telefonist.html", "Over de AI-telefonist"),
        ("chat", "WhatsApp-assistent", "Beantwoordt de vragen die steeds terugkomen, houdt berichten bij en zet door naar u.", "whatsapp-automatisering.html", "Over WhatsApp"),
        ("factuur", "Facturen en herinneringen", "Van werkbon naar factuur met controle op de wettelijke regels. Herinneringen staan op de juiste dag klaar.", "facturen-automatisch-versturen.html", "Over facturatie"),
        ("portaal", "Klantportaal", "Uw klanten loggen in en zien hun eigen offerte, afspraak en dossier.", "oplossingen.html#overzicht", "Over het klantportaal"),
        ("agenda", "Agenda en afspraken", "Na het tekenen kiest de klant zelf een vrij moment uit uw agenda, in Outlook of Google.", "oplossingen.html#planning", "Over planning"),
        ("web", "Website op maat", "Een website die past bij uw bedrijf, live binnen één tot twee weken.", "websites.html", "Over websites"),
    ]
    oplossingen = f"""<section class="n-sec" id="oplossingen"><div class="n-wrap">
{sectiekop("Oplossingen", "Wat wij voor u klaarzetten", "Drie taken die in bijna elk vakbedrijf terugkomen. U kiest één onderdeel of alles samen, en begint waar u de meeste uren kwijt bent.")}
{flag_a}{flag_b}{flag_c}
<div class="n-tussen"></div>
{sectiekop("Meer oplossingen", "Wat wij nog meer voor u regelen")}
<div class="n-raster n-drie n-rijen">{"".join(kaart(i, t, x, l, lt) for i, t, x, l, lt in meer)}</div>
<p class="n-linkzin">Werkt u in de installatietechniek? Lees over <a href="software-voor-installatiebedrijven.html">software voor installatiebedrijven</a>, de <a href="ai-telefonist-installatiebedrijf.html">AI-telefonist voor installateurs</a>, <a href="offertes-automatiseren.html">offertes automatiseren</a> en <a href="automatisering.html">automatisering</a>.</p>
<div class="n-acties n-midden"><a class="n-knop n-knop-lijn" href="oplossingen.html">Bekijk alle oplossingen</a></div>
{tekstlink("voorbeeld.html", "Bekijk de app op naam van uw bedrijf")}
</div></section>"""

    stappen = [
        ("01", "Kennismaking en intake", "Wij lopen uw werkdag door en meten wat tijd kost. Alleen uw eigen getallen, geen aannames van ons."),
        ("02", "Inrichten met uw eigen gegevens", "Uw prijzen, klanten en oude offertes gaan erin. U vult een vragenlijst in uw eigen portaal in."),
        ("03", "Proefdraaien op uw oude aanvragen", "Wij testen eerst op uw eigen oude aanvragen. U ziet per regel wat wij anders rekenen dan u. Alleen wat klopt gaat live."),
        ("04", "Live en meekijken", "Wij begeleiden de start, kijken de eerste weken mee en sturen bij. Na dertig dagen meten wij opnieuw."),
    ]
    werkwijze = f"""<section class="n-sec" id="werkwijze"><div class="n-wrap">
{sectiekop("Werkwijze", "In vier stappen van gesprek naar een werkende app", "Na elke stap ziet u wat er staat. U beslist zelf of wij doorgaan.")}
<div class="n-raster n-vier">{"".join(f'<div class="n-kaart"><span class="n-nr">{n}</span><h3>{t}</h3><p>{x}</p></div>' for n, t, x in stappen)}</div>
<div class="n-acties n-midden"><a class="n-knop n-knop-lijn" href="werkwijze.html">Bekijk de volledige werkwijze</a></div>
</div></section>"""

    # 10-12-2026: vier afspraken als redactioneel blok (zoals dure bureausites). Alleen beloftes die al elders op de site staan.
    afspraken_lijst = [
        ("I", "Uw software blijft", "Wij sluiten aan op de programma's die u al gebruikt, zoals uw boekhouding en agenda."),
        ("II", "Eén vast aanspreekpunt", "U belt of mailt dezelfde persoon. Binnen één werkdag hoort u van ons."),
        ("III", "U beslist per stap", "Na elke stap ziet u wat er staat. U beslist zelf of wij doorgaan."),
        ("IV", "Uw gegevens blijven van u", "Waar wij persoonsgegevens verwerken, leggen wij dat vóór de start vast in een verwerkersovereenkomst."),
    ]
    afspraken = f"""<section class="n-sec" id="afspraken"><div class="n-wrap">
{sectiekop("Onze afspraken", "Waar u op kunt rekenen")}
<div class="n-raster n-vier">{"".join(f'<div class="n-kaart"><span class="n-nr">{n}</span><h3>{t}</h3><p>{x}</p></div>' for n, t, x in afspraken_lijst)}</div>
</div></section>"""

    # 7-12-2026: de sectie "Het verschil" (zonder verandering / met Complete AI) is van de startpagina gehaald. Zij herhaalde het probleem
    # en de lijsten stonden bijna woordelijk op de site van een concurrent. Er linkt geen pagina naar het oude anker #resultaat.

    cases = f"""<section class="n-sec" id="resultaten"><div class="n-wrap">
{sectiekop("Referenties", "Hier werken ondernemers al mee", "Metaaltechniek Timmermans en Uiterst Groen Energietechniek gaan u voor. Beide ondernemers zijn tevreden. Wat vroeger handwerk op kantoor was, loopt nu via de app, en dat scheelt hen tijd.")}
<div class="n-raster n-twee">{"".join(referentiekaart(r, volledig=False, link=True) for r in REFERENTIES)}</div>
</div></section>"""

    scan = f"""<section class="n-sec n-sec-kort"><div class="n-wrap"><div class="n-oproep n-scanpaneel">
  <span class="n-boven">Gratis tijdverlies-scan</span>
  <h2>Hoeveel uur kost het kantoorwerk u per week?</h2>
  <p>Acht korte vragen. U ziet direct waar de tijd blijft, wat uw grootste tijdvreter is en wat u er het eerst aan doet.</p>
  <div class="n-acties"><a class="n-knop n-knop-vol" href="scan.html">Doe de gratis tijdverlies-scan</a></div>
  <p class="n-klein" style="margin-top:14px">Ongeveer twee minuten. Uw antwoorden blijven op uw eigen apparaat.</p>
</div></div></section>"""

    # 7-12-2026: één weg naar beneden. Referenties, de scan, de vragen en als laatste het contactblok. De losse slotoproep vervalt hier,
    # want het contactblok is het slot van de startpagina. Op de andere pagina's blijft de oproep staan.
    # 19-12-2026 (Glenn): eerst beelden van de app zelf, pas daaronder de foto's van het vak.
    inhoud = (hero + ons_werk() + referentieband() + vakfotos() + probleem + over + oplossingen + werkwijze + afspraken + cases + scan
              + vragenblok("Antwoord op de vragen die u nu heeft") + contactblok())
    schema = {"@context": "https://schema.org", "@graph": [
        ORGANISATIE,
        PERSOON,
        {"@type": "WebSite", "@id": f"{DOMEIN}/#website", "url": f"{DOMEIN}/", "name": "Complete AI", "alternateName": ["CompleteAI", "Complete-AI", "complete-ai.nl"], "inLanguage": "nl-NL", "publisher": {"@id": f"{DOMEIN}/#organisatie"}},
        faq_schema()]}
    # 7-12-2026 (Glenn: "zorg ervoor dat wij ook zo goed geplaatst worden als je de naam opzoekt"): de merknaam vooraan, zoals Google hem bij
    # "complete ai" toch al omzette, en zoals AI-FIRST het doet. De pagina zelf blijft over automatisering en de AI-telefonist gaan.
    pagina("index.html", "Complete AI | Automatisering en AI-telefonist voor vakbedrijven",
           "Automatisering voor vakbedrijven: offertes die klaarstaan, administratie die zichzelf bijwerkt en een AI-telefonist die opneemt. Doe de gratis tijdverlies-scan.",
           "", inhoud, schema=schema)


# ═════════════════════════ OPLOSSINGEN ═════════════════════════

def oplossingenpagina():
    groepen = [
        ("offertes", "Aanvragen en offertes", "Van de eerste aanvraag tot een getekende offerte.", [
            ("zoek", "Aanvragen vastgelegd", "Een aanvraag per mail, formulier of telefoon wordt direct een lead met alle gegevens. Er valt niets tussendoor."),
            ("doc", "Calculatie met uw eigen prijzen", "Uw prijzen en oude offertes vormen een prijsboek. Daarmee rekent de assistent materiaal en uren door, zoals u dat zelf zou doen."),
            ("pijl", "Offertes die zichzelf opvolgen", "De offerte gaat met één klik de deur uit, met uw bijlagen en betaalschema. De klant tekent online en de opvolging staat op de juiste dag klaar.")]),
        ("planning", "Planning en uitvoering", "Wat er moet gebeuren, wie waar is en wat er klaarligt.", [
            ("agenda", "Klusplanning en agenda", "Eén overzicht van klussen en afspraken, gekoppeld aan Google Agenda of Outlook."),
            ("kist", "Materiaal klaargezet", "Uit de offerte of werkbon komt een materiaallijst per leverancier. U keurt goed, daarna gaat de bestelling als mail weg."),
            ("klok", "De klant kiest zelf een moment", "Na het tekenen krijgt de klant een paar vrije momenten uit uw agenda en kiest er zelf één. De afspraak staat vanzelf in uw agenda.")]),
        ("klantcontact", "Klantcontact", "Elke vraag van een klant, op elk kanaal, beantwoord door u.", [
            ("mail", "E-mailassistent", "Mails worden gesorteerd en voor de vragen die steeds terugkomen staat een conceptantwoord klaar. U leest mee en verstuurt."),
            ("chat", "WhatsApp-assistent", "Beantwoordt veelgestelde vragen met uw eigen antwoorden en zet door naar u als het ertoe doet."),
            ("tel", "AI-telefonist", "Neemt op wanneer u dat niet kunt, legt de aanvraag vast en plant een afspraak in. Elk gesprek is terug te lezen.")]),
        ("administratie", "Geld en administratie", "Werkbonnen, facturen en betalingen zonder overtikken.", [
            ("factuur", "Facturen die de wet aankunnen", "Van werkbon naar factuur, met controle op btw, verplichte teksten en de regels van Nederland en België."),
            ("klok", "Betaalherinneringen", "Open facturen krijgen op de juiste dag een herinnering klaargezet, in een toon die bij de klant past."),
            ("koppel", "Koppeling met uw boekhouding", "Uw klanten, facturen en prijzen komen uit de bestaande boekhouding in plaats van opnieuw ingevoerd te worden.")]),
        ("overzicht", "Overzicht en online", "Eén plek voor het team, een open deur voor uw klanten.", [
            ("tijdlijn", "Alles per klant op één tijdlijn", "Mail, telefoon, WhatsApp, notities en werkbonnen per klant. Niemand hoeft te zoeken of te bellen om te weten waar het staat."),
            ("portaal", "Klantportaal", "Uw klanten loggen in en zien hun eigen offerte, afspraak en dossier. Minder telefoontjes met de vraag hoe het ervoor staat."),
            ("web", "Website op maat", "Een website die past bij uw bedrijf en uw klanten, live binnen één tot twee weken.")]),
    ]
    links = {"AI-telefonist": "ai-telefonist.html", "WhatsApp-assistent": "whatsapp-automatisering.html", "Website op maat": "websites.html",
             "Facturen die de wet aankunnen": "facturen-automatisch-versturen.html", "Offertes die zichzelf opvolgen": "offertes-automatiseren.html"}
    blokken = ""
    for nr, (sid, titel, intro, items) in enumerate(groepen):
        k = "".join(kaart(i, t, x, links.get(t), "Meer lezen") for i, t, x in items)
        blokken += f"""<section class="n-sec n-sec-kort" id="{sid}"><div class="n-wrap">
{sectiekop(titel, intro)}
<div class="n-raster n-drie">{k}</div>
</div></section>"""

    bijzonder = f"""<section class="n-sec"><div class="n-wrap">
{sectiekop("Zo bouwen wij het", "Wij vervangen uw systemen niet")}
<div class="n-raster n-drie">
{kaart("koppel", "Naast wat u al heeft", "Heeft uw boekhouding of agenda een koppeling, dan gebruiken wij die. Zo niet, dan doet de assistent het werk ervoor en erna.")}
{kaart("oog", "U bepaalt wat u nakijkt", "De assistent zet klaar. U kiest zelf wat u eerst wilt zien.")}
{kaart("slot", "Uw gegevens blijven van u", "Waar wij persoonsgegevens verwerken, leggen wij dat vóór de start vast in een verwerkersovereenkomst.")}
</div>
</div></section>"""

    inhoud = (paginakop("Oplossingen", "Oplossingen voor het werk dat elke week terugkomt",
                        "Kies één onderdeel of laat ons het geheel overzien. Uw huidige software blijft in gebruik en u houdt de controle.",
                        '<div class="n-acties"><a class="n-knop n-knop-vol" href="/#contact">Plan een kennismaking</a><a class="n-knop n-knop-lijn" href="scan.html">Doe de gratis tijdverlies-scan</a></div>'
                        + tekstlink("voorbeeld.html", "Of bekijk eerst de app op naam van uw bedrijf"))
              + ons_werk() + vakfotos() + blokken + bijzonder + referentieband() + oproep("Waar begint u het liefst?",
              "Wij zoeken samen het onderdeel dat u de meeste uren kost en beginnen daar. Ook als u uiteindelijk maar één onderdeel afneemt."))
    pagina("oplossingen.html", "Oplossingen voor vakbedrijven | Complete AI",
           "Alle oplossingen van Complete AI: offertes, planning, klantcontact, administratie en een AI-telefonist. Uw huidige software blijft in gebruik.",
           "oplossingen.html", inhoud)


# ═════════════════════════ WERKWIJZE ═════════════════════════

def werkwijzepagina():
    fasen = [
        ("01", "Kennismaking", "Kort na uw aanvraag", "Wij luisteren, lopen uw werkdag door en zoeken waar de uren blijven.",
         ["Per videogesprek of bij u op locatie.", "U hoort eerlijk of automatiseren iets voor u is, ook als de conclusie is dat u niets bij ons hoeft af te nemen.", "Wij noemen geen bedragen en geen percentages voordat wij uw situatie kennen."]),
        ("02", "Voorstel en overeenkomst", "Na de kennismaking", "U krijgt een offerte met vaste bedragen en een overeenkomst die u online tekent.",
         ["Duidelijk wat wij bouwen, wat het kost en wat de looptijd is.", "De verwerking van persoonsgegevens leggen wij vast in een verwerkersovereenkomst.", "Pas na uw handtekening komen er echte klantgegevens in de app."]),
        ("03", "Intake en inrichten", "In de eerste dagen na het tekenen", "U krijgt een eigen portaal. Daar vult u een vragenlijst in en ziet u hoe ver wij zijn.",
         ["Wij richten de app in met uw logo, uw kleuren en uw eigen prijzen.", "Uw klanten en oude offertes en facturen gaan erin, zodat u niet opnieuw begint.", "Offertes en facturen krijgen de opmaak die u nu al gebruikt."]),
        ("04", "Proefdraaien en live", "In de eerste twee weken", "Wij testen eerst op uw eigen oude aanvragen. U ziet per regel wat wij anders rekenen dan u. Alleen wat klopt gaat live.",
         ["Wat het systeem niet kan, zeggen wij erbij. Dat is een uitkomst, geen mislukking.", "Wij leggen het uit aan iedereen die ermee werkt.", "Waar het kan, zetten wij de eerste winst samen met u live."]),
        ("05", "Meekijken en meten", "Na dertig dagen", "Wij kijken de eerste weken mee en sturen bij. Na dertig dagen meten wij opnieuw, met dezelfde getallen als bij de intake.",
         ["U ziet wat het opleverde, in uw eigen cijfers.", "Samen kiezen wij de volgende stap uit uw eigen lijst.", "Eén vast aanspreekpunt, ook daarna."]),
    ]
    fb = "".join(f"""<div class="n-fase"><div class="n-fase-nr n-glans">{n}</div><div class="n-fase-in">
  <h3>{t}</h3><span class="n-fase-tijd">{tijd}</span><p>{p}</p>{lijst(l)}</div></div>""" for n, t, tijd, p, l in fasen)

    portaal = mock("Uw portaal", "Wat u in een oogopslag ziet", "Voorbeeld",
        regels([("Planning", "waar wij staan"), ("Opleveringen", "wat klaar is"), ("Aan te leveren", "wat wij van u nodig hebben"), ("Documenten", "alles op één plek"), ("Updates", "elke wijziging, kort uitgelegd")]),
        "Voorbeeld met verzonnen gegevens.")
    portaalblok = f"""<section class="n-sec"><div class="n-wrap"><div class="n-oplossing">
  <div class="n-oplossing-tekst">
    <span class="n-nr">Uw eigen portaal</span>
    <h3>U ziet altijd waar wij staan</h3>
    <p class="n-t">Elke klant krijgt een eigen portaal. Daar staat wat wij doen, wat wij van u nodig hebben en wat er veranderd is. U hoeft niet te bellen om te weten hoe het ervoor staat.</p>
    {lijst(["Elke wijziging aan uw app komt als korte update in uw portaal.", "Vragen aan u staan op één lijst, met de reden erbij.", "Uw documenten staan er veilig, op één plek."])}
  </div>
  <div class="n-oplossing-beeld">{portaal}</div>
</div></div></section>"""

    afspraken = f"""<section class="n-sec"><div class="n-wrap">
{sectiekop("Onze afspraken", "Wat u van ons mag verwachten")}
<div class="n-raster n-drie">
{kaart("oog", "Concept eerst", "De assistent zet klaar, u keurt goed. Pas wat aantoonbaar klopt, laten wij zelfstandig lopen, en alleen met uw akkoord.")}
{kaart("slot", "Uw gegevens blijven van u", "Offertes, klanten en teksten blijven te allen tijde uw eigendom. Wij leggen de verwerking vast voordat er iets draait.")}
{kaart("klant", "Geen gokcijfers", "Wij beloven vooraf geen percentage. U ziet na dertig dagen wat het opleverde, in uw eigen getallen.")}
</div>
</div></section>"""
    inhoud = (paginakop("Werkwijze", "Zo werken wij, van kennismaking tot een app die draait",
                        "Vijf stappen. Elke stap levert iets op dat u kunt zien, en u beslist bij elke stap of wij doorgaan.")
              + f'<section class="n-sec n-sec-kort"><div class="n-wrap" style="max-width:900px">{fb}</div></section>'
              + portaalblok + afspraken + referentieband() + oproep())
    pagina("werkwijze.html", "Werkwijze: van kennismaking tot live | Complete AI",
           "Zo werkt Complete AI: kennismaking, voorstel, intake, proefdraaien op uw eigen oude aanvragen en meten na dertig dagen. U houdt de controle.",
           "werkwijze.html", inhoud)


# ═════════════════════════ RESULTATEN ═════════════════════════

def resultatenpagina():
    # Referenties met naam (4-12-2026, Glenn). Eén bron: REFERENTIES. Het anker #referenties wijst naar dit blok,
    # #metaal en #installatie naar de kaart van elk bedrijf (oude links blijven werken).
    kaarten = "".join(referentiekaart(r, volledig=True) for r in REFERENTIES)
    referenties = f"""<section class="n-sec n-sec-kort" id="referenties"><div class="n-wrap">
  <div class="n-raster n-twee">{kaarten}</div>
</div></section>"""

    # Beoordelingen van klanten (3-12-2026): blijft verborgen tot er minstens één door Glenn is goedgekeurd. nieuw.js vult de lijst uit het dashboard.
    beoordelingen = """<section class="n-sec n-sec-kort" id="beoordelingen" hidden><div class="n-wrap">
  <div class="n-kop"><span class="n-boven">Klanten aan het woord</span><h2>Wat klanten van ons vinden</h2></div>
  <div class="n-raster n-twee" id="beoordelingen-lijst"></div>
</div></section>"""
    eerlijk = f"""<section class="n-sec n-sec-kort"><div class="n-wrap"><div class="n-kaart" style="max-width:860px;margin-inline:auto;text-align:center;align-items:center">
  <span class="n-ico">{ic('oog')}</span>
  <h3>Wanneer volgen de cijfers?</h3>
  <p>Wij zetten hier pas gemeten resultaten neer als het bedrijf na dertig dagen zelf zijn eigen getallen heeft ingevuld. Tot dan staat hier wat er gebouwd is en wat dat in het werk verandert. Een percentage verzinnen wij niet.</p>
</div></div></section>"""
    barometerverwijzing = f"""<section class="n-sec n-sec-kort"><div class="n-wrap"><div class="n-kaart" style="max-width:860px;margin-inline:auto;text-align:center;align-items:center">
  <span class="n-ico">{ic('zoek')}</span>
  <h3>Hoeveel installatiebedrijven zoeken kantoorpersoneel?</h3>
  <p>Elke maand lezen wij de eigen websites van installatiebedrijven. De cijfers staan in de <a href="kantoorbarometer.html">Kantoorbarometer installatiebranche</a>.</p>
</div></div></section>"""
    inhoud = (paginakop("Referenties", "Wat wij voor vakbedrijven bouwden",
                        f"{REF_NAMEN} gaan u voor. Beide ondernemers zijn tevreden. Hieronder staat wat er voor hen is ingericht en wat dat in hun werk verandert. Hoe wij te werk gaan, leest u bij onze <a href=\"werkwijze.html\">werkwijze</a>.")
              + referenties + ons_werk() + beoordelingen + eerlijk + barometerverwijzing + oproep("Wat bouwen wij voor u?"))
    pagina("resultaten.html", "Resultaten en referenties voor vakbedrijven | Complete AI",
           f"{REF_NAMEN} werken met de klantenapp van Complete AI. Lees wat er is ingericht: offertes, facturen en portaal.",
           "resultaten.html", inhoud)


# ═════════════════════════ BEOORDELING INSTUREN ═════════════════════════

def beoordelingspagina():
    """beoordeling.html (3-12-2026): de pagina achter de persoonlijke link die Glenn aan een klant stuurt. Niet in het menu,
    niet in de sitemap, noindex. Het token staat in het deel na # van de link; beoordeling.js stuurt alles naar het dashboard."""
    sterren = "".join(
        f'<input type="radio" id="ster{n}" name="sterren" value="{n}"><label for="ster{n}" title="{n} van 5 sterren">'
        f'<span aria-hidden="true">&#9733;</span><span class="n-sr">{n} van 5 sterren</span></label>'
        for n in (5, 4, 3, 2, 1))
    inhoud = (paginakop("Uw ervaring", "Hoe was de samenwerking met Complete AI?",
                        "Het kost u een halve minuut. Uw beoordeling komt pas op onze website nadat wij hem hebben gelezen en goedgekeurd.")
              + f"""<section class="n-sec n-sec-kort"><div class="n-wrap"><div class="n-formkaart" style="max-width:720px;margin-inline:auto">
<p class="n-stand goed" id="b-klaar" role="status" hidden>Hartelijk dank. Wij hebben uw beoordeling ontvangen.</p>
<p class="n-stand mis" id="b-mis" role="alert" hidden></p>
<form class="n-form" id="beoordelingsformulier" novalidate>
  <div class="n-honing" aria-hidden="true"><label>Laat dit veld leeg<input type="text" name="website_url" tabindex="-1" autocomplete="off"></label></div>
  <fieldset class="n-sterren"><legend>Hoeveel sterren geeft u?</legend><div class="n-sterren-rij">{sterren}</div></fieldset>
  <label>Wat vond u van de samenwerking?<textarea name="tekst" maxlength="1500" rows="6" required></textarea></label>
  <label>Uw naam (niet verplicht)<input type="text" name="naam" maxlength="60" autocomplete="name"></label>
  <button class="n-knop n-knop-vol" type="submit">Verstuur mijn beoordeling</button>
  <p class="n-klein">Uw naam staat er alleen bij als wij dat met u eens zijn. Lees de <a href="privacy.html">privacyverklaring</a>.</p>
</form>
</div></div></section>""")
    pagina("beoordeling.html", "Uw beoordeling | Complete AI",
           "Laat in een halve minuut weten hoe u de samenwerking met Complete AI heeft ervaren.",
           "", inhoud, extra_js="beoordeling", robots="noindex, nofollow")


# ═════════════════════════ TUNNEL (landingspagina) ═════════════════════════
# 7-12-2026, Glenn: een tunnel voor de eigen website waar wie op een advertentie klikt op terechtkomt: een kop, een video, een korte uitleg,
# en dan drie korte vragen met een kennismaking als doel. Opbouw gevolgd van een voorbeeld dat Glenn aanwees (video bovenaan, drie stappen,
# wel of niet iets voor u, dan het formulier); alle teksten zijn eigen woorden en de aanpak is de onze. Geen menu, geen afleiding, niet in de
# sitemap en noindex: de pagina is alleen bedoeld voor wie de link krijgt.
# De video: zet in TUNNEL_VIDEO de bestandsnaam van Glenns opname (in deze map) zodra die er is; zolang die leeg is, speelt een rustige herhaling
# van de demobeelden (tunnel-demo.mp4, gemaakt door ons, verzonnen gegevens).
TUNNEL_VIDEO = "tunnel-video.mp4"   # Glenns opname, gemonteerd (8-12-2026); daarnaast "tunnel-video-poster.jpg"
TUNNEL_DEMO = "tunnel-demo.mp4"
TUNNEL_URL = "minder-kantoorwerk.html"
TUNNEL_BEDANKT = "minder-kantoorwerk-bedankt.html"

# 17-12-2026: wie via de advertentie komt, mag de pagina niet kunnen verlaten. Daarom is het logo hier een gewoon beeld (geen link
# naar de startpagina). Alleen tel:, mailto:, ankers op dezelfde pagina en de privacyverklaring en voorwaarden in een nieuw tabblad
# blijven over. Bewaakt door de blok "Geen uitgangen" in tunnel-test.mjs (staat in Projects/Complete-AI/gereedschap, buiten deze repo:
# draai hem vóór elke push van deze twee pagina's).
TUNNELKOP = f"""<a class="n-skip" href="#inhoud">Naar de inhoud</a>
<header class="n-tkop" id="balk">
  <div class="n-wrap">
    <span class="n-merk">{MERK_SVG}<b>Complete<span> AI</span></b></span>
    <div class="n-tkop-rechts">
      <a class="n-tkop-tel" href="tel:{TEL_LINK}" aria-label="Bel {TEL}">{ic('tel')}<span>{TEL}</span></a>
      <a class="n-knop n-knop-vol n-knop-klein" href="#aanvraag">Plan een gesprek</a>
    </div>
  </div>
</header>"""

TUNNELKOP_ZONDER = TUNNELKOP.replace('\n      <a class="n-knop n-knop-vol n-knop-klein" href="#aanvraag">Plan een gesprek</a>', "")

TUNNELVOET = f"""<footer class="n-voet n-tvoet">
  <div class="n-wrap">
    <div class="n-slot">
      <span>&copy; 2026 Complete AI</span>
      <span>{ADRES_REGEL}</span>
      <span>KvK {KVK}</span>
      <span>btw-id {BTW_ID}</span>
      <a href="privacy.html" target="_blank" rel="noopener">Privacyverklaring</a>
      <a href="voorwaarden.html" target="_blank" rel="noopener">Algemene voorwaarden</a>
      <a id="meting" href="#meting" data-meting>Cookie-instellingen</a>
    </div>
  </div>
</footer>"""


def tunnelvideo():
    if TUNNEL_VIDEO:
        poster = TUNNEL_VIDEO.rsplit(".", 1)[0] + "-poster.jpg"
        v = (f'<video controls preload="metadata" playsinline poster="{poster}" aria-label="Video: zo neemt Complete AI kantoorwerk over">'
             f'<source src="{TUNNEL_VIDEO}" type="video/mp4"></video>')
        noot = "Drie minuten, met geluid en ondertitels."
    else:
        v = (f'<video controls autoplay muted loop playsinline preload="auto" poster="tunnel-demo-poster.jpg" '
             f'aria-label="Voorbeeld: een offerte, een bestellijst, een klantdossier en een factuur die klaarstaan">'
             f'<source src="{TUNNEL_DEMO}" type="video/mp4"></video>')
        noot = "Zo ziet het eruit. Een voorbeeld met verzonnen gegevens."
    return f'<div class="n-tvideo">{v}</div><p class="n-tnoot">{noot}</p>'


def tunnelpagina():
    hero = f"""<section class="n-thero"><div class="n-wrap">
  <span class="n-boven">Voor installatie-, bouw- en metaalbedrijven</span>
  <h1>Uw offertes en facturen staan klaar. U controleert alleen nog.</h1>
  <p class="n-lead">Wij nemen het kantoorwerk over dat elke week terugkomt: offertes opstellen, materiaal bestellen, facturen en herinneringen. Kijk in drie minuten hoe dat bij een bedrijf als het uwe werkt.</p>
  {tunnelvideo()}
  <div class="n-acties"><a class="n-knop n-knop-vol" href="#aanvraag">Ja, plan mijn gratis kennismaking</a></div>
  <ul class="n-vink">
    <li>{ic('check')}Een half uur, vrijblijvend</li>
    <li>{ic('check')}Uw huidige software blijft in gebruik</li>
    <li>{ic('check')}U bepaalt zelf hoeveel u nakijkt</li>
  </ul>
</div></section>"""

    overnemen = f"""<section class="n-sec"><div class="n-wrap">
{sectiekop("Wat wij overnemen", "Het werk dat nu na werktijd blijft liggen", "Vier terugkerende taken. U kiest waar u mee begint.")}
<div class="n-raster n-twee">
{kaart('doc', 'Offertes', 'Een aanvraag uit de mail of het formulier wordt een concept in uw eigen opmaak, met uren en materiaal uit uw eigen prijsboek.')}
{kaart('kist', 'Materiaal bestellen', 'Na uw akkoord staat de bestellijst klaar, gesorteerd per leverancier. Er hoeft niets opnieuw overgetypt te worden.')}
{kaart('factuur', 'Facturen en herinneringen', 'Van werkbon naar factuur, met controle op de wettelijke regels. Herinneringen staan op de juiste dag klaar.')}
{kaart('klant', 'Klantdossier', 'Mail, WhatsApp, werkbonnen en afspraken staan per klant op één tijdlijn. Iedereen in het team leest hetzelfde.')}
</div>
</div></section>"""

    stappen = f"""<section class="n-sec"><div class="n-wrap">
{sectiekop("Zo gaat het", "In drie stappen van vraag naar werkende oplossing")}
<div class="n-raster n-drie">
<div class="n-kaart"><span class="n-tnr">01</span><h3>U beantwoordt drie korte vragen</h3><p>Dat kost een minuut. Daarna bellen wij u terug, binnen één werkdag, om een moment te kiezen.</p></div>
<div class="n-kaart"><span class="n-tnr">02</span><h3>Wij lopen uw werkweek door</h3><p>In een half uur zoeken wij uit waar de uren blijven en laten wij zien wat wij kunnen overnemen. U hoort eerlijk ook als het niets voor u is.</p></div>
<div class="n-kaart"><span class="n-tnr">03</span><h3>Past het, dan gaan wij aan de slag</h3><p>U ontvangt een offerte met vaste bedragen. Wij bouwen en leveren in delen op, zodat u snel iets in handen heeft.</p></div>
</div>
</div></section>"""

    past = f"""<section class="n-sec"><div class="n-wrap">
{sectiekop("Past het bij u?", "Voor wie wel en voor wie niet")}
<div class="n-raster n-twee n-tpast">
<div class="n-kaart"><h3>Wel iets voor u als</h3><ul class="n-tlijst">
<li class="ja">{ic('check')}<span>u voor elke klus een offerte of calculatie maakt;</span></li>
<li class="ja">{ic('check')}<span>hetzelfde kantoorwerk elke week terugkomt;</span></li>
<li class="ja">{ic('check')}<span>u zelf wilt blijven controleren wat de deur uitgaat;</span></li>
<li class="ja">{ic('check')}<span>u uw boekhoudpakket en agenda wilt houden.</span></li>
</ul></div>
<div class="n-kaart"><h3>Minder geschikt als</h3><ul class="n-tlijst">
<li class="nee">{ic('kruis')}<span>u altijd hetzelfde vaste bedrag rekent zonder calculatie;</span></li>
<li class="nee">{ic('kruis')}<span>u nauwelijks kantoorwerk heeft dat terugkomt.</span></li>
</ul></div>
</div>
</div></section>"""

    vragen = "".join(
        f'<details class="n-vraag"><summary>{VRAGEN[i][0]}</summary><div class="n-antwoord">{VRAGEN[i][1]}</div></details>' for i in (0, 3, 4))
    veelgesteld = f"""<section class="n-sec"><div class="n-wrap">
{sectiekop("Vragen", "Wat u waarschijnlijk wilt weten")}
<div class="n-vragen">{vragen}</div>
</div></section>"""

    opties = "".join(
        f'<button type="button" class="n-opt" data-waarde="{w}" aria-pressed="false">{t}</button>'
        for w, t in (("Installatiebedrijf", "Installatiebedrijf: elektra, water, warmte, airco of zonnepanelen"),
                     ("Bouw of aannemer", "Bouw of aannemer"),
                     ("Metaal of lasbedrijf", "Metaal of lasbedrijf"),
                     ("Ander vakbedrijf", "Een ander vakbedrijf")))
    chips = "".join(
        f'<button type="button" class="n-chip" aria-pressed="false">{t}</button>'
        for t in ("Offertes maken", "Materiaal uitzoeken en bestellen", "Facturen en herinneringen",
                  "Klantgegevens terugzoeken", "Planning en afspraken", "Iets anders"))
    aanvraag = f"""<section class="n-sec" id="aanvraag"><div class="n-wrap"><div class="n-tform">
{sectiekop("Gratis kennismaking", "Plan uw kennismaking", "Drie korte vragen. Daarna bellen wij u terug, binnen één werkdag.")}
<div class="n-formkaart">
<form class="n-form" id="tunnelformulier" novalidate>
  <input type="text" name="_honey" class="n-honing" tabindex="-1" autocomplete="off" aria-hidden="true">
  <input type="hidden" name="soort" value=""><input type="hidden" name="tijd" value="">
  <p class="n-tteller" aria-live="polite">Stap 1 van 3</p>
  <div class="n-tvoortgang" aria-hidden="true"><i></i></div>
  <fieldset class="n-tveld">
    <legend>Wat voor bedrijf heeft u?</legend>
    <p class="n-tuitleg">Eén keuze. Dan weten wij waar wij het gesprek mee beginnen.</p>
    <div class="n-topties">{opties}</div>
  </fieldset>
  <fieldset class="n-tveld">
    <legend>Waar gaat bij u de meeste tijd naartoe?</legend>
    <p class="n-tuitleg">Kies wat past. Meerdere mag.</p>
    <div class="n-chips">{chips}</div>
    <div class="n-tacties"><button type="button" class="n-knop n-knop-vol n-tvolg" data-naar="2">Volgende</button><button type="button" class="n-tterug" data-naar="0">Terug</button></div>
  </fieldset>
  <fieldset class="n-tveld">
    <legend>Waar mogen wij u bereiken?</legend>
    <p class="n-tuitleg">Wij bellen u binnen één werkdag terug om een moment voor de kennismaking te kiezen.</p>
    <div class="n-rij">
      <label>Naam<input type="text" name="naam" autocomplete="name" required></label>
      <label>Bedrijfsnaam<input type="text" name="bedrijf" autocomplete="organization" required></label>
    </div>
    <div class="n-rij" style="margin-top:16px">
      <label>Telefoonnummer<input type="tel" name="telefoon" autocomplete="tel" required></label>
      <label>E-mail (optioneel)<input type="email" name="email" autocomplete="email"></label>
    </div>
    <div class="n-tacties"><button class="n-knop n-knop-vol" type="submit">Plan mijn gratis kennismaking</button><button type="button" class="n-tterug" data-naar="1">Terug</button></div>
  </fieldset>
  <p class="n-stand" role="status" hidden></p>
  <p class="n-klein">Uw gegevens gebruiken wij alleen om contact op te nemen. Nooit doorverkocht, en nooit voor nieuwsbrieven zonder uw uitdrukkelijke toestemming. Liever bellen? <a href="tel:{TEL_LINK}">{TEL}</a>.</p>
</form>
<noscript><p class="n-klein">Dit formulier heeft JavaScript nodig. Bel ons op <a href="tel:{TEL_LINK}">{TEL}</a> of mail naar <a href="mailto:{MAIL}">{MAIL}</a>.</p></noscript>
</div>
</div></div></section>"""

    inhoud = hero + overnemen + stappen + referentieband(klikbaar=False) + past + veelgesteld + aanvraag
    pagina(TUNNEL_URL, "Minder kantoorwerk voor uw vakbedrijf | Complete AI",
           "Offertes, bestellijsten en facturen die klaarstaan voordat u erom vraagt. Bekijk de video en plan een gratis kennismaking van een half uur.",
           "", inhoud, extra_js="tunnel", robots="noindex, nofollow", tunnel=True)


def tunnelbedankt():
    stappen = f"""<section class="n-sec n-sec-kort"><div class="n-wrap">
<div class="n-raster n-drie">
<div class="n-kaart"><span class="n-tnr">01</span><h3>Wij bellen u terug</h3><p>Binnen één werkdag, op het nummer dat u opgaf. Wij kiezen samen een moment dat u past.</p></div>
<div class="n-kaart"><span class="n-tnr">02</span><h3>Een half uur kennismaking</h3><p>Online of bij u op de zaak. U vertelt hoe uw week eruitziet, wij laten zien wat wij kunnen overnemen.</p></div>
<div class="n-kaart"><span class="n-tnr">03</span><h3>Daarna beslist u</h3><p>Past het, dan ontvangt u een offerte met vaste bedragen. Past het niet, dan zeggen wij dat eerlijk.</p></div>
</div></div></section>"""
    # 17-12-2026: het blok "Wilt u alvast iets doen?" is weg. Het bestond alleen uit twee kaarten die naar scan.html en voorbeeld.html
    # leidden, en de bedankpagina van de advertentie mag niet naar de rest van de site doorverwijzen.
    inhoud = paginakop("Aanvraag ontvangen", "Dank u. Wij bellen u binnen één werkdag.",
                       "Wij hebben uw gegevens ontvangen. Hieronder leest u wat er nu gebeurt.") + stappen
    pagina(TUNNEL_BEDANKT, "Dank u voor uw aanvraag | Complete AI",
           "Uw aanvraag is ontvangen. Wij bellen u binnen één werkdag terug om een moment voor de kennismaking te kiezen.",
           "", inhoud, robots="noindex, nofollow", tunnel="bedankt")



# ═════════════════════════ OVER ONS ═════════════════════════

def overonspagina():
    vast = f"""<section class="n-sec n-sec-kort"><div class="n-wrap"><div class="n-over">
  <div class="n-over-beeld"><img src="glenn-van-wijngaarden-oprichter-complete-ai-880.jpg" srcset="glenn-van-wijngaarden-oprichter-complete-ai-440.webp 440w, glenn-van-wijngaarden-oprichter-complete-ai-880.webp 880w" sizes="(max-width:900px) 240px, 380px" width="880" height="1322" alt="Glenn van Wijngaarden, oprichter van Complete AI" loading="lazy"></div>
  <div class="n-over-tekst">
    <span class="n-boven">Oprichter</span>
    <h2>Glenn van Wijngaarden</h2>
    <p>Complete AI helpt bedrijven in Nederland en Vlaanderen het terugkerende werk te automatiseren: administratie, klantcontact en bereikbaarheid.</p>
    <p>Wij bouwen zelf, kiezen zelf wat bij uw bedrijf past en blijven na de oplevering betrokken. U spreekt altijd met dezelfde persoon, van de kennismaking tot de meting na dertig dagen.</p>
    <p>Onze eerste klanten zijn {REF_NAMEN}. <a href="resultaten.html#referenties">Lees wat er voor hen is ingericht</a>.</p>
    <div class="n-gegevens"><a href="tel:{TEL_LINK}">{ic('tel')}{TEL}</a><a href="mailto:{MAIL}">{ic('mail')}{MAIL}</a></div>
  </div>
</div></div></section>"""
    waarden = f"""<section class="n-sec"><div class="n-wrap">
{sectiekop("Waar wij voor staan", "Drie dingen die wij altijd doen")}
<div class="n-raster n-drie">
{kaart("oog", "U houdt de controle", "U bepaalt zelf wat u eerst ziet. Zelfstandig laten lopen doen wij pas als het aantoonbaar klopt, en alleen met uw akkoord.")}
{kaart("slot", "Uw gegevens blijven van u", "Wij verwerken gegevens volgens de AVG en leggen dat vóór de start vast in een verwerkersovereenkomst.")}
{kaart("klok", "Eerlijk over wat kan", "Past automatiseren nu niet bij u, dan zeggen wij dat. En wat het systeem niet kan, staat er altijd bij.")}
</div>
</div></section>"""
    ingeschreven = datum_nl(BEDRIJF["ingeschreven_sinds"])
    rijen = [
        ("Naam waaronder wij werken", "Complete AI"),
        ("Ingeschreven als", f'{html.escape(BEDRIJF["officiele_naam"])} ({BEDRIJF["rechtsvorm"].lower()})'),
        ("In het handelsregister sinds", ingeschreven),
        ("KvK-nummer", KVK),
        ("Btw-identificatienummer", BTW_ID),
        ("Werkgebied", "Nederland en Vlaanderen"),
        ("Oprichter", "Glenn van Wijngaarden"),
        ("Bereikbaar", f'<a href="mailto:{MAIL}">{MAIL}</a> · <a href="tel:{TEL_LINK}">{TEL}</a>'),
    ]
    tabel = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in rijen)
    gegevens = f"""<section class="n-sec n-sec-kort" id="bedrijfsgegevens"><div class="n-wrap">
{sectiekop("Bedrijfsgegevens", "Wie Complete AI is, volgens het handelsregister", "Complete AI is de naam waaronder Complete van Wijngaarden zaken doet. Deze gegevens komen uit onze eigen administratie en uit het handelsregister van de Kamer van Koophandel.")}
<div class="n-tabelwrap"><table class="n-tabel" aria-label="Bedrijfsgegevens van Complete AI">
  <tbody>{tabel}</tbody>
</table></div>
</div></section>"""
    inhoud = (paginakop("Over ons", "Eén vast aanspreekpunt voor uw automatisering",
                        "Geen wisselende gezichten en geen doorverwijzingen. Wie met u kennismaakt, bouwt ook mee.")
              + vast + gegevens + waarden + referentieband() + oproep())
    schema = {"@context": "https://schema.org", "@graph": [ORGANISATIE, PERSOON]}
    pagina("over-ons.html", "Over Complete AI | Eén vast aanspreekpunt",
           "Complete AI automatiseert administratie en klantcontact van bedrijven in Nederland en Vlaanderen. U spreekt altijd met dezelfde persoon.",
           "over-ons.html", inhoud, schema=schema)


# ═════════════════════════ SCAN ═════════════════════════

def scanpagina():
    intro = f"""<div id="scan-kop"><section class="n-pagina"><div class="n-wrap">
  <span class="n-boven">Gratis tijdverlies-scan</span>
  <h1>Hoeveel uur kost het kantoorwerk u <span class="n-glans">per week?</span></h1>
  <p class="n-lead">Administratie, offertes, planning en klantcontact. In drie minuten ziet u waar de tijd blijft en wat u er het eerst aan doet.</p>
</div></section></div>
<div class="n-wrap"><div class="n-scan">
  <div id="scan-intro">
    <div class="n-kaart" style="align-items:center;text-align:center;padding:clamp(24px,4vw,40px)">
      <ul class="n-lijst" style="margin:0 0 1.4rem;text-align:left">
        <li>{ic('check')}<span>Hoeveel uur per week naar kantoorwerk gaat, per onderdeel, en wat dat per jaar is</span></li>
        <li>{ic('check')}<span>Uw grootste tijdvreter, met een eerste stap die u vandaag al kunt zetten</span></li>
        <li>{ic('check')}<span>Wat het voorwerk u kost als er meer klussen bij komen</span></li>
        <li>{ic('check')}<span>Een uitslag die u kunt bewaren als PDF of delen met uw team</span></li>
      </ul>
      <button type="button" class="n-knop n-knop-vol" id="scan-start">Start de scan {ic('pijl')}</button>
      <p class="n-klein" style="margin-top:14px">Zeven stappen · ongeveer drie minuten · uitslag direct op uw scherm</p>
      <p class="n-klein" style="margin-top:6px">Uw antwoorden blijven op uw eigen apparaat. U hoeft geen gegevens in te vullen om de uitslag te zien.</p>
    </div>
    <p class="n-klein" style="text-align:center;margin:22px auto 0;max-width:56ch">De uitslag is een schatting op basis van uw eigen antwoorden, geen belofte. Wilt u eerst weten hoe wij te werk gaan? Lees de <a href="werkwijze.html" style="text-decoration:underline">werkwijze</a>, bekijk de <a href="oplossingen.html" style="text-decoration:underline">oplossingen</a> of de <a href="ai-telefonist.html" style="text-decoration:underline">AI-telefonist</a>.</p>
  </div>
  <div id="scan-app" aria-live="polite"></div>
  <noscript><p class="n-stand mis" style="margin-top:20px">Voor de scan is JavaScript nodig. Wilt u liever bellen? Dat kan op {TEL}.</p></noscript>
</div></div>
<div style="height:var(--sec)"></div>"""
    pagina("scan.html", "Gratis tijdverlies-scan voor vakbedrijven | Complete AI",
           "Hoeveel uur kost het kantoorwerk u per week? Zeven stappen, uitslag direct op uw scherm: uw grootste tijdvreter, wat het per jaar is en een eerste stap.",
           "scan.html", intro, extra_js="scan")


# ═════════════════════════ VOORBEELD OP NAAM ═════════════════════════

VOORBEELD_ACTIE = "https://portaal.complete-ai.nl/api/voorbeeld/start"


def voorbeeldpagina():
    """Openbare functie 'Voorbeeld op naam'. Het formulier is gewoon HTML en post zonder JavaScript naar het
    dashboard. Het heeft bewust GEEN data-verzend: nieuw.js koppelt alleen form[data-verzend] aan de
    verzendroutes van het contactformulier, en dit formulier moet rechtstreeks naar het dashboard."""
    werk = [("cv-warmtepomp", "Cv en warmtepompen"), ("airco", "Airco en ventilatie"), ("elektra", "Elektra"),
            ("zon-laadpaal", "Zonnepanelen en laadpalen"), ("loodgieter", "Loodgieter en sanitair"), ("anders", "Iets anders")]
    opties = "".join(f'<option value="{w}">{n}</option>' for w, n in werk)
    vorm = f"""<form class="n-form" id="voorbeeldformulier" method="post" action="{VOORBEELD_ACTIE}">
  <div class="n-honing" aria-hidden="true"><label>Laat dit veld leeg<input type="text" name="website_url" tabindex="-1" autocomplete="off"></label></div>
  <label>Bedrijfsnaam<input type="text" name="bedrijf" autocomplete="organization" required minlength="2" maxlength="60"></label>
  <div class="n-rij">
    <label>Plaats (optioneel)<input type="text" name="plaats" autocomplete="address-level2" maxlength="60"></label>
    <label>Land<select name="land"><option value="nl">Nederland</option><option value="be">België</option></select></label>
  </div>
  <label>Wat doet u vooral?<select name="werksoort">{opties}</select></label>
  <button class="n-knop n-knop-vol" type="submit">Maak mijn voorbeeld</button>
  <p class="n-klein">Wij zien dat een voorbeeld is geopend. Verder leggen wij niets vast, tot u zelf iets invult. Lees de <a href="privacy.html">privacyverklaring</a>.</p>
</form>"""

    formulier = f"""<section class="n-sec n-sec-kort" id="formulier"><div class="n-wrap"><div class="n-voorbeeld">
  <div class="n-formkaart">{vorm}</div>
</div></div></section>"""

    stappen = [
        ("01", "U vult uw bedrijfsnaam in", "Meer hoeft niet. De plaats en het soort werk zijn voor de herkenning, u kunt ze ook leeg laten."),
        ("02", "U kijkt vrij rond in het voorbeeld", "De gegevens erin zijn verzonnen. U kunt overal op klikken en niets raakt uw eigen administratie."),
        ("03", "U kiest zelf een vervolg", "Wilt u het met uw eigen offertes en prijzen zien, dan kiest u zelf een moment voor een gratis demo van een half uur."),
    ]
    zo = f"""<section class="n-sec" id="zo-werkt-het"><div class="n-wrap">
{sectiekop("Zo werkt het", "Drie korte stappen")}
<div class="n-raster n-drie">{"".join(f'<div class="n-kaart"><span class="n-nr">{n}</span><h3>{t}</h3><p>{x}</p></div>' for n, t, x in stappen)}</div>
</div></section>"""

    delen = [
        ("doc", "Offertes en calculatie", "Een aanvraag wordt een offerte, met uren en materiaal per regel."),
        ("agenda", "Planning en werkbonnen", "Klussen in de agenda en een werkbon per klus voor wie erop uit gaat."),
        ("factuur", "Facturen en herinneringen", "Van werkbon naar factuur, met een herinnering voor wie nog niet betaalde."),
        ("chat", "Storingen en klantcontact", "Een melding en alle berichten van een klant bij elkaar."),
        ("klok", "Uren", "Uren per klus, zodat u achteraf ziet waar de tijd naartoe ging."),
    ]
    onderdelen = f"""<section class="n-sec" id="onderdelen"><div class="n-wrap">
{sectiekop("Wat u ziet", "Onderdelen uit verschillende hoeken van uw bedrijf", "Het voorbeeld laat zien hoe het werk eromheen loopt. U kiest zelf waar u het eerst naar kijkt.")}
<div class="n-raster n-drie">{"".join(kaart(i, t, x) for i, t, x in delen)}</div>
<div class="n-vraagregel">
  <p>Wat kost u nu de meeste tijd?</p>
  <a class="n-knop n-knop-lijn" href="scan.html">Doe de gratis tijdverlies-scan</a>
</div>
</div></section>"""

    inhoud = (paginakop("Voorbeeld op naam", "Bekijk de app op naam van uw eigen bedrijf",
                        "Vul uw bedrijfsnaam in. Tien tellen later staat er een werkend voorbeeld voor u klaar, met offertes, planning, werkbonnen en facturen. U hoeft niets te installeren en geen gegevens achter te laten.")
              + formulier + zo + onderdelen
              + oproep("Liever eerst even praten?", "Bel of plan een gesprek. Wij bekijken samen een gewone werkweek en zeggen eerlijk of de app daarin past.", extra_knop=False))
    pagina("voorbeeld.html", "Bekijk de app op naam van uw bedrijf | Complete AI",
           "Vul uw bedrijfsnaam in en bekijk direct een werkend voorbeeld van de app voor vakbedrijven, met offertes, planning, werkbonnen en facturen.",
           "voorbeeld.html", inhoud, form_extra=FORM_PORTAAL)


# ═════════════════════════ KANTOORBAROMETER ═════════════════════════

BAROMETER_ACTIE = "https://portaal.complete-ai.nl/api/barometer/aanmelden"


def nl(n):
    """2829 wordt 2.829 (Nederlandse punt als duizendtalscheiding)."""
    return f"{n:,}".replace(",", ".")


# Cijfers van de editie november 2026, letterlijk uit barometer/2026-11.json (leadgenerator/).
# De bijbehorende controle staat in de oplevering: elk getal hieronder is met dat bestand vergeleken.
BAROMETER = {
    "editie": "november 2026",
    "jaarmaand": "2026-11",
    "peildatum_iso": "2026-11-30",
    "peildatum": "30 november 2026",
    "bedrijven_met_vacature": 331,
    "bedrijven_bevestigd": 2829,
    "aandeel_tekst": "11,7 procent",
    "websites_gelezen": 4466,
    "websites_bevestigd": 2893,
    "tekst_noemt_digitalisering": 4,
    "tekst_noemer": 386,
    # (naam, uitleg, bedrijven, vacatures)
    "soorten": [
        ("Werkvoorbereiding", "Werkvoorbereider, ook gecombineerd met tekenaar of BIM", 232, 291),
        ("Calculatie en offertes", "Calculator, inkoper, technisch commercieel", 114, 132),
        ("Administratie", "Administratief of financieel medewerker, contractbeheer, binnendienst, projectassistent", 74, 86),
        ("Planning en coördinatie", "Planner, servicecoördinator", 56, 59),
        ("Telefoon en klantcontact", "Receptie, servicedesk, klantenservice", 16, 19),
    ],
    # (provincie, bedrijven met kantoorvacature, gelezen bedrijven), van veel naar weinig vacatures
    "provincies": [
        ("Noord-Brabant", 64, 471), ("Zuid-Holland", 56, 558), ("Noord-Holland", 42, 408),
        ("Gelderland", 41, 423), ("Utrecht", 41, 245), ("Overijssel", 29, 205), ("Limburg", 16, 143),
    ],
}


def barometer_csv(b):
    """Dezelfde cijfers als op de pagina, als csv (komma, UTF-8). Eén tabel met een kolom 'onderdeel'; elk getal komt letterlijk uit BAROMETER."""
    def q(s):
        return '"' + str(s).replace('"', '""') + '"'
    # Drie getalkolommen, leeg waar een getal niet bestaat: bedrijven met een kantoorvacature, vacatures (alleen per soort), gelezen of bevestigde bedrijven.
    regels = ["onderdeel,naam,bedrijven_met_kantoorvacature,vacatures,bedrijven_in_groep"]
    regels.append(",".join(["totaal", q("Installatiebedrijven in de telling"), str(b["bedrijven_met_vacature"]), "", str(b["bedrijven_bevestigd"])]))
    for naam, _uitleg, bed, vac in b["soorten"]:
        regels.append(",".join(["soort_kantoorwerk", q(naam), str(bed), str(vac), ""]))
    for prov, v, g in b["provincies"]:
        regels.append(",".join(["provincie", q(prov), str(v), "", str(g)]))
    naam = f'kantoorbarometer-{b["jaarmaand"]}.csv'
    with open(os.path.join(HIER, naam), "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(regels) + "\n")
    return naam


def barometerpagina():
    b = BAROMETER
    m, n = b["bedrijven_met_vacature"], b["bedrijven_bevestigd"]
    csv_naam = barometer_csv(b)

    hoofd = f"""<section class="n-sec n-sec-kort" id="hoofdcijfer"><div class="n-wrap">
  <div class="n-groot">
    <div class="n-getal n-glans">{b["aandeel_tekst"]}</div>
    <p class="n-eenheid">Bij <strong>{nl(m)} van de {nl(n)}</strong> installatiebedrijven staat op de eigen website een vacature voor kantoorwerk open ({b["aandeel_tekst"]}).</p>
  </div>
</div></section>"""

    rijen = "".join(
        f"""<div class="n-balk-rij" role="listitem">
      <div class="n-balk-kop"><b>{naam}</b><span>{nl(bed)} bedrijven · {nl(vac)} vacatures</span></div>
      <div class="n-balkje" aria-hidden="true"><i style="width:{bed / m * 100:.1f}%"></i></div>
      <small>{uitleg}</small>
    </div>""" for naam, uitleg, bed, vac in b["soorten"])
    soorten = f"""<section class="n-sec" id="soorten"><div class="n-wrap">
{sectiekop("Soorten kantoorwerk", "Welk kantoorwerk bedrijven zoeken", f"Het aantal bedrijven met minstens één vacature in die soort, uit de {nl(m)} bedrijven met een kantoorvacature. Een bedrijf dat twee soorten zoekt, telt bij beide soorten mee.")}
<div class="n-uitslag"><div class="n-kaart" role="list" aria-label="Bedrijven met een vacature, per soort kantoorwerk">{rijen}</div></div>
</div></section>"""

    niet = f"""<section class="n-sec n-sec-kort" id="niet-in-vacatures"><div class="n-wrap"><div class="n-kaart" style="max-width:860px;margin-inline:auto;text-align:center;align-items:center">
  <span class="n-ico">{ic('oog')}</span>
  <h2 style="font-size:1.4rem;letter-spacing:-.03em">Wat er niet in de vacatures staat</h2>
  <p>Van de {nl(b["tekst_noemer"])} vacatures met een eigen tekst noemen er {b["tekst_noemt_digitalisering"]} dat het werk wordt gedigitaliseerd of dat er een nieuw systeem komt. Welk werk software kan overnemen, leest u bij onze <a href="oplossingen.html">oplossingen</a>.</p>
</div></div></section>"""

    prov = "".join(f"<tr><th scope=\"row\">{p}</th><td>{nl(v)}</td><td>{nl(g)}</td></tr>" for p, v, g in b["provincies"])
    provincies = f"""<section class="n-sec" id="provincies"><div class="n-wrap">
{sectiekop("Per provincie", "Kantoorvacatures per provincie", "Het aantal bedrijven met een kantoorvacature, van het aantal gelezen bedrijven.")}
<div class="n-tabelwrap"><table class="n-tabel" aria-label="Bedrijven met een kantoorvacature en gelezen bedrijven, per provincie">
  <thead><tr><th scope="col">Provincie</th><th scope="col">Met kantoorvacature</th><th scope="col">Gelezen bedrijven</th></tr></thead>
  <tbody>{prov}</tbody>
</table></div>
<p class="n-tabelnoot" style="margin-inline:auto;text-align:center">De aantallen zijn te klein om provincies met elkaar te vergelijken. Provincies waarvan minder dan honderd websites zijn gelezen, staan er niet in.</p>
</div></section>"""

    geteld = f"""<section class="n-sec" id="hoe-geteld"><div class="n-wrap n-tekst-blok">
{sectiekop("Methode", "Hoe er geteld is")}
<div class="n-lopend">
  <p>Complete AI las de eigen websites van bedrijven uit het handelsregister en uit het register van installateurs met een gascertificaat. Dat gebeurde op {b["peildatum"]}. Van de {nl(b["websites_gelezen"])} gelezen websites zijn er {nl(b["websites_bevestigd"])} van een bevestigd installatiebedrijf. Een bedrijf telt als installatiebedrijf als een register dat bevestigt of als de titel van de website installatiewerk noemt. Websites die bij dezelfde organisatie horen, zijn samengevoegd. Samen zijn dat {nl(n)} bedrijven.</p>
  <p>Van elke website lazen wij de startpagina en, als die er is, de pagina met vacatures. Wij houden ons aan de aanwijzingen die een website geeft aan zoekprogramma's en omzeilen geen beveiliging. Alleen vacatures op de eigen website zijn geteld. Of een functie kantoorwerk is, volgt uit de titel van de vacature.</p>
</div>
</div></section>"""

    voorbehoud = [
        "Alleen vacatures op de eigen website van het bedrijf zijn geteld. Vacatures die alleen op LinkedIn, Indeed, vakborden of bij een uitzendbureau staan, zijn niet gezien. Het cijfer is dus een ondergrens en niet het aandeel bedrijven dat kantoorpersoneel zoekt.",
        "De lijst is geen steekproef en niet de hele branche. Zij bestaat bijna alleen uit bv's en nv's. Eenmanszaken en vof's ontbreken bijna.",
        "Bij een deel van de websites vonden wij geen pagina met vacatures. Dat betekent niet zeker dat er geen vacature staat.",
        "De soort functie volgt uit woorden in de titel en is niet door een mens nagekeken. Een titel als binnendienst telt als administratie.",
        "De tekstcijfers komen alleen uit het begin van de vacaturetekst en alleen uit vacatures met een eigen tekst.",
        "Per provincie zijn de verschillen klein ten opzichte van de onzekerheid. Gebruik de provincies niet als ranglijst.",
    ]
    niet_zeggen = f"""<section class="n-sec n-sec-kort" id="voorbehouden"><div class="n-wrap">
{sectiekop("Voorbehouden", "Wat deze cijfers niet zeggen")}
<div class="n-kaart" style="max-width:860px;margin-inline:auto">{lijst(voorbehoud)}</div>
</div></section>"""

    citaat = f'Kantoorbarometer installatiebranche, editie {b["editie"]} (peildatum {b["peildatum"]}). Complete AI, {DOMEIN}/kantoorbarometer.html'
    redacties = f"""<section class="n-sec n-sec-kort" id="redacties"><div class="n-wrap"><div class="n-kaart" style="max-width:860px;margin-inline:auto">
  <span class="n-ico">{ic('doc')}</span>
  <h2 style="font-size:1.4rem;letter-spacing:-.03em">Voor redacties en onderzoekers</h2>
  <p>De cijfers mogen worden overgenomen met de bronvermelding &ldquo;Kantoorbarometer, Complete AI&rdquo;. Voor vragen kunt u bellen naar <a href="tel:{TEL_LINK}">{TEL}</a> of mailen naar <a href="mailto:{MAIL}">{MAIL}</a>.</p>
  <h3 style="font-size:1.05rem;margin-top:1rem">Citeer als</h3>
  <p id="citeer-als"><code>{html.escape(citaat)}</code></p>
  <h3 style="font-size:1.05rem;margin-top:1rem">Download de cijfers</h3>
  <p><a href="{csv_naam}" download>Editie {b["editie"]} als csv-bestand</a>. Het bestand bevat de tabellen van deze pagina: het totaal, de soorten kantoorwerk en de provincies.</p>
</div></div></section>"""

    aanmelden = f"""<section class="n-sec" id="aanmelden"><div class="n-wrap"><div class="n-voorbeeld">
{sectiekop("Elke maand", "Ontvang de barometer elke maand")}
<div class="n-formkaart">
<p class="n-stand goed" id="aangemeld" role="status" hidden>Dank u. U krijgt een mail om uw aanmelding te bevestigen.</p>
<form class="n-form" id="barometerformulier" method="post" action="{BAROMETER_ACTIE}">
  <div class="n-honing" aria-hidden="true"><label>Laat dit veld leeg<input type="text" name="website_url" tabindex="-1" autocomplete="off"></label></div>
  <label>E-mailadres<input type="email" name="email" autocomplete="email" required maxlength="254"></label>
  <button class="n-knop n-knop-vol" type="submit">Ontvang de barometer</button>
  <p class="n-klein">Wij gebruiken uw e-mailadres alleen om u elke maand de barometer te sturen, nadat u uw aanmelding heeft bevestigd. Lees de <a href="privacy.html">privacyverklaring</a>.</p>
</form>
</div>
</div></div></section>"""

    verwijzing = """<section class="n-sec"><div class="n-wrap"><div class="n-oproep">
  <div class="n-streep"></div>
  <h2>Benieuwd wat software van dit werk kan overnemen?</h2>
  <p>Vul de naam van uw bedrijf in en bekijk een werkend voorbeeld met offertes, planning, werkbonnen en facturen.</p>
  <div class="n-acties"><a class="n-knop n-knop-vol" href="voorbeeld.html">Bekijk een voorbeeld op naam van uw bedrijf</a></div>
</div></div></section>"""

    dr = datumregel("kantoorbarometer.html")
    datum_html = f'<p class="n-klein" style="margin-top:1rem">Door Glenn van Wijngaarden, oprichter van Complete AI · {dr}</p>' if dr else ""
    d = PAGINADATA.get("kantoorbarometer.html")
    schema = None
    if d:
        schema = {"@context": "https://schema.org", "@graph": [{
            "@type": "Dataset", "@id": f"{DOMEIN}/kantoorbarometer.html#dataset",
            "name": f"Kantoorbarometer installatiebranche, editie {b['editie']}",
            "description": (f"Aantal installatiebedrijven in Nederland met een vacature voor kantoorwerk op de eigen website, per soort kantoorwerk en per provincie. "
                            f"Peildatum {b['peildatum']}: {b['bedrijven_met_vacature']} van de {b['bedrijven_bevestigd']} bevestigde installatiebedrijven ({b['aandeel_tekst']}). "
                            "Het is een ondergrens, want alleen vacatures op de eigen website zijn geteld."),
            "url": f"{DOMEIN}/kantoorbarometer.html",
            "creator": {"@type": "Organization", "name": "Complete AI", "url": f"{DOMEIN}/"},
            "publisher": {"@type": "Organization", "name": "Complete AI", "url": f"{DOMEIN}/"},
            "datePublished": d["gepubliceerd"], "dateModified": d["gewijzigd"],
            "temporalCoverage": b["peildatum_iso"],
            "spatialCoverage": {"@type": "Country", "name": "Nederland"},
            "inLanguage": "nl-NL", "isAccessibleForFree": True,
            "keywords": ["installatiebranche", "vacatures", "kantoorwerk", "werkvoorbereiding", "calculatie", "administratie"],
            "variableMeasured": ["Bedrijven met een kantoorvacature op de eigen website", "Vacatures per soort kantoorwerk", "Bedrijven met een kantoorvacature per provincie"],
            "measurementTechnique": ("Complete AI las de eigen websites van bedrijven uit het handelsregister en uit het register van installateurs met een gascertificaat, "
                                     "en telde de vacatures voor kantoorwerk op de eigen website. De volledige methode en de voorbehouden staan op de pagina."),
            "citation": citaat,
            "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{DOMEIN}/{csv_naam}"}]}]}
    inhoud = (paginakop(f"Editie {b['editie']}", "Kantoorbarometer installatiebranche",
                        f"Elke maand lezen wij de eigen websites van installatiebedrijven en tellen wij hoeveel vacatures voor kantoorwerk er openstaan. Deze editie heeft peildatum {b['peildatum']}.",
                        datum_html)
              + hoofd + soorten + niet + provincies + geteld + niet_zeggen + redacties + aanmelden + verwijzing)
    pagina("kantoorbarometer.html", "Kantoorbarometer installatiebranche | Complete AI",
           "Bij 331 van de 2.829 installatiebedrijven staat een vacature voor kantoorwerk open. De cijfers van november 2026 per soort werk en provincie, met methode.",
           "", inhoud, form_extra=FORM_PORTAAL, schema=schema)


# ═════════════════════════ PARTNERS ═════════════════════════

def partnerspagina():
    wat = [
        ("mail", "Aanvragen direct opgevolgd", "Een aanvraag per mail, formulier of telefoon wordt direct vastgelegd en opgevolgd. Er valt niets tussendoor."),
        ("doc", "Offerte", "De aanvraag wordt een offerte met de eigen prijzen van het bedrijf, die met één klik de deur uit kan."),
        ("agenda", "Planning", "Klussen staan in de agenda, zodat duidelijk is wie waar naartoe gaat."),
        ("klok", "Werkbon", "Wie erop uit gaat, heeft per klus een werkbon met alles wat nodig is."),
        ("factuur", "Factuur", "Van werkbon naar factuur, met controle op de regels en een herinnering voor wie nog niet betaalde."),
        ("tel", "Een telefonist die opneemt", 'Als niemand kan opnemen, neemt onze <a href="ai-telefonist.html">AI-telefonist</a> de telefoon aan.'),
    ]
    wat_kop = sectiekop("Wat wij doen", "Alles wat er gebeurt na de aanvraag",
                        'Een vakbedrijf krijgt een aanvraag binnen. Daarna begint het werk dat tijd kost. Dat nemen wij uit handen, in onze eigen <a href="klantenapp.html">klantenapp</a>.')
    wat_kaarten = "".join(kaart(i_, t, x) for i_, t, x in wat)
    wat_sec = f"""<section class="n-sec" id="wat-wij-doen"><div class="n-wrap">
{wat_kop}
<div class="n-raster n-drie">{wat_kaarten}</div>
</div></section>"""

    heeft = lijst([
        "Een aanvraag blijft niet liggen. Hij wordt direct opgevolgd.",
        "Offerte, planning, werkbon en factuur sluiten op elkaar aan, zodat niemand dezelfde gegevens twee keer overtypt.",
        "De telefoon wordt opgenomen als niemand kan opnemen.",
        "De ondernemer houdt zelf de controle: hij kijkt na en keurt goed.",
    ])
    klant = f"""<section class="n-sec n-sec-kort" id="voor-uw-klant"><div class="n-wrap">
{sectiekop("Voor uw klant", "Wat het vakbedrijf eraan heeft")}
<div class="n-kaart" style="max-width:860px;margin-inline:auto">{heeft}</div>
</div></section>"""

    stappen = [
        ("01", "U neemt contact op", "Per telefoon, per mail of met het formulier op onze site."),
        ("02", "Een kwartier, online of aan de telefoon", "Wij vertellen wat wij doen. U vertelt welke vakbedrijven u bijstaat en waar zij tijd verliezen."),
        ("03", "U bepaalt zelf het vervolg", "Past het bij uw klanten, dan kijken wij samen hoe u het hun voorlegt. Past het niet, dan weet u dat na een kwartier."),
    ]
    zo = f"""<section class="n-sec" id="kennismaking"><div class="n-wrap">
{sectiekop("Kennismaking", "Zo gaat een kennismaking")}
<div class="n-raster n-drie">{"".join(f'<div class="n-kaart"><span class="n-nr">{n}</span><h3>{t}</h3><p>{x}</p></div>' for n, t, x in stappen)}</div>
</div></section>"""

    inhoud = (paginakop("Voor partners", "Samenwerken met Complete AI",
                        "Bent u bureau, boekhouder of coach en staat u vakbedrijven bij? Dan ziet u waar hun tijd blijft liggen. Hieronder leest u wat wij voor die bedrijven doen.",
                        '<div class="n-acties"><a class="n-knop n-knop-vol" href="/#contact">Plan een kennismaking</a></div>')
              + wat_sec + klant + zo
              + oproep("Zullen we kennismaken?",
                       f'Plan een kwartier via het <a href="/#contact">formulier</a>, bel <a href="tel:{TEL_LINK}">{TEL}</a> of mail <a href="mailto:{MAIL}">{MAIL}</a>.',
                       extra_knop=False))
    pagina("partners.html", "Samenwerken met Complete AI | Voor partners",
           "Staat u vakbedrijven bij als bureau, boekhouder of coach? Zo neemt Complete AI het werk na de aanvraag over: offerte, planning, werkbon, factuur en telefoon.",
           "", inhoud)


# ═════════════════════════ KLANTENAPP: INLOGPAGINA VOOR KLANTEN ═════════════════════════
# Wie zoekt op "Complete AI klantenportaal" of "klantenapp" komt hier uit, en gaat vandaar door naar de klantenapp
# (mijn.complete-ai.nl) of het klantportaal (portaal.complete-ai.nl). Die twee inlogpagina's staan zelf niet in Google.
# 7-12-2026: van de oude opmaak (stijl.css, alles links met een lege rechterhelft, kleinste tekst 11,2 px) naar de
# nieuwe opmaak: gecentreerd, de twee keuzes als grote kaarten, de stappen en het beginscherm als kaarten naast elkaar,
# kleinste tekst 14 px. De tekst is dezelfde gebleven. Stond eerder in bouw-klantenapp.py (dat roept dit nu aan).

KLANTENAPP_URL = "https://mijn.complete-ai.nl"
PORTAAL_URL = "https://portaal.complete-ai.nl"

KLANTENAPP_VRAGEN = [
    ("Ik heb geen uitnodiging ontvangen. Wat moet ik doen?",
     "Kijk eerst in uw map met ongewenste e-mail. Staat de uitnodiging daar ook niet, stuur dan een bericht naar "
     f'<a href="mailto:{MAIL}">{MAIL}</a> met de naam van uw bedrijf. U ontvangt dan een nieuwe uitnodiging.'),
    ("Ik kan niet meer inloggen. Wat nu?",
     "In de klantenapp vraagt u op het inlogscherm een nieuwe code aan. Die komt per e-mail en is korte tijd geldig. "
     "Voor het klantportaal gebruikt u de uitnodigingslink uit uw e-mail opnieuw. Lukt het niet, "
     f'mail dan naar <a href="mailto:{MAIL}">{MAIL}</a>.'),
    ("Is de klantenapp een app uit de App Store of Google Play?",
     "Nee. De klantenapp werkt in uw browser en u zet hem met één handeling op het beginscherm van uw telefoon of computer. "
     "Hoe dat gaat, leest u in het stuk over het beginscherm hierboven."),
    ("Zijn mijn gegevens veilig?",
     "Elke klant ziet alleen zijn eigen gegevens. Dat is in de database zelf vastgelegd en wordt getest. "
     "De gegevens staan op servers in Europa. In de klantenapp kunt u onder Instellingen extra beveiliging met een verificatiecode aanzetten."),
    ("Waarom heet de klantenapp Mijn Complete AI?",
     "Zo ziet u de naam op het inlogscherm en in uw browser. Na het inloggen ziet u uw eigen bedrijfsnaam, uw logo en uw kleuren."),
]


def klantenapppagina():
    bestand = "klantenapp.html"
    url = f"{DOMEIN}/{bestand}"
    titel = "Klantenapp en klantportaal: inloggen | Complete AI"
    beschrijving = ("Inloggen op de klantenapp of het klantportaal van Complete AI. U leest hoe u inlogt, "
                    "de klantenapp op uw telefoon zet en waar u hulp vindt.")

    def keuze(href, icoon, soort, kop_, tekst, knop):
        return (f'<a class="n-kaart n-keuze" href="{href}" rel="noopener"><span class="n-ico">{ic(icoon)}</span>'
                f'<span class="n-tag">{soort}</span><h2>{kop_}</h2><p>{tekst}</p>'
                f'<span class="n-meer"><span class="n-meer-tekst">{knop}</span>{ic("pijl")}</span></a>')

    keuzes = f"""<section class="n-sec n-sec-kort n-keuze-sec" id="inloggen"><div class="n-wrap">
<div class="n-raster n-twee">
{keuze(KLANTENAPP_URL, "portaal", "Klantenapp", "Mijn Complete AI", "Uw dagelijkse werk op één plek, met de onderdelen die u bij ons afneemt, zoals klanten, offertes, werkbonnen, facturen en planning. U logt in met uw e-mailadres en een code die u per e-mail ontvangt.", "Naar de klantenapp")}
{keuze(PORTAAL_URL, "tijdlijn", "Klantportaal", "De voortgang van uw project", "Zie hoe uw project ervoor staat: de planning, wat wij van u nodig hebben, afspraken, documenten en updates. U logt in met uw eigen wachtwoord.", "Naar het klantportaal")}
</div>
</div></section>"""

    verschil = f"""<section class="n-sec n-sec-kort" id="verschil"><div class="n-wrap">
{sectiekop("Het verschil", "Klantenapp of klantportaal?", "Heeft u beide, dan logt u op twee plekken in. Dat is bewust gescheiden.")}
<div class="n-raster n-twee n-naast">
  <div class="n-kaart"><span class="n-ico">{ic('portaal')}</span><h3>De klantenapp is uw werkomgeving</h3><p>U gebruikt hem voor het werk van uw eigen bedrijf. Wat u erin ziet, hangt af van wat u bij ons afneemt, bijvoorbeeld <a href="automatisering.html">automatisering</a> of de <a href="ai-telefonist.html">AI-telefonist</a>.</p></div>
  <div class="n-kaart"><span class="n-ico">{ic('tijdlijn')}</span><h3>Het klantportaal is uw inkijk in ons werk</h3><p>U volgt daar hoe de bouw van uw website of app vordert en wat wij van u nodig hebben.</p></div>
</div>
</div></section>"""

    stappen = [
        ("01", "Open de uitnodiging", "U ontvangt die van ons per e-mail of per bericht, met een persoonlijke link."),
        ("02", "Volg de link", "In de klantenapp vult u uw e-mailadres in en de code die u per e-mail krijgt. In het klantportaal kiest u zelf een wachtwoord."),
        ("03", "Klaar", "Een volgende keer gaat u rechtstreeks naar de klantenapp of het klantportaal hierboven."),
    ]
    eerste = f"""<section class="n-sec n-sec-kort" id="eerste-keer"><div class="n-wrap">
{sectiekop("Uw eerste keer", "Zo logt u voor het eerst in")}
<div class="n-raster n-drie">{"".join(f'<div class="n-kaart"><span class="n-nr">{n}</span><h3>{t}</h3><p>{x}</p></div>' for n, t, x in stappen)}</div>
</div></section>"""

    begin = f"""<section class="n-sec n-sec-kort" id="beginscherm"><div class="n-wrap">
{sectiekop("Op uw beginscherm", "De klantenapp op uw telefoon of computer zetten", "De klantenapp werkt in uw browser. U kunt hem als snelkoppeling op het beginscherm zetten, zodat hij opent als een gewone app.")}
<div class="n-raster n-drie n-naast">
{kaart("mobiel", "iPhone of iPad", "Open de klantenapp in Safari, tik op de deelknop en kies Zet op beginscherm.")}
{kaart("mobiel", "Android", "Open de klantenapp in Chrome, tik op het menu met de drie puntjes en kies App installeren of Toevoegen aan startscherm.")}
{kaart("scherm", "Computer", "Open de klantenapp in Chrome of Edge en klik in de adresbalk op het installatiesymbool.")}
</div>
</div></section>"""

    items = "".join(f'<details class="n-vraag"><summary>{html.escape(q)}</summary><div class="n-antwoord"><p>{a}</p></div></details>'
                    for q, a in KLANTENAPP_VRAGEN)
    vragen = f"""<section class="n-sec n-sec-kort" id="vragen"><div class="n-wrap">
{sectiekop("Vragen", "Veelgestelde vragen")}
<div class="n-vragen">{items}</div>
</div></section>"""

    slot = oproep("Nog geen klant van Complete AI?",
                  'Wilt u ook een eigen klantenapp voor uw bedrijf? Bekijk onze <a href="pakketten.html">pakketten</a> of plan een kennismaking.',
                  extra_knop=False)

    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": f"{url}#pagina", "url": url, "name": titel, "description": beschrijving, "inLanguage": "nl-NL",
         "isPartOf": {"@id": f"{DOMEIN}/#website"},
         "publisher": {"@type": "Organization", "@id": f"{DOMEIN}/#organisatie", "name": "Complete AI"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Complete AI", "item": f"{DOMEIN}/"},
            {"@type": "ListItem", "position": 2, "name": "Klantenapp en klantportaal", "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
            for q, a in KLANTENAPP_VRAGEN]}]}

    inhoud = (paginakop("Voor klanten van Complete AI", "Inloggen op uw klantenapp of klantportaal",
                        "Dit is de startpagina voor klanten van Complete AI. Kies hieronder uw omgeving en log in. "
                        "Heeft u nog geen toegang, dan ontvangt u die van ons per uitnodiging.")
              + keuzes + verschil + eerste + begin + vragen + slot)
    pagina(bestand, titel, beschrijving, "", inhoud, schema=schema)


# ═════════════════ JURIDISCHE PAGINA'S EN OUDE PAGINA'S IN DE NIEUWE KOP EN VOET ═════════════════

JURIDISCH = ["privacy.html", "voorwaarden.html", "gegevens-verwijderen.html"]


def juridisch(bestand):
    """Privacy, voorwaarden en gegevens verwijderen: dezelfde tekst, in de nieuwe vormgeving.
    De tekst zelf wordt uit het bestaande bestand gelezen en niet veranderd."""
    pad = os.path.join(HIER, bestand)
    t = open(pad, encoding="utf-8").read()
    titel = html.unescape(re.search(r"<title>(.*?)</title>", t, re.S).group(1))
    omschr = html.unescape(re.search(r'<meta name="description" content="(.*?)"', t).group(1))
    robots = re.search(r'name="robots" content="(.*?)"', t)
    inner = re.search(r"<main[^>]*>(.*)</main>", t, re.S).group(1).strip()
    inner = re.sub(r'^<div class="n-wrap n-tekst">\s*', "", inner)
    inner = re.sub(r"\s*</div>$", "", inner) if t.count('class="n-wrap n-tekst"') else inner
    # de oude pagina had een eigen wrap; die vervalt, de nieuwe wikkel komt ervoor in de plaats
    inner = re.sub(r'^<div class="wrap">\s*', "", inner)
    inner = re.sub(r"\s*</div>\s*$", "", inner) if t.count('<div class="wrap">') and not t.count('class="n-wrap n-tekst"') else inner
    pagina(bestand, titel, omschr, "", '<div class="n-wrap n-tekst">' + inner + "</div>",
           robots=robots.group(1) if robots else "index, follow")


def schil_wisselen(bestand):
    """Handmatig onderhouden pagina's met de oude kop en voet (pakketten): vervang alleen kop en
    voet door de nieuwe, voeg nieuw-schil.css toe, laat de rest staan."""
    pad = os.path.join(HIER, bestand)
    if not os.path.exists(pad):
        return
    t = open(pad, encoding="utf-8").read()
    t = re.sub(r'<a class="n-skip".*?</header>', lambda _m: kop(""), t, count=1, flags=re.S) if 'class="n-skip"' in t \
        else re.sub(r'<header class="balk".*?</header>', lambda _m: kop(""), t, count=1, flags=re.S)
    t = re.sub(r'<footer[^>]*>.*?</footer>', lambda _m: VOET, t, count=1, flags=re.S)
    t = re.sub(r'<link rel="stylesheet" href="nieuw-schil\.css(\?v=[0-9a-f]+)?">\s*', "", t)
    t = re.sub(r'(<link rel="stylesheet" href="/?stijl\.css[^>]*>)', lambda m_: m_.group(1) + f'\n<link rel="stylesheet" href="nieuw-schil.css?v={SCHIL_V}">', t, count=1)
    open(pad, "w", encoding="utf-8").write(t)
    print("  kop en voet vernieuwd:", bestand)


def anker_inhoud():
    """De 'Naar de inhoud'-link heeft op elke pagina een doel nodig (de SEO-poort controleert elk anker).
    Handmatig onderhouden en door bouw-paginas.py gemaakte pagina's hebben een <main> zonder id, of met
    een eigen id (pakketten: top). Zonder id krijgt <main> id="inhoud"; met een eigen id wijst de link daarheen."""
    for naam in sorted(os.listdir(HIER)):
        if not naam.endswith(".html"):
            continue
        pad = os.path.join(HIER, naam)
        t = open(pad, encoding="utf-8").read()
        if 'class="n-skip" href="#inhoud"' not in t or 'id="inhoud"' in t:
            continue
        m = re.search(r'<main(?![^>]*\bid=)([^>]*)>', t)
        if m:
            t = t.replace(m.group(0), '<main id="inhoud"' + m.group(1) + '>', 1)
        else:
            m2 = re.search(r'<main[^>]*\bid="([^"]+)"', t)
            if not m2:
                continue
            t = t.replace('class="n-skip" href="#inhoud"', 'class="n-skip" href="#' + m2.group(1) + '"', 1)
        open(pad, "w", encoding="utf-8").write(t)
        print("  doel voor 'Naar de inhoud':", naam)


def deelplaatje():
    """Meta, WhatsApp en LinkedIn onthouden een deelplaatje op zijn adres. Met een stempel in het adres
    halen ze na een wijziging het nieuwe op (10-12-2026: het oude plaatje noemde nog SEO en SEA)."""
    kaal = f"{DOMEIN}/og-complete-ai.jpg"
    adres = f"{kaal}?v={stempel('og-complete-ai.jpg')}"
    for naam in sorted(os.listdir(HIER)):
        if not naam.endswith(".html"):
            continue
        pad = os.path.join(HIER, naam)
        t = open(pad, encoding="utf-8").read()
        u = re.sub(re.escape(kaal) + r"(\?v=[0-9a-f]+)?", lambda m: adres, t)
        if u != t:
            open(pad, "w", encoding="utf-8").write(u)


if __name__ == "__main__":
    print("Bouw de nieuwe pagina's:")
    startpagina(); oplossingenpagina(); werkwijzepagina(); resultatenpagina(); overonspagina(); scanpagina(); voorbeeldpagina(); barometerpagina(); partnerspagina(); checklistpagina(); beoordelingspagina(); tunnelpagina(); tunnelbedankt()
    klantenapppagina()  # 7-12-2026: in de nieuwe opmaak, dus niet meer via schil_wisselen
    for j in JURIDISCH:
        juridisch(j)
    for h in ("pakketten.html",):
        schil_wisselen(h)
    anker_inhoud()
    deelplaatje()
    print("klaar. stempels:", CSS_V, JS_V, SCAN_V, SCHIL_V)
