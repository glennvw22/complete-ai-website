/* Tellers op de advertentiepagina (minder-kantoorwerk.html), 17-12-2026: hoeveel bezoekers de video starten en uitkijken,
   doorlezen, het formulier bereiken, beginnen en versturen, en wat zij op de cookievraag kiezen.
   Zonder cookie, zonder iets op het apparaat te bewaren en zonder persoonsgegevens: per stap gaat alleen de naam van de stap,
   het pad, de campagnenaam en het adres van de site waar de bezoeker vandaan kwam (zonder pad) naar ons eigen dashboard
   (POST /api/site/gebeurtenis). Daar staat alleen een aantal per dag, pagina, bron en stap. Nooit wat iemand invult.
   Elke stap telt hooguit één keer per keer dat de pagina opent.
   Telt niet mee: "Niet volgen" aan, een bezoek van Glenn zelf (?teller=uit, zie nieuw.js) en elke andere host dan complete-ai.nl.
   Staat los van meting.js (Meta, alleen na akkoord): dit script praat nooit met Meta en werkt ook zonder akkoord.

   Dit script leunt op andere bestanden. Verander je daar iets, draai dan gereedschap/funnelteller-test.mjs (staat naast de tests van de tunnelpagina), want een hernoeming laat dit script stil niets meer tellen:
   - meting.js: de cookievraag heeft klasse .n-meting en de knoppen hebben data-keuze="ja" of "nee";
   - tunnel.js: de gebeurtenissen cai:funnel (FormulierGestart, FormulierGegevens, VersturenMislukt) en cai:verzonden, en het formulier met id tunnelformulier;
   - de pagina: knoppen naar het formulier zijn a[href="#aanvraag"], er zit een video op, en bellen of mailen is een tel:- of mailto:-link;
   - het dashboard (lib/site-gebeurtenis-stappen.ts): elke naam die hieronder wordt geteld staat daar ook in de lijst, anders telt de server hem als "onbekend" (het scherm toont dan een waarschuwing). */
(function () {
  'use strict';
  try {
    if (location.hostname !== 'complete-ai.nl' && location.hostname !== 'www.complete-ai.nl') return;
    if (navigator.doNotTrack === '1' || window.doNotTrack === '1') return;
    if (/[?&]teller=uit(&|$)/.test(location.search)) return;
    try { if (localStorage.getItem('cai_teller') === 'uit') return; } catch (e) {}
  } catch (e) { return; }

  var ROUTE = 'https://complete-ai-production.up.railway.app/api/site/gebeurtenis';
  var PAD = '/minder-kantoorwerk.html';   // dit script staat alleen op die pagina; ook /minder-kantoorwerk telt hier mee
  var campagne = /[?&](?:bron|utm_source)=([A-Za-z0-9_-]{1,40})(?:&|$)/.exec(location.search);
  var bron = campagne ? campagne[1] : '';
  var vorige = '';
  try { vorige = document.referrer ? new URL(document.referrer).origin : ''; } catch (e) {}

  var gedaan = {};
  function tel(naam) {
    if (gedaan[naam]) return;
    gedaan[naam] = true;
    try {
      fetch(ROUTE, {
        method: 'POST', mode: 'cors', credentials: 'omit', keepalive: true,
        headers: { 'Content-Type': 'text/plain' },   // gewone tekst: de browser vraagt dan niet vooraf om toestemming
        body: JSON.stringify({ p: PAD, r: vorige, b: bron, e: naam })
      }).catch(function () {});
    } catch (e) {}
  }

  tel('pagina_open');

  /* de video: echt afgespeeld, dus doorspoelen telt niet (zelfde regel als in meting.js) */
  function deelGekeken(v) {
    var s = 0;
    for (var i = 0; i < v.played.length; i++) s += v.played.end(i) - v.played.start(i);
    return v.duration ? s / v.duration : 0;
  }
  document.addEventListener('play', function (e) { if (e.target.tagName === 'VIDEO') tel('video_start'); }, true);
  document.addEventListener('timeupdate', function (e) {
    if (e.target.tagName !== 'VIDEO') return;
    var d = deelGekeken(e.target);
    if (d >= 0.5) tel('video_half');
    if (d >= 0.95) tel('video_uit');
  }, true);

  /* doorlezen: de onderkant van het scherm komt door te scrollen voorbij de helft van de pagina.
     Een knop die naar het formulier onderaan springt (a[href="#aanvraag"]) telt niet als lezen: tijdens en kort na die sprong
     wordt niet gemeten, en daarna telt de pagina pas weer als de bezoeker eerst terug boven de helft kwam. */
  var bezig = false;
  var sprongTot = 0;       // tot dit tijdstip loopt de sprong naar het formulier
  var naSprong = false;    // de bezoeker staat na zo'n sprong onder de helft zonder erheen gescrold te hebben
  function scroll() {
    if (bezig) return;
    bezig = true;
    requestAnimationFrame(function () {
      bezig = false;
      if (Date.now() < sprongTot) { naSprong = true; return; }
      var hoogte = document.documentElement.scrollHeight;
      if (!(hoogte > 0)) return;
      if ((window.pageYOffset + window.innerHeight) / hoogte < 0.5) { naSprong = false; return; }
      if (naSprong) return;
      tel('scroll_half');
      window.removeEventListener('scroll', scroll);
    });
  }
  window.addEventListener('scroll', scroll, { passive: true });

  /* het formulier is in beeld gekomen */
  var formulier = document.getElementById('tunnelformulier');
  if (formulier && 'IntersectionObserver' in window) {
    var kijker = new IntersectionObserver(function (lijst) {
      for (var i = 0; i < lijst.length; i++) {
        if (lijst[i].isIntersecting) { tel('formulier_zichtbaar'); kijker.disconnect(); return; }
      }
    }, { threshold: 0.2 });
    kijker.observe(formulier);
  }

  /* knoppen, bellen en mailen, en de keuze op de cookievraag van meting.js (vangfase: die vraag verdwijnt direct na de keuze) */
  document.addEventListener('click', function (e) {
    var keuze = e.target.closest ? e.target.closest('[data-keuze]') : null;
    if (keuze) {
      var k = keuze.getAttribute('data-keuze');
      if (k === 'ja') tel('banner_akkoord');
      else if (k === 'nee') tel('banner_weigeren');
      return;
    }
    var a = e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var h = a.getAttribute('href');
    if (h === '#aanvraag') { sprongTot = Date.now() + 2500; tel('knop_kennismaking'); }
    else if (/^(tel|mailto):/.test(h)) tel('contact');
  }, true);

  /* de cookievraag zelf: meting.js zet hem direct onder <body> als de bezoeker nog niet koos, en later opnieuw als iemand onderaan "Cookie-instellingen" kiest.
     Daarom blijft dit kijken tot de vraag er voor het eerst staat (hooguit één telling per paginalading). */
  if (window.MutationObserver && document.body) {
    var oog = new MutationObserver(function () {
      if (document.querySelector('.n-meting')) { tel('banner_getoond'); oog.disconnect(); }
    });
    oog.observe(document.body, { childList: true });
    if (document.querySelector('.n-meting')) { tel('banner_getoond'); oog.disconnect(); }
  }

  /* de stappen van het formulier (tunnel.js) */
  var STAPPEN = { FormulierGestart: 'formulier_stap1', FormulierGegevens: 'formulier_stap3', VersturenMislukt: 'verstuur_mislukt' };
  document.addEventListener('cai:funnel', function (e) { if (STAPPEN[e.detail]) tel(STAPPEN[e.detail]); });
  document.addEventListener('cai:verzonden', function () { tel('verzonden'); });
})();
