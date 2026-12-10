/* Complete AI, nieuwe website: kopbalk, menu en formulieren. Geen animaties. */
(function(){
  "use strict";

  /* oude ankers van de vorige site blijven werken */
  var oud = {'#scan':'scan.html', '#over':'#over-ons', '#diensten':'#oplossingen', '#intake':'#contact'};
  if (oud[location.hash]) {
    if (oud[location.hash].charAt(0) === '#') location.hash = oud[location.hash];
    else if (/(^|\/)(index\.html)?$/.test(location.pathname)) location.replace(oud[location.hash]);
  }

  var jaar = document.getElementById('jaar');
  if (jaar) jaar.textContent = new Date().getFullYear();

  /* ── kopbalk krijgt een rand zodra je scrolt ── */
  var balk = document.getElementById('balk');
  if (balk) {
    var zetRand = function(){ balk.classList.toggle('vast', window.scrollY > 12); };
    addEventListener('scroll', zetRand, {passive:true});
    zetRand();
  }

  /* ── menu op telefoon en tablet ── */
  var knop = document.getElementById('menuknop');
  var lade = document.getElementById('mobielmenu');
  var waas = document.getElementById('mobielwaas');
  if (knop && lade && waas && balk) {
    var open = false;
    var zet = function(aan){
      open = aan;
      knop.setAttribute('aria-expanded', aan ? 'true' : 'false');
      knop.setAttribute('aria-label', aan ? 'Menu sluiten' : 'Menu openen');
      lade.classList.toggle('open', aan);
      waas.classList.toggle('open', aan);
      document.body.classList.toggle('menu-open', aan);
      if (aan) lade.style.top = balk.getBoundingClientRect().height + 'px';
    };
    knop.addEventListener('click', function(){ zet(!open); });
    waas.addEventListener('click', function(){ zet(false); });
    lade.addEventListener('click', function(e){ if (e.target.closest('a')) zet(false); });
    addEventListener('keydown', function(e){ if (e.key === 'Escape' && open) { zet(false); knop.focus(); } });
    addEventListener('resize', function(){ if (open && innerWidth > 1100) zet(false); });
  }

  /* ── terugkeer van de aanmelding voor de Kantoorbarometer: de bedankzin verschijnt na ?aangemeld=1 ── */
  var aangemeld = document.getElementById('aangemeld');
  if (aangemeld && /[?&]aangemeld=1(&|$)/.test(location.search)) {
    aangemeld.hidden = false;
    aangemeld.scrollIntoView({block:'center'});
  }

  /* ── formulieren verzenden ──
     Twee onafhankelijke routes, zoals op de vorige site: Telegram voor het
     seintje, e-mail voor het archief. Eén die aankomt is genoeg. */
  function gelukt(r){
    if (!r.ok) return false;
    return r.json().then(function(d){ return String(d && d.success) === 'true'; })
                   .catch(function(){ return false; });
  }
  function nee(){ return false; }

  window.CAI = window.CAI || {};
  window.CAI.verstuur = function(fd){
    /* keepalive: het mailtje loopt door nadat de bezoeker al op de bedankpagina staat */
    var routes = [
      fetch('https://complete-ai-production.up.railway.app/api/koppeling/website-formulier',
            {method:'POST', body: fd, keepalive: true}).then(gelukt).catch(nee),
      fetch('https://formsubmit.co/ajax/glenn@complete-ai.nl',
            {method:'POST', headers:{'Accept':'application/json'}, body: fd, keepalive: true})
            .then(gelukt).catch(nee)
    ];
    /* 10-12-2026: niet op allebei wachten. De maildienst deed er 40 seconden over en gaf een fout,
       en al die tijd stond de bezoeker op "Bezig met versturen". De eerste die aankomt is genoeg. */
    return new Promise(function(klaar){
      var over = routes.length;
      routes.forEach(function(r){
        r.then(function(ok){ if (ok) klaar(true); else if (--over === 0) klaar(false); });
      });
    });
  };

  function basisVelden(fd, onderwerp){
    fd.set('_subject', 'Nieuwe aanvraag via complete-ai.nl');
    fd.set('_template', 'table');
    fd.set('_captcha', 'false');
    if (onderwerp) fd.set('onderwerp', onderwerp);
    return fd;
  }
  window.CAI.basisVelden = basisVelden;

  /* Een formulier koppelt zichzelf aan de verzendroutes. Formulieren die al in de pagina staan
     worden hieronder gekoppeld. Een formulier dat later door een script wordt gemaakt (de uitslag
     van de scan) roept window.CAI.koppel(formulier) zelf aan. */
  function koppel(f){
    if (!f || f.getAttribute('data-gekoppeld')) return;
    f.setAttribute('data-gekoppeld', '1');
    var knopEl = f.querySelector('button[type="submit"]');
    var stand = f.querySelector('.n-stand');
    var knoptekst = knopEl ? knopEl.textContent : '';

    f.addEventListener('submit', function(e){
      e.preventDefault();
      if (!f.reportValidity()) return;
      knopEl.disabled = true;
      knopEl.textContent = 'Bezig met versturen…';
      stand.hidden = true;

      var fd = basisVelden(new FormData(f), f.getAttribute('data-onderwerp'));
      var v = function(k){ return (fd.get(k) || '').toString().trim(); };
      /* 10-12-2026: een formulier met een toestemmingsvakje (de checklist) legt vast wat de bezoeker koos, en welke link hem bracht. */
      var vinkje = f.querySelector('input[name="toestemming"]');
      if (vinkje) {
        if (vinkje.checked) fd.set('onderwerp', f.getAttribute('data-toestemming-onderwerp') || v('onderwerp'));
        fd.set('bericht', 'Toestemming voor mail: ' + (vinkje.checked ? 'ja' : 'nee') + (v('bericht') ? '\n' + v('bericht') : ''));
        fd['delete']('toestemming');
      }
      var bron = /[?&]bron=([a-z0-9-]{1,30})(&|$)/.exec(location.search);
      if (bron && !v('gevonden_via')) fd.set('gevonden_via', bron[1]);

      var extra = f.getAttribute('data-bericht-hook');
      if (extra && window.CAI.berichtHooks && window.CAI.berichtHooks[extra]) {
        fd.set('bericht', window.CAI.berichtHooks[extra](v('bericht')));
      }

      window.CAI.verstuur(fd).then(function(ok){
        knopEl.disabled = false;
        knopEl.textContent = knoptekst;
        stand.hidden = false;
        if (ok) {
          f.reset();
          stand.className = 'n-stand goed';
          stand.textContent = f.getAttribute('data-succes') || 'Dank u. Wij hebben uw aanvraag ontvangen en bellen u binnen één werkdag terug.';
          var bestand = f.getAttribute('data-download');
          if (bestand) {
            var dl = document.createElement('a');
            dl.href = bestand;
            dl.setAttribute('download', '');
            dl.textContent = 'download de pdf';
            stand.appendChild(dl);
          }
        } else if (f.getAttribute('data-download')) {
          /* De checklist hoort niet achter een storing te blijven: bij een mislukte verzending toch de link. */
          stand.className = 'n-stand mis';
          stand.textContent = 'Het versturen lukte niet. U kunt de checklist toch downloaden: ';
          var dl2 = document.createElement('a');
          dl2.href = f.getAttribute('data-download');
          dl2.setAttribute('download', '');
          dl2.textContent = 'download de pdf';
          stand.appendChild(dl2);
        } else {
          var body = ['Naam: ' + v('naam'), 'Bedrijf: ' + (v('bedrijf') || '-'),
                      'Telefoon: ' + (v('telefoon') || '-'), 'E-mail: ' + (v('email') || '-'), '',
                      v('bericht')].join('\n');
          stand.className = 'n-stand mis';
          stand.textContent = 'Het versturen lukte niet. Stuur uw gegevens rechtstreeks naar ';
          var a = document.createElement('a');
          a.href = 'mailto:glenn@complete-ai.nl?subject=' + encodeURIComponent('Aanvraag via complete-ai.nl') +
                   '&body=' + encodeURIComponent(body);
          a.textContent = 'glenn@complete-ai.nl';
          stand.appendChild(a);
          stand.appendChild(document.createTextNode('. Uw gegevens staan er dan al in.'));
        }
      });
    });
  }
  window.CAI.koppel = koppel;
  Array.prototype.forEach.call(document.querySelectorAll('form[data-verzend]'), koppel);
})();

