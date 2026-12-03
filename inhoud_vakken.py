# -*- coding: utf-8 -*-
"""Drie vakpagina's voor de AI-telefonist (3-12-2026): elektricien, loodgieter, airco-installateur.

Waarom: uit de meting van 3-12-2026 blijkt dat de chatbot met de naam van het vak zoekt zodra de vraag het vak noemt, en dan pagina's kiest met dat vak in
url, titel en kop (research_notes/Genoemd worden in AI chatbots/paginaformaat_geciteerde_bronnen.md, 6.2). Elke pagina heeft eigen inhoud en is geen kopie
van de algemene pagina.

Wat hier staat, is beperkt tot wat al op de live site staat over de AI-telefonist (opnemen, spoed doorschakelen, aanvraag vastleggen, agenda, transcript,
intake, taal) en tot gedrag dat de klant zelf instelt. De vragen per melding zijn voorbeelden van wat in de intake wordt vastgelegd. Geen bedragen, geen
klantnamen, geen verzonnen cijfers, formele u-vorm. Het voorbeeldgesprek is als verzonnen gemarkeerd.

Wordt aan PAGINAS toegevoegd onderaan inhoud_paginas.py."""
from inhoud_kort import proza
from inhoud_koper import bronnen_blok
from inhoud_installatie import tabel, over_blok

ALGEMEEN = "ai-telefonist-installatiebedrijf.html"
SOFTWARE_PAGINA = "software-voor-installatiebedrijven.html"
VAKKEN = {
    "elektricien": ("ai-telefonist-elektricien.html", "elektriciens"),
    "loodgieter": ("ai-telefonist-loodgieter.html", "loodgieters"),
    "airco": ("ai-telefonist-airco-installateur.html", "airco-installateurs"),
}


def _regels():
    return proza("de-regels", "De regels", "Welke regels gelden voor u?",
                 '<p><strong>De beller moet weten dat het een AI is.</strong> Sinds 2 augustus 2026 geldt artikel 50 van de AI-verordening. Een AI-systeem dat rechtstreeks met mensen praat, '
                 'moet zo zijn gebouwd dat de beller weet dat hij met een AI praat, tenzij dat duidelijk is. De AI-telefonist meldt zich daarom als digitale assistent van uw bedrijf. '
                 f'Het volledige overzicht, ook over de AVG en de verwerkersovereenkomst, staat bij <a href="{ALGEMEEN}#de-regels">de regels voor een AI-telefonist</a>.</p>'
                 '<p>Gecontroleerd op 3 december 2026. Dit is uitleg en geen juridisch advies. Twijfelt u over uw situatie, raadpleeg dan een jurist.</p>')


def _beginnen(eerste_vraag):
    return proza("beginnen", "Hoe begint u?", "Van intake tot een telefonist op uw nummer",
                 f'<p><strong>Stap 1, de intake.</strong> In een half uur nemen wij uw situatie door. {eerste_vraag} U hoort daarna hoe uw telefonist klinkt.</p>'
                 '<p><strong>Stap 2, inrichten.</strong> Uw nummer, uw gegevens en uw agenda worden gekoppeld. Een AI-telefonist staat binnen twee weken op uw nummer.</p>'
                 f'<p><strong>Stap 3, meekijken.</strong> De eerste weken kijken wij mee en sturen wij bij. Hoe een aanvraag daarna een offerte wordt, leest u bij <a href="{SOFTWARE_PAGINA}">software voor installatiebedrijven</a>.</p>')


def _andere_vakken(dit):
    links = []
    namen = {"elektricien": "elektriciens", "loodgieter": "loodgieters", "airco": "airco-installateurs"}
    for sleutel, (bestand, _) in VAKKEN.items():
        if sleutel != dit:
            links.append(f'<a href="{bestand}">AI-telefonist voor {namen[sleutel]}</a>')
    return proza("andere-vakken", "Andere vakken", "Werkt u in een ander vak?",
                 f'<p>Elk vak heeft zijn eigen meldingen. Lees ook de pagina voor {links[0]} en de pagina voor {links[1]}. '
                 f'De uitleg voor alle installatievakken samen staat op <a href="{ALGEMEEN}">AI-telefonist voor installatiebedrijven</a>.</p>')


def _bron():
    return bronnen_blok([
        ("Transparency obligations under Article 50 of the AI Act, Europese Commissie",
         "https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act",
         "Gelezen op 3 december 2026. Artikel 50 geldt sinds 2 augustus 2026 en de melding moet bij het begin van het eerste contact komen, tenzij het duidelijk is."),
    ])


SLOT = {
    "slot_kop": "Wilt u horen hoe het klinkt?",
    "slot_tekst": "In een half uur nemen we uw situatie door. U hoort daarna hoe uw telefonist klinkt.",
}

