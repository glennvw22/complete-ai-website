/* Complete AI: een klant stuurt een beoordeling in met de persoonlijke link van Glenn (3-12-2026).
   Het token staat in het deel na # van het adres, dus het gaat nooit naar de hostingserver van de site.
   De beoordeling gaat naar ons eigen dashboard en staat pas op de website nadat Glenn hem goedkeurt. */
(function(){
  "use strict";
  var f = document.getElementById('beoordelingsformulier');
  if (!f) return;
  var klaar = document.getElementById('b-klaar');
  var mis = document.getElementById('b-mis');
  var m = /[#&]t=([A-Za-z0-9_-]{20,64})/.exec(location.hash);
  var token = m ? m[1] : '';

  function toon(tekst){ mis.textContent = tekst; mis.hidden = false; }

  if (!token) {
    f.hidden = true;
    toon('Deze link is niet volledig. Vraag gerust om een nieuwe link.');
    return;
  }

  f.addEventListener('submit', function(e){
    e.preventDefault();
    mis.hidden = true;
    var gekozen = f.querySelector('input[name="sterren"]:checked');
    var tekst = (f.elements.tekst.value || '').trim();
    if (!gekozen) { toon('Kies eerst hoeveel sterren u geeft.'); return; }
    if (tekst.length < 10) { toon('Schrijf in een paar zinnen wat u vond.'); return; }
    var knop = f.querySelector('button[type="submit"]');
    var knoptekst = knop.textContent;
    knop.disabled = true;
    knop.textContent = 'Bezig met versturen…';
    fetch('https://complete-ai-production.up.railway.app/api/site/beoordeling', {
      method: 'POST', mode: 'cors', credentials: 'omit',
      headers: {'Content-Type': 'text/plain'},
      body: JSON.stringify({t: token, sterren: Number(gekozen.value), tekst: tekst, naam: (f.elements.naam.value || '').trim(), website_url: (f.elements.website_url.value || '')})
    }).then(function(r){
      return r.json().then(function(d){ return {ok: r.ok && d && d.ok === true, fout: d && d.fout}; }, function(){ return {ok: false}; });
    }).catch(function(){ return {ok: false}; }).then(function(u){
      knop.disabled = false;
      knop.textContent = knoptekst;
      if (u.ok) {
        f.hidden = true;
        klaar.hidden = false;
        try { history.replaceState(null, '', location.pathname); } catch (x) {}
      } else {
        toon(u.fout || 'Het versturen lukte niet. Probeer het over een paar minuten opnieuw, of stuur uw tekst per mail naar glenn@complete-ai.nl.');
      }
    });
  });
})();