/* ── bezoektelling (3-12-2026): zonder cookie en zonder persoonsgegevens, zie de privacyverklaring ──
   Meldt alleen het pad en de soort bron aan ons eigen dashboard. Geen IP-adres, geen browsergegevens.
   Telt niet mee: "Niet volgen" aan, een bezoek van Glenn zelf (complete-ai.nl/?teller=uit, terug met ?teller=aan),
   en elke andere host dan complete-ai.nl. Dit blok staat in nieuw.js én script.js, houd ze gelijk. */
(function(){
  "use strict";
  try {
    if (window.__caiTeller) return;
    window.__caiTeller = 1;
    if (location.hostname !== 'complete-ai.nl' && location.hostname !== 'www.complete-ai.nl') return;
    if (navigator.doNotTrack === '1' || window.doNotTrack === '1') return;
    var uit = false;
    try {
      if (/[?&]teller=uit(&|$)/.test(location.search)) localStorage.setItem('cai_teller', 'uit');
      if (/[?&]teller=aan(&|$)/.test(location.search)) localStorage.removeItem('cai_teller');
      uit = localStorage.getItem('cai_teller') === 'uit';
    } catch (e) {}
    if (uit) return;
    var campagne = /[?&](?:bron|utm_source)=([A-Za-z0-9_-]{1,40})(?:&|$)/.exec(location.search);
    fetch('https://complete-ai-production.up.railway.app/api/site/bezoek', {
      method: 'POST', mode: 'cors', credentials: 'omit', keepalive: true,
      headers: {'Content-Type': 'text/plain'},
      body: JSON.stringify({p: location.pathname || '/', r: document.referrer || '', b: campagne ? campagne[1] : ''})
    }).catch(function(){});
  } catch (e) {}
})();