PRIJS_VRAAG = ("Wat kost het en zit ik vast aan een contract?",
               "Op deze site staan geen bedragen. Na de intake volgt binnen één werkdag een voorstel met één vaste prijs. Het abonnement is maandelijks opzegbaar.")
AI_VRAAG = ("Hoort de beller dat het een AI is?",
            f'Ja. Hij meldt zich als digitale assistent van uw bedrijf. Sinds 2 augustus 2026 moet een beller bij het begin van het gesprek weten dat hij met een AI praat, tenzij dat duidelijk is. Lees <a href="#de-regels">welke regels gelden</a>.')
AGENDA_VRAAG = ("Kan hij een afspraak in mijn agenda zetten?",
                "Ja, als u dat toestaat. Afspraken gaan rechtstreeks in uw agenda. Welke afspraken hij mag inplannen, stelt u zelf in.")


# ───────────────────────── Elektricien ─────────────────────────
ELEKTRICIEN = {
 "bestand": VAKKEN["elektricien"][0],
 "soort": "gids",
 "dienst": "AI-telefonist voor elektriciens",
 "titel": "AI-telefonist voor elektriciens | Complete AI",
 "beschrijving": "Een AI-telefonist neemt op als u in een meterkast werkt. Hij houdt een stroomuitval en een laadpaalaanvraag uit elkaar. Lees wat u zelf instelt.",
 "omschrijving": "AI-telefonist voor elektriciens in Nederland en Vlaanderen: neemt op als u niet kunt, legt een stroomuitval, een storing in de groepenkast of een aanvraag voor een laadpaal compleet vast en schakelt spoed volgens uw regels door.",
 "ogen": "Voor elektriciens",
 "h1": 'AI-telefonist voor elektriciens: <span class="glans">storing en aanvraag uit elkaar gehaald</span>.',
 "lead": 'Een AI-telefonist neemt de telefoon van uw elektricienbedrijf op wanneer u dat niet kunt. Hij houdt een stroomuitval, een aardlekschakelaar die blijft uitvallen en een aanvraag voor een laadpaal uit elkaar. Wat u als spoed instelt, gaat direct naar uw mobiel. De rest komt compleet bij u terug.',
 "levertijd": "Leestijd ongeveer 0 minuten",
 "uitkomsten": [
     ("Spoed", "een stroomuitval gaat direct naar uw mobiel, als u dat zo instelt"),
     ("Aanvraag", "naam, adres, werk en termijn komen als bericht bij u binnen"),
     ("Transcript", "van elk gesprek is een transcript terug te lezen"),
 ],
 **SLOT,
 "vragen": [
  ("Wat doet een AI-telefonist bij een stroomuitval?",
   "Hij vraagt of de hele woning of één groep is uitgevallen en of de buren ook zonder stroom zitten. Het antwoord helpt u te beoordelen of het om het net of om de installatie gaat. Of het gesprek direct naar u doorgaat, stelt u zelf in."),
  ("Wat doet hij bij rook, brandlucht of vonken?",
   "Dat is geen oproep voor u en ook niet voor een telefonist. Wij raden aan in de intake vast te leggen dat de beller bij rook, brandlucht of vonken wordt gevraagd 112 te bellen."),
  ("Kan hij een aanvraag voor een laadpaal opnemen?",
   "Ja. Hij legt naam, adres en telefoonnummer vast, of het een woning of een bedrijf is, waar de laadpaal moet komen en of de beller zijn aansluiting kent. De vragen stelt u in de intake zelf vast. U belt daarna terug met alles bij de hand om de offerte te beginnen."),
  ("Geeft hij advies aan de beller, bijvoorbeeld om de groepenkast te resetten?",
   "Nee. Hij geeft geen technisch advies en zegt niet wat de beller aan de installatie moet doen. Hij legt vast wat er aan de hand is en geeft het door volgens uw regels."),
  ("Herkent hij woorden als groepenkast, aardlekschakelaar en omvormer?",
   "In de intake nemen wij met u de woorden door die uw klanten gebruiken. Twijfelt hij, dan legt hij vast wat de beller zegt, en staat dat in het transcript."),
  AGENDA_VRAAG,
  AI_VRAAG,
  PRIJS_VRAAG,
 ],
 "inhoud": (
  proza("het-antwoord", "Het antwoord in het kort", "Wat doet een AI-telefonist voor een elektricien?",
        '<p>Een AI-telefonist neemt de telefoon van uw elektricienbedrijf op wanneer u dat niet kunt, bijvoorbeeld omdat u in een meterkast werkt of op een steiger staat. Hij spreekt Nederlands met de beller en vraagt uit wat er aan de hand is. Naam, adres, aard van de melding en gewenste termijn komen als tekst bij u binnen.</p>'
        '<p>Voor een elektricien telt vooral het verschil tussen een storing en een aanvraag. Een stroomuitval wilt u direct horen. Een aanvraag voor een laadpaal of extra stopcontacten kan wachten, als alle gegevens er maar bij staan. U stelt vooraf in wat u direct wilt horen. De rest legt hij vast als terugbelverzoek met een transcript. '
        f'De uitleg voor alle vakken samen staat op <a href="{ALGEMEEN}">AI-telefonist voor installatiebedrijven</a>.</p>') +
  proza("meldingen", "Meldingen", "Wat belt een klant van een elektricien?",
        '<p>Dit zijn voorbeelden van wat u kunt instellen. In de intake legt u vast welke vragen bij uw bedrijf horen.</p>'
        + tabel(["Melding", "Wat hij vraagt", "Wat u kunt instellen"], [
            ["Geen stroom in de woning of het pand", "Is alles uitgevallen of één groep, zitten de buren ook zonder stroom, sinds wanneer, welk adres en welk telefoonnummer", "Direct doorschakelen naar uw mobiel, of alleen buiten werktijd"],
            ["Aardlekschakelaar of groepsautomaat valt steeds uit", "Welke groep, sinds wanneer, welk apparaat er aanstond en of er iets nat is geworden", "Direct doorschakelen, of vastleggen als terugbelverzoek"],
            ["Brandlucht, rook of vonken", "Geen uitvraag. Wij raden aan dat hij de beller vraagt 112 te bellen", "Dit vastleggen in de intake"],
            ["Storing aan de omvormer van zonnepanelen", "Welke melding of foutcode de omvormer toont, of u de installatie hebt geplaatst en sinds wanneer", "Terugbelverzoek met transcript"],
            ["Aanvraag voor een laadpaal", "Woning of bedrijf, eigen woning of huur, waar de paal moet komen en of de beller zijn aansluiting kent", "Vastleggen als aanvraag, klaar voor de offerte"],
            ["Groepenkast uitbreiden of vervangen", "Wat de aanleiding is, bijvoorbeeld een verbouwing of een nieuw apparaat, en in welk jaar de woning is gebouwd", "Vastleggen als aanvraag, eventueel met een afspraak voor een opname in uw agenda"],
            ["Extra stopcontacten, verlichting of een nieuwe groep", "Welke ruimte, hoeveel punten en de gewenste termijn", "Vastleggen als aanvraag"],
        ], "Meldingen bij een elektricien en wat de AI-telefonist vraagt")) +
  proza("spoed", "Spoed", "Wanneer gaat een gesprek direct naar u?",
        '<p>Bij een elektricien lopen storingen en aanvragen door elkaar. Wat spoed is, bepaalt u. Voor de één is een uitgevallen groep in een woonhuis spoed. Voor de ander alleen een storing in een bedrijfspand.</p>'
        '<p>U kunt de grens leggen op soort melding, op soort klant en op tijdstip. De tabel geeft drie voorbeelden van regels. De regels zijn van u.</p>'
        + tabel(["Regel die u kunt instellen", "Wat er gebeurt", "Wat u ontvangt"], [
            ["Een stroomuitval bij een zakelijke klant is altijd spoed", "Het gesprek gaat direct naar uw mobiel", "Een gesprek, en daarna het transcript"],
            ["Een uitgevallen groep bij een particulier is spoed buiten werktijd", "Buiten werktijd gaat het direct door, tijdens werktijd komt het als terugbelverzoek", "Een gesprek of een bericht, met het transcript"],
            ["Een aanvraag is nooit spoed", "Hij legt alles vast en u belt terug", "Een bericht met alle gegevens"],
        ], "Voorbeelden van spoedregels voor een elektricien")) +
  proza("voorbeelden", "Een gesprek van begin tot eind", "Twee voorbeelden, geen opnames van klanten",
        '<p>Deze voorbeelden zijn verzonnen om te laten zien hoe een gesprek verloopt. Het zijn geen opnames van echte klanten.</p>'
        '<h3>Een aardlekschakelaar die blijft uitvallen</h3>'
        '<p>De beller zegt op vrijdagavond dat de aardlekschakelaar in de meterkast steeds uitvalt. De AI-telefonist meldt zich als digitale assistent van uw bedrijf. Hij vraagt naam, adres en telefoonnummer. Daarna vraagt hij welke groep het is, sinds wanneer het speelt en welk apparaat er aanstond. U hebt ingesteld dat een particulier met een uitgevallen groep buiten werktijd spoed is. Hij schakelt het gesprek direct naar uw mobiel. De gegevens komen als tekst bij u binnen, met het transcript.</p>'
        '<h3>Een laadpaal bij een koopwoning</h3>'
        '<p>De beller wil een laadpaal bij zijn koopwoning. Dat is geen spoed. De AI-telefonist vraagt waar de paal moet komen, of de beller de aansluiting van de woning kent en wanneer hij de paal wil hebben. Alles staat in het bericht. U belt later terug, of er staat al een afspraak voor een opname in uw agenda. Wat is gevraagd, staat in het transcript.</p>') +
  proza("grenzen", "Wat hij niet doet", "Waar de AI-telefonist ophoudt",
        '<p>Een elektricien werkt aan een installatie waar mensen onder spanning kunnen komen. Daarom doet de AI-telefonist een aantal dingen niet:</p>'
        '<ul><li>Hij geeft geen technisch advies en zegt niet wat de beller aan de installatie moet doen.</li>'
        '<li>Hij noemt geen prijzen en doet geen toezeggingen over wanneer u er bent.</li>'
        '<li>Hij beslist niet of een klus doorgaat. Dat doet u.</li>'
        '<li>Hij beoordeelt niet of een situatie gevaarlijk is. Bij rook, brandlucht of vonken hoort de beller 112 te bellen.</li></ul>'
        '<p>Valt een gesprek buiten wat u hebt ingesteld, dan legt hij het vast en geeft hij het aan u door. Past een AI-telefonist nu niet bij uw bedrijf, bijvoorbeeld omdat er weinig gebeld wordt, dan zeggen wij dat in de intake.</p>') +
  _regels() +
  _beginnen("Welke meldingen wilt u altijd zelf horen? Welke vragen stelt hij bij een aanvraag voor een laadpaal of een groepenkast?") +
  _andere_vakken("elektricien") +
  over_blok("Complete AI levert zelf een AI-telefonist. Wij beschrijven daarom hier wat wij doen en noemen geen andere aanbieders.") +
  _bron()),
}


