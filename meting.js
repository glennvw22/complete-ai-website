/* Meting op de advertentiepagina (minder-kantoorwerk.html en de bedankpagina), alleen met toestemming.
   Zonder akkoord gaat er niets naar Meta: het script van Meta wordt dan niet eens geladen.
   Gemeten: PageView (pagina geopend), de video (gestart, half, uitgekeken), de knop naar het formulier,
   bellen of mailen (Contact), de stappen van het formulier en Lead (aanvraag verstuurd).
   Nooit de inhoud van het formulier. */
(function () {
  'use strict';
  var PIXEL = '1481995586697060';
  var KEUZE = 'cai_meting';       // 'ja' of 'nee', blijft in de browser van de bezoeker
  var AANVRAAG = 'cai_aanvraag';  // tunnel.js zet hem na een gelukte aanvraag
  var vak = null;

  function lees(soort, naam) { try { return window[soort].getItem(naam); } catch (e) { return null; } }
  function bewaar(soort, naam, waarde) { try { window[soort].setItem(naam, waarde); } catch (e) {} }
  function wis(soort, naam) { try { window[soort].removeItem(naam); } catch (e) {} }

  /* Wat een bezoeker doet, elk hooguit één keer per bezoek. Zonder akkoord bestaat window.fbq niet en gaat er niets weg. */
  var gemeld = {};
  function meld(naam, soort) {
    if (!window.fbq || gemeld[naam]) return;
    gemeld[naam] = true;
    window.fbq(soort || 'trackCustom', naam);
  }
  function deelGekeken(v) {   // echt afgespeeld, dus doorspoelen telt niet
    var s = 0;
    for (var i = 0; i < v.played.length; i++) s += v.played.end(i) - v.played.start(i);
    return v.duration ? s / v.duration : 0;
  }
  document.addEventListener('play', function (e) { if (e.target.tagName === 'VIDEO') meld('VideoGestart'); }, true);
  document.addEventListener('timeupdate', function (e) {
    if (e.target.tagName !== 'VIDEO') return;
    var d = deelGekeken(e.target);
    if (d >= 0.5) meld('VideoHalf');
    if (d >= 0.95) meld('VideoUitgekeken');
  }, true);
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href');
    if (h === '#aanvraag') meld('KnopKennismaking');
    else if (/^(tel|mailto):/.test(h)) meld('Contact', 'track');
  });
  document.addEventListener('cai:funnel', function (e) { meld(e.detail); });   // de stappen uit tunnel.js

  function laad() {
    if (window.fbq) return;
    var n = window.fbq = function () { if (n.callMethod) n.callMethod.apply(n, arguments); else n.queue.push(arguments); };
    window._fbq = n; n.push = n; n.loaded = true; n.version = '2.0'; n.queue = [];
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://connect.facebook.net/en_US/fbevents.js';
    document.head.appendChild(s);
    window.fbq('set', 'autoConfig', false, PIXEL);   // Meta mag niet zelf knoppen of velden uitlezen
    window.fbq('init', PIXEL);
    window.fbq('track', 'PageView');
    // één Lead per verstuurde aanvraag: wie de bedankpagina opnieuw opent of rechtstreeks bezoekt telt niet
    if (/-bedankt/.test(location.pathname) && lees('sessionStorage', AANVRAAG) === '1') {
      window.fbq('track', 'Lead');
      wis('sessionStorage', AANVRAAG);
    }
  }

  function wisCookies() {
    var delen = location.hostname.split('.');
    var domeinen = ['', location.hostname, '.' + delen.slice(-2).join('.')];
    ['_fbp', '_fbc'].forEach(function (naam) {
      domeinen.forEach(function (d) {
        document.cookie = naam + '=; Max-Age=0; path=/' + (d ? '; domain=' + d : '');
      });
    });
  }

  function sluit() {
    if (!vak) return;
    vak.remove(); vak = null;
    document.body.style.paddingBottom = '';
  }

  function kies(keuze) {
    var geladen = !!window.fbq;
    bewaar('localStorage', KEUZE, keuze);
    sluit();
    if (keuze === 'ja') { laad(); return; }
    wisCookies();
    wis('sessionStorage', AANVRAAG);
    if (geladen) location.reload();   // het al geladen script van Meta stopt pas na herladen
  }

  function vraag() {
    if (vak) return;
    vak = document.createElement('div');
    vak.className = 'n-meting';
    vak.setAttribute('role', 'dialog');
    vak.setAttribute('aria-labelledby', 'meting-kop');
    vak.innerHTML = '<div class="n-meting-in">' +
      '<p class="n-meting-kop" id="meting-kop">Mogen wij meten of deze pagina werkt?</p>' +
      '<p>Alleen als u akkoord gaat, plaatst Meta (Facebook en Instagram) cookies. Daarmee zien wij wat u hier doet (zoals de video starten of een aanvraag versturen), niet wat u invult, en kan Meta u later advertenties van ons tonen. Weigert u, dan werkt alles gewoon. <a href="privacy.html#cookies" target="_blank" rel="noopener">Meer uitleg</a></p>' +
      '<div class="n-meting-knoppen">' +
      '<button type="button" class="n-knop n-knop-vol" data-keuze="nee">Weigeren</button>' +
      '<button type="button" class="n-knop n-knop-vol" data-keuze="ja">Akkoord</button>' +
      '</div></div>';
    vak.addEventListener('click', function (e) {
      var knop = e.target.closest('[data-keuze]');
      if (knop) kies(knop.getAttribute('data-keuze'));
    });
    document.body.appendChild(vak);
    document.body.style.paddingBottom = vak.offsetHeight + 'px';   // niets blijft onbereikbaar achter de vraag
  }

  document.addEventListener('click', function (e) {
    var link = e.target.closest('[data-meting]');
    if (link) { e.preventDefault(); vraag(); }
  });

  var gekozen = lees('localStorage', KEUZE);
  if (gekozen === 'ja') laad();
  else if (gekozen !== 'nee') vraag();
  if (location.hash === '#meting') vraag();
})();