/* ── beoordelingen van klanten op de pagina Resultaten (3-12-2026) ──
   Haalt alleen op wat Glenn in het dashboard goedkeurde. Geen beoordelingen of een fout: de sectie blijft verborgen. */
(function(){
  "use strict";
  var lijst = document.getElementById('beoordelingen-lijst');
  var sectie = document.getElementById('beoordelingen');
  if (!lijst || !sectie) return;
  /* Het dashboard geeft de beoordelingen alleen aan de eigen site. Op een lokale kopie zou het verzoek altijd mislukken
     met een foutmelding in de console (7-12-2026), dus daar slaan wij het over. Zelfde regel als de bezoekteller hierboven. */
  if (location.hostname !== 'complete-ai.nl' && location.hostname !== 'www.complete-ai.nl') return;
  fetch('https://complete-ai-production.up.railway.app/api/site/beoordelingen', {credentials: 'omit'})
    .then(function(r){ return r.ok ? r.json() : null; })
    .then(function(d){
      if (!d || !d.ok || !d.beoordelingen || !d.beoordelingen.length) return;
      d.beoordelingen.forEach(function(b){
        var n = Math.max(1, Math.min(5, Math.round(Number(b.sterren)) || 0));
        var kaart = document.createElement('figure');
        kaart.className = 'n-kaart n-beoordeling';
        var sterren = document.createElement('div');
        sterren.className = 'n-sterretjes';
        sterren.setAttribute('role', 'img');
        sterren.setAttribute('aria-label', n + ' van 5 sterren');
        sterren.textContent = new Array(n + 1).join('★') + new Array(6 - n).join('☆');
        var tekst = document.createElement('blockquote');
        tekst.textContent = String(b.tekst || '');
        kaart.appendChild(sterren);
        kaart.appendChild(tekst);
        if (b.naam) {
          var van = document.createElement('figcaption');
          van.className = 'n-van';
          van.textContent = String(b.naam);
          kaart.appendChild(van);
        }
        lijst.appendChild(kaart);
      });
      sectie.hidden = false;
    })
    .catch(function(){});
})();