# ───────────────────────── Loodgieter ─────────────────────────
LOODGIETER = {
 "bestand": VAKKEN["loodgieter"][0],
 "soort": "gids",
 "dienst": "AI-telefonist voor loodgieters",
 "titel": "AI-telefonist voor loodgieters | Complete AI",
 "beschrijving": "Een AI-telefonist neemt op als u onder een gootsteen ligt. Water dat niet stopt gaat direct naar u, een badkameraanvraag komt compleet binnen.",
 "omschrijving": "AI-telefonist voor loodgieters in Nederland en Vlaanderen: neemt op als u niet kunt, schakelt een lekkage of gesprongen leiding direct door en legt een verstopping, een storing of een badkameraanvraag compleet vast.",
 "ogen": "Voor loodgieters",
 "h1": 'AI-telefonist voor loodgieters: <span class="glans">water dat niet stopt gaat direct naar u</span>.',
 "lead": 'Een AI-telefonist neemt de telefoon van uw loodgietersbedrijf op wanneer u dat niet kunt. Hij houdt water dat niet stopt en een aanvraag voor een badkamer uit elkaar. Wat u als spoed instelt, gaat direct naar uw mobiel. De rest komt compleet bij u terug.',
 "levertijd": "Leestijd ongeveer 0 minuten",
 "uitkomsten": [
     ("Lekkage", "water dat niet stopt gaat direct naar uw mobiel, als u dat zo instelt"),
     ("Aanvraag", "een badkamer of keuken komt als bericht bij u binnen, klaar voor de offerte"),
     ("Transcript", "van elk gesprek is een transcript terug te lezen"),
 ],
 **SLOT,
 "vragen": [
  ("Wat doet een AI-telefonist bij een lekkage?",
   "Hij vraagt of de hoofdkraan dicht is, waar het water vandaan komt, welk adres het is en hoe de beller bereikbaar is. Water dat niet stopt, staat bij u als spoed en gaat direct naar uw mobiel, als u het zo instelt."),
  ("Kan hij een verstopping van een gewone melding onderscheiden?",
   "Ja, op de vragen die u vastlegt. Stijgt het water of kan het niet weg, dan kunt u instellen dat het spoed is. Loopt een afvoer alleen traag, dan kan het een terugbelverzoek zijn."),
  ("Geeft hij de beller advies om zelf iets te repareren?",
   "Nee. Hij geeft geen technisch advies. Hij vraagt of de hoofdkraan dicht is en legt vast wat de beller zegt."),
  ("Wat doet hij als er bij vorst veel meldingen tegelijk komen?",
   "Elke melding wordt vastgelegd als eigen bericht met naam, adres en aard van de melding. Zo belt u terug in volgorde van dringendheid."),
  ("Kan hij een aanvraag voor een badkamer of keuken opnemen?",
   "Ja. Hij vraagt welke ruimte het is, wat er moet gebeuren, of het om een woning of een bedrijf gaat en wanneer de klant wil beginnen. De vragen stelt u in de intake zelf vast."),
  AGENDA_VRAAG,
  AI_VRAAG,
  PRIJS_VRAAG,
 ],
 "inhoud": (
  proza("het-antwoord", "Het antwoord in het kort", "Wat doet een AI-telefonist voor een loodgieter?",
        '<p>Een AI-telefonist neemt de telefoon van uw loodgietersbedrijf op wanneer u dat niet kunt, bijvoorbeeld omdat u onder een gootsteen ligt of in een kruipruimte werkt. Hij spreekt Nederlands met de beller en vraagt uit wat er aan de hand is. Naam, adres, aard van de melding en gewenste termijn komen als tekst bij u binnen.</p>'
        '<p>Bij een loodgieter beslist de hoeveelheid water. Water dat niet stopt wilt u direct horen. Een druppelende kraan of een aanvraag voor een badkamer kan wachten, als alle gegevens er maar bij staan. U stelt vooraf in wat u direct wilt horen. De rest legt hij vast als terugbelverzoek met een transcript. '
        f'De uitleg voor alle vakken samen staat op <a href="{ALGEMEEN}">AI-telefonist voor installatiebedrijven</a>.</p>') +
  proza("meldingen", "Meldingen", "Wat belt een klant van een loodgieter?",
        '<p>Dit zijn voorbeelden van wat u kunt instellen. In de intake legt u vast welke vragen bij uw bedrijf horen.</p>'
        + tabel(["Melding", "Wat hij vraagt", "Wat u kunt instellen"], [
            ["Lekkage of water dat niet stopt", "Is de hoofdkraan dicht, waar komt het water vandaan, welk adres en hoe bereikt u de beller", "Direct doorschakelen naar uw mobiel"],
            ["Bevroren of gesprongen leiding", "Waar de leiding zit, of het water al is afgesloten en of er schade is aan de woning", "Direct doorschakelen"],
            ["Verstopte afvoer of toilet", "Welk toilet of welke afvoer, of het water stijgt en of het één afvoer is of het hele huis", "Direct doorschakelen als het water niet weg kan, anders een terugbelverzoek"],
            ["Geen warm water", "Alleen warm water of ook verwarming, welk toestel de beller kent en welke melding het toestel toont", "Spoed bij vorst, anders een terugbelverzoek"],
            ["Druppelende kraan of lekkend toilet", "Welke kraan of welk toilet en sinds wanneer", "Vastleggen als terugbelverzoek, eventueel een afspraak in uw agenda"],
            ["Aanvraag voor een badkamer of keuken", "Welke ruimte, wat er moet gebeuren, woning of bedrijf en de gewenste termijn", "Vastleggen als aanvraag, klaar voor de offerte"],
            ["Onderhoud van een toestel of de leidingen", "Welk toestel, wanneer het voor het laatst is nagekeken en in welke periode het uitkomt", "Een afspraak in uw agenda als u dat toestaat"],
        ], "Meldingen bij een loodgieter en wat de AI-telefonist vraagt")) +
  proza("spoed", "Spoed", "Wanneer gaat een gesprek direct naar u?",
        '<p>Een lekkage is niet altijd spoed. Het verschil zit in het water dat blijft stromen. De hoofdkraan is daarbij het eerste wat u wilt weten. De tabel geeft drie voorbeelden van regels die u kunt instellen. De regels zijn van u.</p>'
        + tabel(["Situatie", "Wat hij doet", "Wat u ontvangt"], [
            ["Het water stroomt en de hoofdkraan is niet dicht", "Hij schakelt direct door", "Een gesprek op uw mobiel"],
            ["Het water stroomt, maar de hoofdkraan is dicht", "Hij legt alles vast en schakelt door als u dat zo hebt ingesteld", "Een gesprek of een bericht, met het transcript"],
            ["Het lekt, maar het kan wachten", "Hij legt de gegevens vast", "Een terugbelverzoek"],
        ], "Voorbeelden van spoedregels voor een loodgieter")) +
  proza("vorst", "Bij vorst", "Veel meldingen tegelijk",
        '<p>Bij vorst kunnen meldingen over een bevroren of gesprongen leiding in dezelfde uren binnenkomen. De AI-telefonist legt elke melding vast als eigen bericht, met naam, adres en aard van de melding. Zo hoeft u niemand terug te vragen en belt u terug in volgorde van dringendheid.</p>'
        '<p>Welke meldingen u direct wilt horen, stelt u in. De rest wacht op uw terugbelverzoek.</p>') +
  proza("voorbeelden", "Een gesprek van begin tot eind", "Twee voorbeelden, geen opnames van klanten",
        '<p>Deze voorbeelden zijn verzonnen om te laten zien hoe een gesprek verloopt. Het zijn geen opnames van echte klanten.</p>'
        '<h3>Een gesprongen leiding op zaterdagochtend</h3>'
        '<p>De beller zegt dat er water door het plafond komt. De AI-telefonist meldt zich als digitale assistent van uw bedrijf. Hij vraagt of de hoofdkraan dicht is, welk adres het is en hoe de beller bereikbaar is. De hoofdkraan is niet dicht en het water stopt niet, dus staat het bij u als spoed. Het gesprek gaat direct naar uw mobiel. Naam, adres en aard van de melding komen als tekst bij u binnen, met het transcript.</p>'
        '<h3>Een nieuwe badkamer</h3>'
        '<p>De beller wil zijn badkamer laten vernieuwen. Dat is geen spoed. De AI-telefonist vraagt welke ruimte het is, wat er moet gebeuren en wanneer de beller wil beginnen. Alles staat in het bericht. U belt later terug, of er staat al een afspraak in uw agenda. Wat is gevraagd, staat in het transcript.</p>') +
  proza("grenzen", "Wat hij niet doet", "Waar de AI-telefonist ophoudt",
        '<p>De AI-telefonist doet een aantal dingen niet:</p>'
        '<ul><li>Hij geeft geen technisch advies en zegt niet hoe de beller een leiding of toestel zelf moet repareren.</li>'
        '<li>Hij noemt geen prijzen en doet geen toezeggingen over wanneer u er bent.</li>'
        '<li>Hij beslist niet of een klus doorgaat. Dat doet u.</li>'
        '<li>Hij beoordeelt niet of een situatie gevaarlijk is. Bij direct gevaar hoort de beller 112 te bellen.</li></ul>'
        '<p>Valt een gesprek buiten wat u hebt ingesteld, dan legt hij het vast en geeft hij het aan u door. Past een AI-telefonist nu niet bij uw bedrijf, bijvoorbeeld omdat er weinig gebeld wordt, dan zeggen wij dat in de intake.</p>') +
  _regels() +
  _beginnen("Wanneer is een lekkage voor u spoed? Welke vragen stelt hij bij een aanvraag voor een badkamer?") +
  _andere_vakken("loodgieter") +
  over_blok("Complete AI levert zelf een AI-telefonist. Wij beschrijven daarom hier wat wij doen en noemen geen andere aanbieders.") +
  _bron()),
}


