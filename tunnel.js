/* Tunnelpagina (minder-kantoorwerk.html): drie korte stappen en dan versturen.
   Gebruikt dezelfde verzendroutes als het contactformulier (window.CAI.verstuur in nieuw.js), dus de aanvraag komt op dezelfde plek aan.
   Zonder JavaScript staat het hele formulier gewoon onder elkaar zichtbaar en werkt het mailtje-terugval nog. */
(function () {
  'use strict';
  var f = document.getElementById('tunnelformulier');
  if (!f || !window.CAI) return;
  f.className += ' js';

  var velden = Array.prototype.slice.call(f.querySelectorAll('.n-tveld'));
  var teller = f.querySelector('.n-tteller');
  var balk = f.querySelector('.n-tvoortgang i');
  var stand = f.querySelector('.n-stand');
  var knop = f.querySelector('button[type="submit"]');
  var knoptekst = knop ? knop.textContent : '';
  var nu = 0;

  function toon(n, focus) {
    nu = n;
    velden.forEach(function (v, k) { v.hidden = k !== n; });
    teller.textContent = 'Stap ' + (n + 1) + ' van ' + velden.length;
    balk.style.width = Math.round(((n + 1) / velden.length) * 100) + '%';
    if (focus) {
      var l = velden[n].querySelector('legend');
      if (l) { l.setAttribute('tabindex', '-1'); l.focus({ preventScroll: true }); }
      var kaart = f.getBoundingClientRect();
      if (kaart.top < 0 || kaart.top > innerHeight * 0.5) f.scrollIntoView({ block: 'start', behavior: 'smooth' });
    }
  }

  /* stap 1: één keuze, daarna meteen door */
  var soort = f.querySelector('input[name="soort"]');
  Array.prototype.forEach.call(f.querySelectorAll('.n-opt[data-waarde]'), function (b) {
    b.addEventListener('click', function () {
      Array.prototype.forEach.call(f.querySelectorAll('.n-opt[data-waarde]'), function (x) { x.classList.remove('sel'); x.setAttribute('aria-pressed', 'false'); });
      b.classList.add('sel'); b.setAttribute('aria-pressed', 'true');
      soort.value = b.getAttribute('data-waarde');
      setTimeout(function () { toon(1, true); }, 180);
    });
  });

  /* stap 2: meerdere keuzes mogelijk */
  var tijd = f.querySelector('input[name="tijd"]');
  function bewaarTijd() {
    var gekozen = Array.prototype.map.call(f.querySelectorAll('.n-chip[aria-pressed="true"]'), function (c) { return c.textContent.trim(); });
    tijd.value = gekozen.join(', ');
  }
  Array.prototype.forEach.call(f.querySelectorAll('.n-chip'), function (c) {
    c.addEventListener('click', function () {
      c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
      bewaarTijd();
    });
  });

  Array.prototype.forEach.call(f.querySelectorAll('[data-naar]'), function (b) {
    b.addEventListener('click', function () { toon(parseInt(b.getAttribute('data-naar'), 10), true); });
  });

  f.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!f.reportValidity()) return;
    var fd = new FormData(f);
    if ((fd.get('_honey') || '').toString() !== '') { location.href = 'minder-kantoorwerk-bedankt.html'; return; }
    var v = function (k) { return (fd.get(k) || '').toString().trim(); };
    fd.set('bericht', ['Via de tunnelpagina minder-kantoorwerk.html',
      'Soort bedrijf: ' + (v('soort') || '-'),
      'Hier gaat de meeste tijd naartoe: ' + (v('tijd') || '-')].join('\n'));
    window.CAI.basisVelden(fd, 'Kennismaking aanvragen (tunnelpagina)');
    knop.disabled = true;
    knop.textContent = 'Bezig met versturen…';
    stand.hidden = true;
    window.CAI.verstuur(fd).then(function (ok) {
      if (ok) {
        try { sessionStorage.setItem('cai_aanvraag', '1'); } catch (x) {}   // meting.js telt hiermee precies één aanvraag
        location.href = 'minder-kantoorwerk-bedankt.html';
        return;
      }
      knop.disabled = false;
      knop.textContent = knoptekst;
      stand.hidden = false;
      stand.className = 'n-stand mis';
      var body = ['Naam: ' + v('naam'), 'Bedrijf: ' + (v('bedrijf') || '-'), 'Telefoon: ' + (v('telefoon') || '-'),
        'E-mail: ' + (v('email') || '-'), '', fd.get('bericht')].join('\n');
      stand.textContent = 'Het versturen lukte niet. Stuur uw gegevens rechtstreeks naar ';
      var a = document.createElement('a');
      a.href = 'mailto:glenn@complete-ai.nl?subject=' + encodeURIComponent('Aanvraag via complete-ai.nl') + '&body=' + encodeURIComponent(body);
      a.textContent = 'glenn@complete-ai.nl';
      stand.appendChild(a);
      stand.appendChild(document.createTextNode('. Uw gegevens staan er dan al in.'));
    });
  });

  toon(0, false);
})();
