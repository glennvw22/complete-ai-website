#!/usr/bin/env python3
"""Genereert klantenapp.html: de vindbare startpagina voor klanten van Complete AI.

Sinds 7-12-2026 staat de pagina in de nieuwe opmaak en wordt hij gebouwd door bouw_nieuw.py
(functie klantenapppagina), samen met de andere nieuwe pagina's. Een gewone bouw
(bouw-paginas.py, bouw_nieuw.py, bouw-sitemap.py) maakt hem dus al. Dit bestand blijft bestaan
zodat het oude commando nog werkt:

    python3 bouw-klantenapp.py

Waarom het verhuisde: de oude versie las de <head> uit bouw-paginas.py en brak toen daar een plek
bij kwam. Hij opende klantenapp.html al voordat de inhoud klaar was, en liet bij die fout een leeg
bestand achter.
"""
import bouw_nieuw

if __name__ == "__main__":
    bouw_nieuw.klantenapppagina()