# ───────────────────────── Airco-installateur ─────────────────────────
AIRCO = {
 "bestand": VAKKEN["airco"][0],
 "soort": "gids",
 "dienst": "AI-telefonist voor airco-installateurs",
 "titel": "AI-telefonist voor airco-installateurs | Complete AI",
 "beschrijving": "Een AI-telefonist neemt op als u op een dak staat. Hij houdt een storing, onderhoud en een nieuwe aanvraag uit elkaar. Lees wat u zelf instelt.",
 "omschrijving": "AI-telefonist voor airco-installateurs in Nederland en Vlaanderen: neemt op als u niet kunt, legt een storing, een onderhoudsvraag of een aanvraag voor een nieuwe airco compleet vast en schakelt spoed volgens uw regels door.",
 "ogen": "Voor airco-installateurs",
 "h1": 'AI-telefonist voor airco-installateurs: <span class="glans">ook in de drukte van het seizoen</span>.',
 "lead": 'Een AI-telefonist neemt de telefoon van uw airco-installatiebedrijf op wanneer u dat niet kunt. Hij houdt een storing op een warme dag, een onderhoudsafspraak en een aanvraag voor een nieuwe airco uit elkaar. Wat u als spoed instelt, gaat direct naar uw mobiel. De rest komt compleet bij u terug.',
 "levertijd": "Leestijd ongeveer 0 minuten",
 "uitkomsten": [
     ("Storing", "gaat direct naar uw mobiel, als u dat zo instelt"),
     ("Aanvraag", "ruimtes, oppervlak en termijn komen als bericht bij u binnen"),
     ("Transcript", "van elk gesprek is een transcript terug te lezen"),
 ],
 **SLOT,
 "vragen": [
  ("Wat doet een AI-telefonist bij een storing op een warme dag?",
   "Hij vraagt welk merk en type het is, welke foutcode het binnendeel of de afstandsbediening toont, of de buitenunit draait en of het om een woning of een bedrijfsruimte gaat. Of het gesprek direct naar u doorgaat, stelt u zelf in."),
  ("Kan hij een aanvraag voor een nieuwe airco opnemen?",
   "Ja. Hij vraagt hoeveel ruimtes het zijn, hoe groot ze zijn en op welke verdieping, of het een woning of een bedrijfsruimte is en of de beller eigenaar of huurder is. De vragen stelt u in de intake zelf vast. U belt daarna terug met alles bij de hand om de offerte te beginnen."),
  ("Kiest hij een toestel of bepaalt hij het vermogen?",
   "Nee. Hij kiest geen toestel en bepaalt geen vermogen. Dat doet u, bijvoorbeeld bij de opname. Hij legt de gegevens vast waarmee u dat kunt doen."),
  ("Kan hij onderhoud inplannen?",
   "Ja, als u dat toestaat. Hij vraagt hoeveel toestellen er zijn, welk merk, wanneer het laatst is onderhouden en of er een onderhoudscontract is. De afspraak gaat rechtstreeks in uw agenda."),
  ("Wat doet hij in de drukte van het seizoen?",
   "Elke melding wordt vastgelegd als eigen bericht met alle gegevens. Zo kunt u opvolgen in volgorde van dringendheid."),
  AI_VRAAG,
  ("Werkt het ook voor een airco-installateur in Vlaanderen?",
   "Ja. Wij werken voor bedrijven in Nederland en Vlaanderen. De AI-telefonist spreekt Nederlands, en waar nodig Vlaams, Frans en Engels."),
  PRIJS_VRAAG,
 ],
 "inhoud": (
  proza("het-antwoord", "Het antwoord in het kort", "Wat doet een AI-telefonist voor een airco-installateur?",
        '<p>Een AI-telefonist neemt de telefoon van uw airco-installatiebedrijf op wanneer u dat niet kunt, bijvoorbeeld omdat u op een dak staat of een buitenunit plaatst. Hij spreekt Nederlands met de beller en vraagt uit wat er aan de hand is. Naam, adres, aard van de melding en gewenste termijn komen als tekst bij u binnen.</p>'
        '<p>Bij een airco komen de meldingen in het seizoen in dezelfde dagen binnen. Een storing wilt u direct horen. Een aanvraag voor een nieuwe airco of een onderhoudsvraag kan wachten, als alle gegevens er maar bij staan. U stelt vooraf in wat u direct wilt horen. De rest legt hij vast als terugbelverzoek met een transcript. '
        f'De uitleg voor alle vakken samen staat op <a href="{ALGEMEEN}">AI-telefonist voor installatiebedrijven</a>.</p>') +
  proza("meldingen", "Meldingen", "Wat belt een klant van een airco-installateur?",
        '<p>Dit zijn voorbeelden van wat u kunt instellen. In de intake legt u vast welke vragen bij uw bedrijf horen.</p>'
        + tabel(["Melding", "Wat hij vraagt", "Wat u kunt instellen"], [
            ["Storing op een warme dag", "Welk merk en type, welke foutcode het binnendeel of de afstandsbediening toont, of de buitenunit draait en of het een woning of bedrijfsruimte is", "Direct doorschakelen, bijvoorbeeld voor een bedrijfsruimte, anders een terugbelverzoek"],
            ["Water lekt uit het binnendeel", "Welk binnendeel, sinds wanneer, hoeveel water en of het toestel is uitgezet", "Een terugbelverzoek, of direct doorschakelen als u dat zo instelt"],
            ["Onderhoud van bestaande airco's", "Hoeveel toestellen, welk merk, wanneer het laatst is onderhouden en of er een onderhoudscontract is", "Een afspraak in uw agenda als u dat toestaat"],
            ["Aanvraag voor één of meer airco's", "Hoeveel ruimtes, welk oppervlak en welke verdieping, woning of bedrijfsruimte en eigen pand of huur", "Vastleggen als aanvraag, klaar voor de offerte"],
            ["Vraag van een bestaande klant", "Welke installatie en wat de vraag is", "Een terugbelverzoek met het transcript"],
        ], "Meldingen bij een airco-installateur en wat de AI-telefonist vraagt")) +
  proza("aanvraag", "De aanvraag", "Wat legt hij vast bij een aanvraag voor een nieuwe airco?",
        '<p>Een offerte voor een airco begint bij de ruimtes. Daarom vraagt de AI-telefonist naar de gegevens in de tabel. Wat u precies wilt weten, legt u in de intake vast. Hij kiest geen toestel en bepaalt geen vermogen. Dat doet u.</p>'
        + tabel(["Gegeven", "Waarom het ertoe doet"], [
            ["Aantal ruimtes", "Het bepaalt of het om één toestel gaat of om een systeem met meer binnendelen"],
            ["Oppervlak en verdieping van elke ruimte", "Het helpt u bij een eerste inschatting van wat er nodig is"],
            ["Woning of bedrijfsruimte", "Het werk en de planning verschillen"],
            ["Eigen pand of huur", "Bij huur kan toestemming van de verhuurder nodig zijn"],
            ["Bestaande aansluiting of leidingwerk", "Het laat u beslissen of u eerst een opname wilt"],
            ["Gewenste termijn", "Zo ziet u of het binnen het seizoen kan"],
        ], "Gegevens die de AI-telefonist vastlegt bij een aanvraag voor een airco")) +
  proza("spoed", "Spoed", "Wanneer gaat een gesprek direct naar u?",
        '<p>Een storing aan een airco is voor een woning iets anders dan voor een bedrijfsruimte. Wat spoed is, bepaalt u. U kunt de grens leggen op soort melding, op soort klant en op tijdstip. De tabel geeft drie voorbeelden van regels. De regels zijn van u.</p>'
        + tabel(["Regel die u kunt instellen", "Wat er gebeurt", "Wat u ontvangt"], [
            ["Een storing in een bedrijfsruimte is altijd spoed", "Het gesprek gaat direct naar uw mobiel", "Een gesprek, en daarna het transcript"],
            ["Een storing bij een particulier is een terugbelverzoek", "Hij legt alles vast en u belt terug", "Een bericht met alle gegevens"],
            ["Een aanvraag is nooit spoed", "Hij legt alles vast en u belt terug", "Een bericht met alle gegevens"],
        ], "Voorbeelden van spoedregels voor een airco-installateur")) +
  proza("seizoen", "In het seizoen", "De eerste warme week",
        '<p>In het seizoen bellen klanten in dezelfde dagen met een storing, een aanvraag en een vraag over onderhoud. De AI-telefonist legt elke melding vast als eigen bericht. Zo hoeft u niemand terug te vragen en kunt u opvolgen in volgorde van dringendheid.</p>'
        f'<p>Hoe een aanvraag daarna een offerte wordt, leest u bij <a href="{SOFTWARE_PAGINA}">software voor installatiebedrijven</a>.</p>') +
  proza("voorbeelden", "Een gesprek van begin tot eind", "Twee voorbeelden, geen opnames van klanten",
        '<p>Deze voorbeelden zijn verzonnen om te laten zien hoe een gesprek verloopt. Het zijn geen opnames van echte klanten.</p>'
        '<h3>Een storing in een bedrijfsruimte</h3>'
        '<p>De beller zegt dat de airco in zijn kantoor niet meer koelt. De AI-telefonist meldt zich als digitale assistent van uw bedrijf. Hij vraagt naam, adres en telefoonnummer, welk merk het is en welke foutcode het binnendeel toont. U hebt ingesteld dat een storing in een bedrijfsruimte spoed is. Hij schakelt het gesprek direct naar uw mobiel. De gegevens komen als tekst bij u binnen, met het transcript.</p>'
        '<h3>Een aanvraag voor drie slaapkamers</h3>'
        '<p>De beller wil in drie slaapkamers een airco. Dat is geen spoed. De AI-telefonist vraagt hoe groot de kamers zijn, op welke verdieping ze liggen, of het een eigen woning is en wanneer hij wil beginnen. Alles staat in het bericht. U belt later terug, of er staat al een afspraak voor een opname in uw agenda. Wat is gevraagd, staat in het transcript.</p>') +
  proza("grenzen", "Wat hij niet doet", "Waar de AI-telefonist ophoudt",
        '<p>De AI-telefonist doet een aantal dingen niet:</p>'
        '<ul><li>Hij geeft geen technisch advies en zegt niet wat de beller aan een toestel moet doen.</li>'
        '<li>Hij kiest geen toestel en bepaalt geen vermogen.</li>'
        '<li>Hij noemt geen prijzen en doet geen toezeggingen over wanneer u er bent.</li>'
        '<li>Hij beslist niet of een klus doorgaat. Dat doet u.</li></ul>'
        '<p>Valt een gesprek buiten wat u hebt ingesteld, dan legt hij het vast en geeft hij het aan u door. Past een AI-telefonist nu niet bij uw bedrijf, bijvoorbeeld omdat er weinig gebeld wordt, dan zeggen wij dat in de intake.</p>') +
  _regels() +
  _beginnen("Welke storingen wilt u altijd zelf horen? Welke gegevens wilt u bij een aanvraag voor een nieuwe airco?") +
  _andere_vakken("airco") +
  over_blok("Complete AI levert zelf een AI-telefonist. Wij beschrijven daarom hier wat wij doen en noemen geen andere aanbieders.") +
  _bron()),
}

VAKPAGINAS = [ELEKTRICIEN, LOODGIETER, AIRCO]
