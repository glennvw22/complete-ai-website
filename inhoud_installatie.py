# -*- coding: utf-8 -*-
"""Drie pagina's voor installatiebedrijven (3-12-2026), op de vragen waarmee kopers en chatbots zoeken:
  1. AI-telefonist voor installatiebedrijven            (ai-telefonist-installatiebedrijf.html)
  2. Software voor installatiebedrijven                 (software-voor-installatiebedrijven.html)
  3. Acht vragen voor u een AI-telefonist kiest         (acht-vragen-ai-telefonist-kiezen.html)

Waarom deze vorm: uit de meting van 3-12-2026 (seo/metingen/ai-zichtbaarheid/2026-12-03) en de analyse in
research_notes/Genoemd worden in AI chatbots/paginaformaat_geciteerde_bronnen.md blijkt dat de pagina's die chatbots het vaakst gebruiken één vraag
beantwoorden, het antwoord in de eerste alinea hebben, een tabel en een FAQ bevatten, een datum, een auteur en bronnen tonen en de vraag
letterlijk in url, titel en kop hebben.

Wat hier staat is beperkt tot wat al op de live site staat (AI-telefonist, ai-voor-bouw-en-installatie, oplossingen, voorbeeld) en tot feiten
uit bronnen die op 3-12-2026 zelf zijn gelezen (zie de bronblokken). Geen bedragen, geen percentages van ons, geen klantnamen, formele u-vorm,
geen verzonnen cijfers. Op de softwarepagina komt de AI-telefonist niet voor (werkafspraak 5-10-2026).

Wordt aan PAGINAS toegevoegd onderaan inhoud_paginas.py."""
from inhoud_kort import proza
from inhoud_koper import bronnen_blok
from bouw_nieuw import BEDRIJF, KVK, BTW_ID


