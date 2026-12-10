#!/usr/bin/env python3
"""Meldt gewijzigde pagina's van complete-ai.nl aan zoekmachines via IndexNow (3-12-2026).

IndexNow is een open afspraak waarmee een site zoekmachines (Bing, Yandex, Naver, Seznam en andere) laat weten dat een pagina nieuw of
gewijzigd is. Google doet er niet aan mee. Een geslaagde melding betekent alleen "ontvangen", niet "geïndexeerd"
(https://www.indexnow.org/documentation).

Draaien NA de publicatie (de pagina's moeten live staan), in de map van de site:

    python3 indexnow.py            # alleen pagina's waarvan lastmod veranderd is sinds de vorige melding, plus nieuwe pagina's
    python3 indexnow.py --alles    # alle pagina's uit de sitemap
    python3 indexnow.py --droog    # toont alleen wat er gemeld zou worden
    python3 indexnow.py --url=https://complete-ai.nl/oud.html --url=...   # alleen deze adressen (bijvoorbeeld oude pagina's die nu doorverwijzen of weg zijn)

De sleutel is de naam van het enige <32 hexcijfers>.txt-bestand in deze map; het bestand zelf bevat dezelfde sleutel en staat op
https://complete-ai.nl/<sleutel>.txt. Dat bestand hoort daar te blijven staan.
"""
import json, re, sys, urllib.request, urllib.error
from pathlib import Path

MAP = Path(__file__).resolve().parent
HOST = "complete-ai.nl"
ENDPOINT = "https://api.indexnow.org/indexnow"
# Wat al gemeld is, per adres. Vergelijken met origin/main werkte niet: na het publiceren is er geen verschil meer (10-12-2026).
STAND = Path.home() / ".config" / "complete-ai" / "indexnow-stand.json"


def lees_stand():
    try:
        return json.loads(STAND.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def sitemap_datums(tekst):
    return dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", tekst or ""))


def sleutel():
    kandidaten = [p for p in MAP.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem)]
    if len(kandidaten) != 1:
        sys.exit("Verwacht precies één sleutelbestand (<32 hexcijfers>.txt), gevonden: %d" % len(kandidaten))
    s = kandidaten[0].stem
    if kandidaten[0].read_text().strip() != s:
        sys.exit("De inhoud van het sleutelbestand is niet gelijk aan de sleutel in de bestandsnaam.")
    return s


def main():
    droog = "--droog" in sys.argv
    nu = sitemap_datums((MAP / "sitemap.xml").read_text(encoding="utf-8"))
    eigen = [a[len("--url="):] for a in sys.argv if a.startswith("--url=")]
    if eigen:
        fout = [u for u in eigen if not u.startswith(f"https://{HOST}/")]
        if fout:
            sys.exit("Alleen adressen op https://%s/ zijn toegestaan: %s" % (HOST, ", ".join(fout)))
        urls = eigen
    elif "--alles" in sys.argv:
        urls = list(nu)
    else:
        gemeld = lees_stand()
        urls = [u for u, d in nu.items() if gemeld.get(u) != d]
    if not urls:
        print("Niets te melden: geen pagina met een nieuwe lastmod.")
        return
    key = sleutel()
    lading = {"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": urls}
    print(f"{len(urls)} pagina('s):")
    for u in urls:
        print("  ", u)
    if droog:
        print("(droog: niets verstuurd)")
        return
    req = urllib.request.Request(ENDPOINT, data=json.dumps(lading).encode(), method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow antwoordde", r.status, "(200 of 202 = ontvangen)")
        stand = lees_stand()
        stand.update({u: nu[u] for u in urls if u in nu})
        STAND.parent.mkdir(parents=True, exist_ok=True)
        STAND.write_text(json.dumps(stand, indent=1), encoding="utf-8")
    except urllib.error.HTTPError as e:
        print("IndexNow weigerde:", e.code, e.read()[:200].decode("utf-8", "replace"))
        sys.exit(1)


if __name__ == "__main__":
    main()
