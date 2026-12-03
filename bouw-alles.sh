#!/bin/sh
# Bouwt de hele site in de goede volgorde (3-12-2026). Twee rondes, want de zichtbare "Bijgewerkt"-datums komen uit sitemap-stand.json,
# en die wordt pas door bouw-sitemap.py bijgewerkt nadat de pagina's zijn gebouwd.
#   Eerst bedrijf.json verversen als de bedrijfsgegevens veranderd zijn: node gereedschap/bedrijf-ophalen.mjs <deze map>
set -e
cd "$(dirname "$0")"
# Volgorde: eerst de gidsen en dienstpagina's, daarna de nieuwe pagina's (die ook de "Naar de inhoud"-ankers en de kop en voet van de rest zetten).
python3 bouw-paginas.py
python3 bouw_nieuw.py
python3 bouw-sitemap.py
python3 bouw-paginas.py
python3 bouw_nieuw.py
python3 bouw-sitemap.py
python3 seo-poort.py