def tabel(kolommen, rijen, label):
    """Echte html-tabel. Elke cel krijgt data-label met de kolomnaam, zodat de tabel op een telefoon als gestapelde regels kan worden getoond (stijl.css)."""
    kop = "".join(f"<th>{k}</th>" for k in kolommen)
    body = "".join("<tr>" + "".join(f'<td data-label="{kolommen[i]}">{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rijen)
    return (f'<div class="tabelwrap"><table aria-label="{label}"><thead><tr>{kop}</tr></thead>'
            f"<tbody>{body}</tbody></table></div>")


def over_blok(onderwerp):
    return proza("over-complete-ai", "Over Complete AI", "Wie dit schreef en wie erachter zit",
                 f'<p>Deze pagina is geschreven door Glenn van Wijngaarden, oprichter van Complete AI. Complete AI is de naam waaronder '
                 f'{BEDRIJF["officiele_naam"]} werkt, een {BEDRIJF["rechtsvorm"].lower()} met KvK-nummer {KVK} en btw-identificatienummer {BTW_ID}. '
                 f'{onderwerp} Meer over het bedrijf staat op <a href="over-ons.html">over ons</a>.</p>')


# ───────────────────────── 1. AI-telefonist voor installatiebedrijven ─────────────────────────
TELEFONIST = {
 "bestand": "ai-telefonist-installatiebedrijf.html",
 "soort": "gids",
 "dienst": "AI-telefonist voor installatiebedrijven",
 "titel": "AI-telefonist voor installatiebedrijven | Complete AI",
 "beschrijving": "Een AI-telefonist neemt op als u op de klus staat. Spoed gaat direct naar u door, de rest komt als aanvraag binnen. Lees wat hij doet en wat u zelf bepaalt.",
 "omschrijving": "AI-telefonist voor installatiebedrijven in Nederland en Vlaanderen: neemt op als u niet kunt, schakelt spoed direct door en legt een gewone aanvraag compleet vast. Wat hij doet, wat u instelt en welke regels gelden.",
 "ogen": "Voor installatiebedrijven",
 "h1": 'AI-telefonist voor installatiebedrijven: <span class="glans">spoed gaat direct naar u door</span>.',
 "lead": 'Een AI-telefonist neemt de telefoon van uw installatiebedrijf op wanneer u dat niet kunt. Hij vraagt uit wat er aan de hand is en herkent spoed volgens de regels die u zelf instelt. Spoed gaat direct naar u door. Een gewone aanvraag komt compleet bij u terug.',
 "levertijd": "Leestijd ongeveer 0 minuten",
 "uitkomsten": [
     ("Eigen nummer", "de AI-telefonist neemt op uw eigen nummer op"),
     ("Spoed", "gaat direct naar uw mobiel, volgens uw regels"),
     ("Transcript", "van elk gesprek is een transcript terug te lezen"),
 ],
 "slot_kop": "Wilt u horen hoe het klinkt?",
 "slot_tekst": "In een half uur nemen we uw situatie door. U hoort daarna hoe uw telefonist klinkt.",
 "vragen": [
  ("Neemt de AI-telefonist altijd op, of alleen als ik niet opneem?",
   "Hij neemt op uw eigen nummer op, buiten openingstijden en tijdens drukte. Wanneer hij opneemt, stelt u in de intake vast."),
  ("Kan ik mijn eigen telefoonnummer houden?",
   "Ja. De AI-telefonist werkt op uw eigen nummer. Uw klanten bellen dus hetzelfde nummer als altijd."),
  ("Hoort de beller dat het een AI is?",
   'Ja. Hij meldt zich als digitale assistent van uw bedrijf. Sinds 2 augustus 2026 moet een beller bij het begin van het gesprek weten dat hij met een AI praat, tenzij dat duidelijk is. Lees <a href="#de-regels">welke regels gelden</a>.'),
  ("Wat gebeurt er als hij iets niet begrijpt of verkeerd doet?",
   "U bepaalt vooraf wat hij zelfstandig afhandelt en wat altijd naar u gaat. Van elk gesprek is een transcript terug te lezen, en de eerste weken kijken wij mee en sturen wij bij."),
  ("Kan hij een afspraak in mijn agenda zetten?",
   "Ja. Afspraken gaan rechtstreeks in uw agenda. Welke afspraken hij mag inplannen, stelt u zelf in."),
  ("Wat gebeurt er met de gesprekken en wie ziet ze?",
   "Een gesprek bevat persoonsgegevens. Daarom leggen wij vóór de start een verwerkersovereenkomst vast, zoals de AVG voorschrijft. Uw gegevens blijven van u en worden nooit doorverkocht."),
  ("Werkt het in Nederland en in Vlaanderen?",
   "Ja. Wij werken voor bedrijven in Nederland en Vlaanderen. De AI-telefonist spreekt Nederlands, en waar nodig Vlaams, Frans en Engels."),
  ("Past het bij een klein installatiebedrijf of een eenmanszaak?",
   'Dat hangt niet af van de grootte, maar van uw oproepen. Mist u gesprekken terwijl u werkt, dan is dit de moeite van het bespreken waard. Rekent u liever eerst na wat een gemiste oproep kost, gebruik dan de <a href="gemiste-oproepen-berekenen.html">rekentool voor gemiste oproepen</a>.'),
  ("Vervangt hij mijn kantoorpersoneel?",
   "Nee. Hij neemt de telefoon op als niemand kan opnemen. Het werk van uw mensen blijft."),
  ("Wat kost een AI-telefonist en zit ik vast aan een contract?",
   "Op deze site staan geen bedragen. Na de intake volgt binnen één werkdag een voorstel met één vaste prijs. Het abonnement is maandelijks opzegbaar."),
 ],
 "inhoud": (
  proza("het-antwoord", "Het antwoord in het kort", "Wat doet een AI-telefonist voor installateurs en installatiebedrijven?",
        '<p>Een AI-telefonist neemt de telefoon van uw installatiebedrijf op wanneer u dat niet kunt, bijvoorbeeld omdat u op een dak staat of onder een ketel ligt. Hij spreekt Nederlands met de beller en vraagt uit wat er aan de hand is. Naam, adres, aard van het werk en gewenste termijn komen als tekst bij u binnen.</p>'
        '<p>Hij herkent spoed volgens de regels die u vooraf instelt. Spoed schakelt hij direct naar u door. Een gewone aanvraag komt compleet bij u terug en een afspraak kan rechtstreeks in uw agenda. Van elk gesprek is een transcript terug te lezen. Andere namen voor hetzelfde zijn AI-receptionist, virtuele receptionist en AI-telefoniste. Een algemene uitleg staat op de pagina <a href="ai-telefonist.html">AI-telefonist</a>.</p>') +
  proza("spoed", "Spoed", "Wat gebeurt er bij spoed?",
        '<p>U bepaalt vooraf welke situaties spoed zijn, bijvoorbeeld een lekkage of een storing zonder warmte. Hoort de AI-telefonist zo\'n situatie, dan schakelt hij het gesprek direct naar uw mobiel door. Alles wat kan wachten, legt hij vast als terugbelverzoek met een transcript.</p>'
        '<p>Wat spoed is, verschilt per bedrijf. Een storing aan de cv is in de zomer iets anders dan bij vorst. Daarom stelt u dat zelf in en nemen wij het door tijdens de intake. De tabel laat zien hoe u het kunt instellen. De regels zijn van u.</p>'
        + tabel(["Soort oproep", "Wat de AI-telefonist doet", "Wat u ontvangt"], [
            ["Storing zonder verwarming of warm water", "Stelt de vragen die u hebt vastgelegd en schakelt door als u dit als spoed hebt ingesteld", "Een gesprek op uw mobiel, en daarna het transcript"],
            ["Lekkage of water dat niet stopt", "Herkent het als spoed en schakelt direct door", "Een gesprek op uw mobiel, en daarna het transcript"],
            ["Stroomuitval of een storing in de elektra", "Schakelt door als u dit als spoed hebt ingesteld", "Een gesprek op uw mobiel, en daarna het transcript"],
            ["Gewone aanvraag of vraag om een offerte", "Legt naam, adres, aard van het werk en gewenste termijn vast", "Een bericht met alle gegevens, klaar om op te volgen"],
            ["Afspraak van een bestaande klant", "Plant de afspraak in uw agenda als u dat hebt toegestaan", "Een afspraak in uw agenda"],
            ["Verkoper of ongewenst gesprek", "Filtert het eruit", "Niets, u wordt niet gestoord"],
        ], "Wat een AI-telefonist per soort oproep doet")) +
  proza("voorbeelden", "Een gesprek van begin tot eind", "Drie voorbeelden, geen opnames van klanten",
        '<p>Deze voorbeelden zijn verzonnen om te laten zien hoe een gesprek verloopt. Het zijn geen opnames van echte klanten. De vragen die hij stelt, volgen uit wat u in de intake vastlegt.</p>'
        '<h3>Een storing aan de cv op zondagavond</h3>'
        '<p>De beller zegt dat de ketel is uitgevallen en dat het buiten vriest. De AI-telefonist meldt zich als digitale assistent van uw bedrijf. Hij vraagt naam, adres en telefoonnummer, en de vragen over de ketel die u hebt vastgelegd. U hebt ingesteld dat geen verwarming bij vorst spoed is. Hij schakelt het gesprek direct naar uw mobiel. Naam, adres en aard van het werk komen als tekst bij u binnen, met het transcript.</p>'
        '<h3>Een lekkage</h3>'
        '<p>De beller zegt dat er water door het plafond komt. De AI-telefonist vraagt of de hoofdkraan dicht is, welk adres het is en hoe de beller bereikbaar is. Water dat niet stopt, staat bij u als spoed. Het gesprek gaat direct door.</p>'
        '<h3>Een aanvraag voor een warmtepomp</h3>'
        '<p>De beller wil een offerte. Dat is geen spoed. De AI-telefonist vraagt naar de woning, het werk en de gewenste termijn, en legt alles vast. U belt later terug, of er staat al een afspraak in uw agenda. Er is niets te achterhalen. Wat is gevraagd, staat in het bericht.</p>') +
  proza("per-vak", "Per vak", "Waar gaat het bij uw vak over?",
        '<p>Elk installatievak heeft zijn eigen oproepen. Dit zijn voorbeelden van wat u kunt instellen. In de intake legt u vast welke vragen bij uw bedrijf horen.</p>'
        '<h3>Cv en warmtepomp</h3><p>Een storing, geen warm water en een afspraak voor onderhoud. U bepaalt of een storing bij vorst spoed is, en of een onderhoudsafspraak direct in de agenda mag.</p>'
        '<h3>Loodgieter en sanitair</h3><p>Een lekkage, een verstopping en een aanvraag voor een badkamer. Het verschil tussen water dat niet stopt en een offerte is het verschil tussen doorschakelen en vastleggen. Lees de pagina <a href="ai-telefonist-loodgieter.html">AI-telefonist voor loodgieters</a>.</p>'
        '<h3>Elektra</h3><p>Een stroomuitval, een storing in de groepenkast en een aanvraag voor een laadpaal. U legt vast welke melding u altijd zelf wilt horen. Lees de pagina <a href="ai-telefonist-elektricien.html">AI-telefonist voor elektriciens</a>.</p>'
        '<h3>Airco en ventilatie</h3><p>Een storing op een warme dag, onderhoud en een aanvraag voor een nieuwe installatie. In het seizoen komen de aanvragen tegelijk binnen. Dan legt hij ze één voor één vast. Lees de pagina <a href="ai-telefonist-airco-installateur.html">AI-telefonist voor airco-installateurs</a>.</p>'
        '<h3>Zonnepanelen en laadpalen</h3><p>Een melding van de omvormer, vragen over een bestaande installatie en aanvragen voor een offerte. Een aanvraag komt compleet bij u terug, zodat u kunt beginnen met de offerte.</p>') +
  proza("zelf-bepalen", "Wat u zelf bepaalt", "Wat u instelt en wat altijd naar u gaat",
        '<p>De AI-telefonist doet wat u hebt vastgelegd. In de intake legt u vast:</p>'
        '<ul><li>wat hij zelfstandig mag afhandelen en wat altijd naar u gaat.</li><li>welke situaties spoed zijn en naar wie het gesprek gaat.</li><li>welke vragen hij stelt bij een aanvraag.</li><li>wanneer hij opneemt, buiten openingstijden en tijdens drukte.</li><li>in welke taal hij spreekt: Nederlands, en waar nodig Vlaams, Frans en Engels.</li><li>welke afspraken hij in uw agenda mag zetten.</li></ul>'
        '<p>Alles waarvan u hebt bepaald dat het naar u gaat, gaat naar u. Past een AI-telefonist nu niet bij uw bedrijf, bijvoorbeeld omdat er weinig gebeld wordt, dan zeggen wij dat in de intake.</p>') +
  proza("de-regels", "De regels", "Welke regels gelden voor u?",
        '<p><strong>De beller moet weten dat het een AI is.</strong> Sinds 2 augustus 2026 geldt artikel 50 van de AI-verordening. Een AI-systeem dat rechtstreeks met mensen praat, moet zo zijn gebouwd dat de beller weet dat hij met een AI praat, tenzij dat duidelijk is. Volgens de Europese Commissie moet de melding bij het begin van het eerste contact komen, op een duidelijke manier. De AI-telefonist meldt zich daarom als digitale assistent van uw bedrijf.</p>'
        '<p><strong>Een gesprek bevat persoonsgegevens.</strong> Maakt u gebruik van een verwerker, dan eist de AVG een schriftelijke verwerkersovereenkomst (artikel 28, derde lid). Dat staat op de pagina van de Autoriteit Persoonsgegevens. Complete AI legt die overeenkomst vast vóór de start. De overeenkomst regelt onder meer het gebruik van subverwerkers en de beveiliging.</p>'
        '<p>Gecontroleerd op 3 december 2026. Dit is uitleg en geen juridisch advies. Twijfelt u over uw situatie, raadpleeg dan een jurist.</p>') +
  proza("prijs", "Kosten", "Waaruit bestaat de prijs, en waar let u op?",
        '<p>Op deze site staan geen bedragen. Een prijs hangt af van uw situatie en van wat u laat inrichten. Na de intake volgt binnen één werkdag een voorstel met één vaste prijs. Het abonnement is maandelijks opzegbaar. Vraagt u bij elke aanbieder naar dezelfde posten, dan kunt u de voorstellen met elkaar vergelijken.</p>'
        + tabel(["Kostenpost", "Wat het is", "Waarom het ertoe doet"], [
            ["Eenmalige start", "Het inrichten op uw diensten, uw nummer en uw agenda", "Dit is het deel dat u betaalt voordat het gebruik begint"],
            ["Maandbedrag", "Het vaste bedrag per maand", "Dit bepaalt uw vaste lasten"],
            ["Belminuten of gesprekken", "Wat in het maandbedrag zit", "Een drukke maand kan duurder uitvallen dan een stille maand"],
            ["Extra minuten", "Wat u betaalt boven de bundel", "Vraag naar de prijs in uw drukste maand"],
            ["Btw", "Of het bedrag exclusief of inclusief btw is", "Zo vergelijkt u gelijke bedragen"],
            ["Opzegtermijn", "Hoe snel u kunt stoppen", "Zo houdt u de controle"],
            ["Koppelingen", "Bijvoorbeeld uw agenda of WhatsApp", "Niet elke koppeling zit in elk pakket"],
        ], "Waaruit de prijs van een AI-telefonist bestaat") +
        '<p>Wilt u eerst weten wat een gemiste oproep u kost, rekent u dat dan na met uw eigen cijfers in de <a href="gemiste-oproepen-berekenen.html">rekentool voor gemiste oproepen</a>.</p>') +
  proza("vergelijking", "Vergelijking", "AI-telefonist, voicemail, antwoordservice of een eigen kracht?",
        '<p>Er zijn vier manieren om de telefoon op te vangen. Ze lossen niet hetzelfde op. De tabel zet ze naast elkaar.</p>'
        + tabel(["", "Voicemail", "Antwoordservice met mensen", "Eigen kantoorkracht", "AI-telefonist"], [
            ["Buiten kantooruren bereikbaar", "De beller laat een bericht achter", "Afhankelijk van de afspraak", "Alleen in werktijd", "Ja, ook in het weekend en op feestdagen"],
            ["Spoed direct doorzetten", "Nee, u luistert het later af", "Alleen als dat is afgesproken", "Ja", "Ja, volgens uw regels"],
            ["Kent uw diensten en regels", "Nee", "Via een briefing", "Ja", "Ja, na de intake"],
            ["Zet een afspraak in uw agenda", "Nee", "Alleen als dat is afgesproken", "Ja", "Ja, als u dat toestaat"],
            ["Gesprek terug te lezen", "U luistert het terug", "Afhankelijk van de afspraak", "Alleen als iemand het noteert", "Ja, als transcript"],
            ["Waar een mens beter is", "Niet van toepassing", "Gevoelige of ingewikkelde gesprekken", "Gevoelige gesprekken en inschatten", "Een gesprek waarin iemand een oordeel of geruststelling nodig heeft"],
        ], "Vier manieren om de telefoon op te vangen") +
        '<p>Bij weinig oproepen volstaat een voicemail. Staat u veel op een dak of in een kruipruimte, dan loopt het anders. Wilt u ook weten hoe u een aanbieder kiest, lees dan <a href="acht-vragen-ai-telefonist-kiezen.html">acht vragen voor u een AI-telefonist kiest</a>.</p>') +
  proza("beginnen", "Hoe begint u?", "Van intake tot een telefonist op uw nummer",
        '<p><strong>Stap 1, de intake.</strong> In een half uur nemen wij uw situatie door. Wat mag hij zelfstandig afhandelen, en wat gaat altijd naar u? U hoort daarna hoe uw telefonist klinkt.</p>'
        '<p><strong>Stap 2, inrichten.</strong> Uw nummer, uw gegevens en uw agenda worden gekoppeld. Een AI-telefonist staat binnen twee weken op uw nummer.</p>'
        '<p><strong>Stap 3, meekijken.</strong> De eerste weken kijken wij mee en sturen wij bij. Daarna weet u wat hij voor uw bedrijf doet. Zoekt u software voor offertes, werkbonnen en facturen, kijk dan bij <a href="ai-voor-bouw-en-installatie.html">AI voor bouw en installatie</a>.</p>') +
  over_blok("Complete AI levert zelf een AI-telefonist. Wij beschrijven daarom hier wat wij doen en noemen geen andere aanbieders.") +
  bronnen_blok([
   ("Transparency obligations under Article 50 of the AI Act, Europese Commissie", "https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act",
    "Gelezen op 3 december 2026. Artikel 50 geldt sinds 2 augustus 2026 en de melding moet bij het begin van het eerste contact komen, tenzij het duidelijk is."),
   ("Artikel 50 van de AI-verordening, tekst", "https://artificialintelligenceact.eu/article/50/",
    "Gelezen op 3 december 2026. De tekst van artikel 50, eerste lid."),
   ("Verwerkersovereenkomst, Autoriteit Persoonsgegevens", "https://www.autoriteitpersoonsgegevens.nl/themas/basis-avg/avg-algemeen/verwerkersovereenkomst",
    "Gelezen op 3 december 2026. Een verwerkersovereenkomst is verplicht (artikel 28, derde lid, AVG)."),
  ])),
}


# ───────────────────────── 2. Software voor installatiebedrijven ─────────────────────────
SOFTWARE = {
 "bestand": "software-voor-installatiebedrijven.html",
 "soort": "gids",
 "verder_zonder": ("ai-telefonist.html", "ai-telefonist-installatiebedrijf.html"),   # werkafspraak 5-10-2026: over de klantenapp geen AI-telefonist noemen
 "dienst": "Software voor installatiebedrijven",
 "titel": "Software voor installatiebedrijven | Complete AI",
 "beschrijving": "Eén app voor de offertes, werkbonnen, planning en facturen van uw installatiebedrijf, in Nederland en Vlaanderen. Probeer een voorbeeld op naam.",
 "omschrijving": "Software voor installatiebedrijven in Nederland en Vlaanderen: aanvraag, offerte, planning, werkbon en factuur in één app, met de eigen prijzen van het bedrijf. Wat erin zit, hoe u kiest en hoe u begint.",
 "ogen": "Voor installatiebedrijven",
 "h1": 'Software voor installatiebedrijven: <span class="glans">van offerte tot factuur</span>.',
 "lead": 'Software voor een installatiebedrijf brengt uw aanvragen, offertes, planning, werkbonnen en facturen samen in één app. Uw prijzen en oude offertes vormen een prijsboek. Daarmee rekent de app uit wat een klus kost, en u kijkt na voordat er iets de deur uitgaat.',
 "levertijd": "Leestijd ongeveer 0 minuten",
 "uitkomsten": [
     ("Eén app", "aanvraag, offerte, planning, werkbon en factuur"),
     ("Uw prijzen", "uw prijsboek en uw oude offertes zijn het uitgangspunt"),
     ("Uw akkoord", "er gaat niets de deur uit zonder dat u het wilt"),
 ],
 "slot_kop": "Bekijk het eerst met uw eigen bedrijfsnaam",
 "slot_tekst": "Vul uw bedrijfsnaam in en bekijk een werkend voorbeeld. U hoeft niets te installeren en geen gegevens achter te laten.",
 "vragen": [
  ("Wat is software voor een installatiebedrijf?",
   "Een app waarin u een aanvraag omzet in een offerte, een klus plant, een werkbon meegeeft en de factuur maakt. Alles staat op één plek, zodat niemand dezelfde gegevens twee keer hoeft over te typen."),
  ("Wat kost het?",
   "Op deze site staan geen bedragen. De prijs hangt af van de onderdelen die u kiest en de koppelingen die nodig zijn. Na de intake volgt binnen één werkdag een voorstel met één vaste prijs. Vraag elke leverancier om de eenmalige kosten, de kosten per gebruiker en per onderdeel, en of btw erbij staat."),
  ("Past het bij een eenmanszaak of een klein bedrijf?",
   "Ja, zolang u per klus een offerte maakt. Werkt u met vaste prijzen zonder offerte, dan levert dit weinig op. Dat zeggen wij dan in de intake."),
  ("Werkt het in Nederland en in Vlaanderen?",
   "Ja. De app houdt rekening met de regels van beide landen voor btw, verplichte teksten op de factuur en de controle voordat een factuur wordt vastgelegd."),
  ("Kan ik mijn eigen prijzen en offertes houden?",
   "Ja. Uw prijzen en uw oude offertes vormen het prijsboek. Daarmee rekent de app materiaal en uren door, zoals u dat zelf zou doen."),
  ("Moet ik mijn boekhouding vervangen?",
   "Nee. Waar uw boekhouding het toelaat, koppelen wij direct. Anders automatiseren wij de stappen eromheen."),
  ("Kunnen mijn klanten zelf iets zien?",
   "Ja, in het klantportaal. Uw klanten loggen in en zien hun eigen offerte, afspraak en dossier. U bepaalt wat u deelt."),
  ("Hoe snel kan ik beginnen?",
   "Na de intake volgt binnen één werkdag een voorstel. De eerste onderdelen, zoals offertes, urenregistratie, facturatie en herinneringen, staan binnen enkele werkdagen."),
 ],
 "inhoud": (
  proza("het-antwoord", "Het antwoord in het kort", "Wat is software voor een installatiebedrijf?",
        '<p>Software voor een installatiebedrijf brengt uw aanvragen, offertes, planning, werkbonnen en facturen samen in één app. Een aanvraag per mail of formulier wordt direct een lead met alle gegevens. Uit uw prijzen en oude offertes ontstaat een prijsboek, en daarmee rekent de app materiaal en uren door. U kijkt na en verstuurt. De klant tekent online. Daarna staat de klus in uw agenda, krijgt uw monteur een werkbon en volgt de factuur.</p>'
        '<p>Complete AI bouwt dit als klantenapp, op uw eigen gegevens en naast wat u al gebruikt. Wilt u het zien, dan <a href="voorbeeld.html">bekijkt u een voorbeeld op naam van uw bedrijf</a>.</p>') +
  proza("onderdelen", "De onderdelen", "Wat zit er in?",
        tabel(["Onderdeel", "Wat het doet", "Wat u niet meer met de hand doet"], [
            ["Aanvragen", "Een aanvraag per mail of formulier wordt direct een lead met alle gegevens", "Gegevens uit een bericht overtypen"],
            ["Offerte en calculatie", "Rekent materiaal en uren door met uw eigen prijzen en zet een offerte klaar", "Elke offerte bij nul beginnen"],
            ["Planning", "Eén overzicht van klussen en afspraken, gekoppeld aan Google Agenda of Outlook", "Afspraken op drie plekken bijhouden"],
            ["Werkbon", "Per klus een werkbon voor wie erop uit gaat, met de uren per klus", "Uren achteraf reconstrueren"],
            ["Factuur", "Van werkbon naar factuur, met controle op btw, verplichte teksten en de regels van Nederland en Vlaanderen", "Een factuur met de hand samenstellen"],
            ["Herinneringen", "Open facturen krijgen op de juiste dag een herinnering klaargezet", "Zelf bijhouden wie nog niet betaald heeft"],
            ["Klantportaal", "Uw klanten zien hun eigen offerte, afspraak en dossier", "Navragen van klanten hoe het ervoor staat"],
        ], "Onderdelen van software voor een installatiebedrijf") +
        '<p>Zoekt u een werkbon-app? De werkbon zit in dezelfde app als uw offertes, planning en facturen, zodat u niets overtikt.</p>') +
  proza("zes-stappen", "Van aanvraag tot betaalde factuur", "Zes stappen",
        '<ol><li><strong>Aanvraag.</strong> Een aanvraag per mail of formulier staat direct als lead in de app, met alle gegevens.</li>'
        '<li><strong>Offerte of calculatie.</strong> De app rekent materiaal en uren door met uw eigen prijzen. U kijkt na en past aan.</li>'
        '<li><strong>Akkoord.</strong> De offerte gaat met één klik de deur uit, met uw bijlagen en betaalschema. De klant tekent online. De opvolging staat op de juiste dag klaar.</li>'
        '<li><strong>Planning.</strong> Na het tekenen krijgt de klant een paar vrije momenten uit uw agenda en kiest er zelf één. De afspraak staat vanzelf in uw agenda.</li>'
        '<li><strong>Werkbon.</strong> Uw monteur heeft per klus een werkbon. De uren staan per klus vast.</li>'
        '<li><strong>Factuur.</strong> De factuur volgt op de werkbon. Een herinnering gaat klaar voor wie nog niet betaalde.</li></ol>') +
  proza("offertes", "Offertes en calculatie", "Uw prijzen, uw offerte",
        '<p>Uw prijzen en uw oude offertes vormen een prijsboek. Daarmee rekent de app materiaal en uren door, zoals u dat zelf zou doen. U beslist over de prijs en de inhoud. Er gaat niets de deur uit zonder dat u het wilt. Uit de offerte of werkbon komt ook een materiaallijst per leverancier. U keurt die goed, en daarna gaat de bestelling als mail weg. Lees meer over <a href="offertes-automatiseren.html">offertes automatiseren</a>.</p>') +
  proza("facturen", "Facturen", "Facturen met het juiste btw-tarief, voor Nederland en Vlaanderen",
        '<p>De factuur volgt op de werkbon. De app controleert btw, verplichte teksten en de regels van Nederland en Vlaanderen voordat een factuur wordt vastgelegd. Een vastgelegde factuur kan daarna niemand meer verwijderen.</p>'
        '<p>Voor een installateur zijn er regels per soort werk. Zo is het btw-tarief voor de levering en installatie van zonnepanelen op of bij een woning nul procent, volgens de Belastingdienst. Daarvoor vraagt de app om het adres van de woning en zet hij dat op het document. Bij een warmtepomp met ISDE kunnen meldcode, merk en typenummer op de factuur staan. Waar een tarief niet vaststaat, toont de app de waarschuwing &ldquo;Controleer dit tarief&rdquo;. Hij kiest dan niet stil. U of uw boekhouder bepaalt, en legt vast waarom.</p>'
        '<p>De regels zijn gebouwd naar de bronnen van de overheid. Laat uw boekhouder de tarieven die voor uw werk gelden altijd controleren. Lees meer over <a href="facturen-automatisch-versturen.html">facturen automatisch versturen</a> of loop de <a href="checklist-werkbon-factuur.html">checklist van werkbon naar factuur</a> na.</p>') +
  proza("koppelingen", "Koppelingen", "Wij vervangen uw systemen niet",
        '<p>Waar uw boekhouding of agenda het toelaat, koppelen wij direct. De planning werkt met Google Agenda of Outlook. Voor de boekhouding bekijken wij in de intake welke koppeling mogelijk is. Waar dat niet kan, automatiseren wij de stappen eromheen. U hoort in de intake wat wel en niet kan.</p>') +
  proza("klantportaal", "Wat uw klanten zien", "Een eigen inlog voor uw klant",
        '<p>In het klantportaal loggen uw klanten in met hun e-mailadres en een code. Zij zien hun eigen offerte, de installatiedatum en hun facturen, en kunnen de offerte online tekenen. U bepaalt wat u deelt. De naam en de kleuren zijn die van uw eigen bedrijf.</p>') +
  proza("vergelijking", "Vergelijking", "Standaardpakket, klantenapp of maatwerk?",
        '<p>Er zijn drie manieren om aan software voor uw installatiebedrijf te komen. De tabel zet ze naast elkaar.</p>'
        + tabel(["", "Standaardpakket", "Klantenapp van Complete AI", "Volledig maatwerk"], [
            ["Wat het is", "Een kant-en-klaar pakket met vaste onderdelen", "Een app die u inricht met uw eigen prijzen en werkwijze", "Software die voor u wordt gebouwd"],
            ["Aanpassen aan uw werkwijze", "Binnen wat het pakket toelaat", "U kiest de onderdelen en de eigen opmaak", "Alles kan, en alles moet worden gebouwd"],
            ["Koppelingen", "De koppelingen die het pakket heeft", "Waar uw boekhouding of agenda het toelaat", "Wat u laat bouwen"],
            ["Beheer", "Door de leverancier", "Wij blijven na de oplevering betrokken", "Door uzelf of de bouwer"],
            ["Past bij", "Bedrijven met een standaard werkwijze", "Vakbedrijven die per klus een offerte maken", "Bedrijven met een werkwijze die nergens in past"],
        ], "Standaardpakket, klantenapp of maatwerk") +
        '<p>Voor welk bedrijf past dit? Voor vakbedrijven die per klus een offerte maken, zoals cv, elektra, loodgieter, airco, warmtepomp en zonnepanelen. Werkt u met vaste prijzen zonder offerte, dan levert dit weinig op.</p>') +
  proza("leverancier", "Tien vragen", "Tien vragen die u elke leverancier stelt",
        '<ol><li>Welke koppelingen met mijn boekhouding bestaan er al, en welke komen binnenkort?</li>'
        '<li>Wat kost het per gebruiker, per onderdeel en eenmalig, en staat btw erbij?</li>'
        '<li>Welk btw-tarief kiest het systeem bij mijn soort werk, en wat doet het als dat niet vaststaat?</li>'
        '<li>Werkt de werkbon op locatie, ook met slecht bereik?</li>'
        '<li>Wat gebeurt er met mijn gegevens als ik stop?</li>'
        '<li>Hoe snel kan ik de eerste offerte versturen?</li>'
        '<li>Wie helpt mij als het misgaat?</li>'
        '<li>Kan ik mijn eigen offertesjabloon en prijzen houden?</li>'
        '<li>Kan een medewerker één afspraak wijzigen zonder het hele rooster te verplaatsen?</li>'
        '<li>Kan ik het eerst proberen met mijn eigen bedrijfsnaam?</li></ol>'
        '<p>Wij beantwoorden deze vragen ook zelf. Een deel van het antwoord ziet u direct in het <a href="voorbeeld.html">voorbeeld op naam</a>.</p>') +
  proza("beginnen", "Hoe begint u?", "Van intake tot eerste offerte",
        '<p><strong>Stap 1, de intake.</strong> In een half uur bekijken wij samen uw werkweek en wijzen wij aan waar de uren blijven. Stuurt u uw offertesjabloon en een voorbeeldwerkbon mee, dan zien wij direct hoe uw documenten eruitzien.</p>'
        '<p><strong>Stap 2, het voorstel.</strong> Binnen één werkdag ligt er een voorstel met één vaste prijs.</p>'
        '<p><strong>Stap 3, inrichten.</strong> De eerste onderdelen staan binnen enkele werkdagen. Pas als het werkt, voegen wij een volgend onderdeel toe. Wilt u eerst weten waar de meeste tijd verloren gaat, doe dan de gratis <a href="scan.html">tijdverlies-scan</a>.</p>') +
  over_blok("Complete AI bouwt de klantenapp zelf en blijft na de oplevering betrokken.") +
  bronnen_blok([
   ("Btw-tarief zonnepanelen, Belastingdienst", "https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/tarieven_en_vrijstellingen/goederen_0_btw/btw-tarief-zonnepanelen",
    "Gelezen op 3 december 2026. Het tarief voor levering en installatie van zonnepanelen op of bij een woning is 0 procent."),
  ])),
}


# ───────────────────────── 3. Acht vragen voor u een AI-telefonist kiest ─────────────────────────
def vraag(nr, titel, waarom, vraagt, goed, signaal, test):
    return (f'<h3>Vraag {nr}: {titel}</h3>'
            f'<p><strong>Waarom het ertoe doet.</strong> {waarom}</p>'
            f'<p><strong>Wat u vraagt.</strong> {vraagt}</p>'
            f'<p><strong>Een goed antwoord klinkt als.</strong> {goed}</p>'
            f'<p><strong>Doorvragen als.</strong> {signaal}</p>'
            f'<p><strong>Zo test u het zelf.</strong> {test}</p>')


KEUZEHULP = {
 "bestand": "acht-vragen-ai-telefonist-kiezen.html",
 "soort": "gids",
 "dienst": "Acht vragen voor u een AI-telefonist kiest",
 "titel": "Acht vragen voor u een AI-telefonist kiest | Complete AI",
 "beschrijving": "Acht vragen die u elke aanbieder van een AI-telefonist stelt, met een goed antwoord erbij en een test van een uur. Ook de vragen die u aan ons stelt.",
 "omschrijving": "Een neutrale keuzehulp voor installatiebedrijven: acht vragen voor u een AI-telefonist kiest, met per vraag een goed antwoord, een signaal om door te vragen en een manier om het zelf te testen.",
 "ogen": "Keuzehulp",
 "h1": 'Acht vragen voor u een AI-telefonist kiest: <span class="glans">met een test van een uur</span>.',
 "lead": 'Kiest u een AI-telefonist voor uw installatiebedrijf, stel dan elke aanbieder dezelfde acht vragen. Wat gebeurt er bij spoed, waaruit bestaat de prijs, verstaat hij namen en adressen, waar komt het gesprek terecht, wat meldt hij over AI en opnames, wat doet hij niet, hoe snel staat hij en hoe test u hem.',
 "levertijd": "Leestijd ongeveer 0 minuten",
 "uitkomsten": [
     ("Acht vragen", "dezelfde vragen voor elke aanbieder"),
     ("Een test", "vijf testgesprekken in een uur"),
     ("Neutraal", "geen aanbieders en geen prijzen op deze pagina"),
 ],
 "slot_kop": "Wilt u de vragen aan ons stellen?",
 "slot_tekst": "In een half uur nemen we uw situatie door. U hoort daarna hoe uw telefonist klinkt.",
 "vragen": [
  ("Wat vraag ik een aanbieder van een AI-telefonist?",
   "Acht dingen: wat er bij spoed gebeurt, waaruit de prijs bestaat, of hij namen en adressen verstaat, waar het gesprek terechtkomt, wat hij meldt over AI en opnames, wat hij niet doet, hoe snel hij staat en hoe u hem zonder risico test."),
  ("Hoe test ik een AI-telefonist zelf?",
   "Bel hem vijf keer met een vaste reeks gesprekken: een spoedmelding, een adres met een lastige straatnaam, een beller met een accent, een beller die onderbreekt en een beller die een mens wil spreken. Een uur is genoeg."),
  ("Moet een AI-telefonist zeggen dat hij een AI is?",
   'Ja, tenzij dat duidelijk is. Sinds 2 augustus 2026 geldt artikel 50 van de AI-verordening, en de melding moet bij het begin van het eerste contact komen. Lees <a href="ai-telefonist-installatiebedrijf.html#de-regels">welke regels gelden</a>.'),
  ("Is een verwerkersovereenkomst verplicht?",
   "Maakt u gebruik van een verwerker, dan wel. De AVG eist een schriftelijke verwerkersovereenkomst (artikel 28, derde lid), zegt de Autoriteit Persoonsgegevens."),
  ("Heb ik wel een AI-telefonist nodig?",
   "Dat hangt af van uw oproepen. Mist u gesprekken buiten kantooruren, is het druk op vaste momenten of kunt u niet opnemen tijdens het werk, dan is het de moeite van het bespreken waard. Bij weinig oproepen volstaat een voicemail of een antwoordservice."),
  ("Wie schrijft deze pagina, en is hij neutraal?",
   "Glenn van Wijngaarden, oprichter van Complete AI. Complete AI levert zelf een AI-telefonist. Daarom noemt deze pagina geen aanbieders en geen prijzen, en kunt u de acht vragen ook aan ons stellen."),
 ],
 "inhoud": (
  proza("het-antwoord", "De acht vragen in één oogopslag", "Welke acht vragen stelt u?",
        '<p>Dit zijn de acht vragen. Hieronder leest u per vraag waarom hij ertoe doet, hoe een goed antwoord klinkt en hoe u het zelf test.</p>'
        + tabel(["Vraag", "Waarom het ertoe doet", "Een goed antwoord klinkt als"], [
            ["1. Wat gebeurt er bij spoed?", "Een storing of lekkage mag niet in een bericht blijven liggen", "Spoed gaat direct naar uw mobiel, volgens regels die u zelf bepaalt"],
            ["2. Waaruit bestaat de prijs?", "Zo vergelijkt u gelijke voorstellen", "Een lijst met alle kostenposten, ook voor een drukke maand"],
            ["3. Verstaat hij namen en adressen?", "Een verkeerd adres kost een rit", "Een testgesprek met uw eigen voorbeelden"],
            ["4. Waar komt het gesprek terecht?", "Een gesprek zonder vervolg levert niets op", "Een bericht met alle gegevens, een transcript en een afspraak in uw agenda"],
            ["5. Wat meldt hij over AI en opnames?", "Er gelden regels voor u en voor de aanbieder", "Hij meldt zich als digitale assistent, en er ligt een verwerkersovereenkomst"],
            ["6. Wat doet hij niet?", "Zo weet u waar u zelf nog moet opnemen", "Een duidelijke lijst, en alles wat u wilt, gaat naar u"],
            ["7. Hoe snel staat hij?", "Elke week zonder is een week met gemiste oproepen", "Een vaste termijn en een naam van wie het inricht"],
            ["8. Hoe test u en hoe komt u eruit?", "Zo houdt u de controle", "Een proef, meekijken in de eerste weken en een korte opzegtermijn"],
        ], "De acht vragen voor u een AI-telefonist kiest")) +
  proza("wie-schrijft", "Wie schrijft dit", "Wat u erover moet weten",
        '<p>Deze pagina is geschreven door Glenn van Wijngaarden, oprichter van Complete AI. Complete AI levert zelf een <a href="ai-telefonist-installatiebedrijf.html">AI-telefonist voor installatiebedrijven</a>. Daarom noemt deze pagina geen aanbieders en geen prijzen, en kunt u de acht vragen ook aan ons stellen. Wij hebben niemand betaald voor een vermelding. Datum en wijzigingen staan bovenaan de pagina.</p>') +
  proza("nodig", "Eerst een vraag aan uzelf", "Heeft u een AI-telefonist nodig?",
        '<p>Drie signalen laten zien dat het de moeite van het bespreken waard is. U mist gesprekken buiten kantooruren. Het is druk op vaste momenten. U kunt niet opnemen terwijl u werkt. Hoeveel een gemiste oproep u kost, rekent u na met de <a href="gemiste-oproepen-berekenen.html">rekentool voor gemiste oproepen</a>. Wordt er weinig gebeld, dan volstaat een voicemail of een antwoordservice.</p>') +
  proza("vragen-1-4", "Vraag 1 tot en met 4", "Spoed, prijs, verstaan en vervolg",
        vraag(1, "Wat gebeurt er bij spoed, en wie bepaalt wat spoed is?",
              "Voor een installateur is dit het belangrijkste onderdeel. Een storing zonder verwarming of een lekkage mag niet wachten tot de volgende ochtend.",
              "Hoe herkent hij spoed, naar wie gaat het gesprek, en wat gebeurt er als niemand opneemt?",
              "U bepaalt vooraf welke situaties spoed zijn. Spoed gaat direct naar uw mobiel. Wat kan wachten, wordt vastgelegd met een transcript.",
              "De aanbieder zegt dat hij spoed zelf herkent, zonder dat u iets instelt.",
              "Doe een spoedmelding die niet de standaardzin gebruikt, bijvoorbeeld een beller die alleen zegt dat het plafond nat is.")
        + vraag(2, "Waaruit bestaat de prijs, en wat kost een drukke maand?",
                "Een laag maandbedrag zegt niets zolang u niet weet wat extra minuten, koppelingen en btw doen.",
                "Welke kostenposten zijn er: eenmalige start, maandbedrag, belminuten, extra minuten, btw, opzegtermijn en koppelingen?",
                "Een voorstel met alle posten naast elkaar en één vaste prijs.",
                "De aanbieder noemt alleen het laagste bedrag, of weet niet wat uw drukste maand kost.",
                "Tel een maand lang uw oproepen, schat de lengte van een gesprek en reken de drukste week door met de posten van het voorstel.")
        + vraag(3, "Verstaat hij Nederlands, namen en adressen?",
                "Een verkeerd adres of een verkeerd verstane naam kost een rit of een klant.",
                "In welke talen en dialecten werkt hij, en hoe controleert u wat hij heeft verstaan?",
                "Hij spreekt Nederlands, en waar nodig Vlaams, Frans en Engels. Van elk gesprek is een transcript, zodat u kunt nalezen wat is verstaan.",
                "De aanbieder belooft dat hij alles verstaat.",
                "Laat een testbeller een adres met een lastige straatnaam noemen, en lees het transcript na.")
        + vraag(4, "Waar komt het gesprek terecht?",
                "Een gesprek dat nergens landt, levert geen klus op.",
                "Waar komen naam, adres, aard van het werk en termijn binnen: in uw agenda, uw mail of alleen in een lijst?",
                "Een bericht met alle gegevens, een transcript en, als u dat toestaat, een afspraak rechtstreeks in uw agenda.",
                "De gegevens komen als losse stukken tekst binnen en u moet ze zelf overtypen.",
                "Doe een testgesprek voor een aanvraag en kijk wat u daarna in handen hebt.")) +
  proza("vragen-5-8", "Vraag 5 tot en met 8", "Regels, grenzen, snelheid en proberen",
        vraag(5, "Meldt hij dat hij AI is, en wat gebeurt er met opnames en gegevens?",
              "Sinds 2 augustus 2026 geldt artikel 50 van de AI-verordening. Een gesprek bevat bovendien persoonsgegevens.",
              "Meldt hij zich bij het begin van het gesprek als AI, en is er een verwerkersovereenkomst?",
              "Hij meldt zich als digitale assistent, en de verwerkersovereenkomst ligt vóór de start vast. Uw gegevens blijven van u.",
              "De aanbieder kan niet zeggen waar de gesprekken staan en wie ze kan inzien.",
              "Luister bij een testgesprek naar de eerste zin, en vraag de verwerkersovereenkomst op voordat u tekent.")
        + vraag(6, "Wat doet hij niet, en wat gebeurt er als hij iets niet begrijpt?",
                "Elke AI-telefonist heeft grenzen. U wilt vooraf weten waar u zelf nog moet opnemen.",
                "Wat handelt hij zelfstandig af, wat gaat altijd naar u, en wat doet hij bij een vraag die buiten zijn opdracht valt?",
                "U bepaalt vooraf wat hij zelfstandig afhandelt. Alles waarvan u hebt bepaald dat het naar u gaat, gaat naar u. Van elk gesprek is een transcript.",
                "De aanbieder zegt dat hij alles kan.",
                "Stel een vraag die niet bij uw bedrijf hoort, en kijk wat hij doet.")
        + vraag(7, "Hoe snel staat hij, en wie richt hem in?",
                "Elke week zonder is een week met gemiste oproepen.",
                "Binnen welke termijn staat hij op uw nummer, en wie doet het inrichten?",
                "Een vaste termijn, en een vaste persoon die het inricht en de eerste weken meekijkt.",
                "De aanbieder noemt geen termijn, of u moet het zelf instellen zonder hulp.",
                "Vraag om een planning met data, en vraag wie u belt als het niet werkt.")
        + vraag(8, "Hoe test u zonder risico, en hoe komt u eruit?",
                "U wilt horen hoe hij klinkt voordat u zich bindt.",
                "Kunt u hem eerst horen, en hoe lang is de opzegtermijn?",
                "Een gratis kennismaking waarin u hoort hoe uw telefonist klinkt, en een abonnement dat u maandelijks kunt opzeggen.",
                "De aanbieder wil dat u eerst tekent voordat u iets hoort.",
                "Maak een proef en een opzegtermijn onderdeel van het voorstel.")) +
  proza("test", "Zo test u in een uur", "Vijf testgesprekken",
        '<p>Bel een AI-telefonist vijf keer, met dezelfde gesprekken voor elke aanbieder. Dan vergelijkt u gelijke dingen.</p>'
        '<ol><li><strong>Een spoedmelding.</strong> Zeg dat het plafond nat is, zonder het woord lekkage te gebruiken.</li>'
        '<li><strong>Een adres met een lastige straatnaam.</strong> Lees daarna het transcript.</li>'
        '<li><strong>Een beller met een accent.</strong> Kijk of hij blijft doorvragen.</li>'
        '<li><strong>Een beller die onderbreekt.</strong> Kijk of hij het gesprek kan oppakken.</li>'
        '<li><strong>Een beller die een mens wil spreken.</strong> Kijk of hij dat naar u doorgeeft.</li></ol>') +
  proza("onze-antwoorden", "Onze eigen antwoorden", "Wat Complete AI op de acht vragen antwoordt",
        tabel(["Vraag", "Ons antwoord"], [
            ["1. Spoed", "U bepaalt vooraf welke situaties spoed zijn. Spoed schakelt hij direct door naar uw mobiel."],
            ["2. Prijs", "Op onze site staan geen bedragen. Na de intake volgt binnen één werkdag een voorstel met één vaste prijs."],
            ["3. Verstaan", "Hij spreekt Nederlands, en waar nodig Vlaams, Frans en Engels. U hoort in de intake hoe uw telefonist klinkt. Van elk gesprek is een transcript."],
            ["4. Vervolg", "Naam, adres, aard van het werk en termijn komen als tekst binnen. Afspraken gaan rechtstreeks in uw agenda."],
            ["5. Regels", "Hij meldt zich als digitale assistent. Vóór de start ligt een verwerkersovereenkomst vast."],
            ["6. Grenzen", "U bepaalt wat hij zelfstandig afhandelt en wat altijd naar u gaat."],
            ["7. Snelheid", "Een AI-telefonist staat binnen twee weken op uw nummer. De eerste weken kijken wij mee en sturen wij bij."],
            ["8. Proberen", "De intake van een half uur is gratis. Het abonnement is maandelijks opzegbaar."],
        ], "Onze antwoorden op de acht vragen") +
        '<p>Meer over wat onze telefonist doet voor installatiebedrijven staat op <a href="ai-telefonist-installatiebedrijf.html">AI-telefonist voor installatiebedrijven</a>. Wilt u een gesprek, dan <a href="/#contact">plant u een kennismaking</a>.</p>') +
  over_blok("Complete AI levert zelf een AI-telefonist. Deze pagina noemt daarom geen andere aanbieders.") +
  bronnen_blok([
   ("Transparency obligations under Article 50 of the AI Act, Europese Commissie", "https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act",
    "Gelezen op 3 december 2026. Artikel 50 geldt sinds 2 augustus 2026 en de melding moet bij het begin van het eerste contact komen, tenzij het duidelijk is."),
   ("Verwerkersovereenkomst, Autoriteit Persoonsgegevens", "https://www.autoriteitpersoonsgegevens.nl/themas/basis-avg/avg-algemeen/verwerkersovereenkomst",
    "Gelezen op 3 december 2026. Een verwerkersovereenkomst is verplicht (artikel 28, derde lid, AVG)."),
  ])),
}

INSTALLATIE = [TELEFONIST, SOFTWARE, KEUZEHULP]
